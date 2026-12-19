#!/usr/bin/env python3
"""
TYR — Pruebas automatizadas de backend, estructura y UI.

Uso:
    python3 tests/run_tests.py

No requiere clave de Anthropic: el frontend se prueba en modo simulación
local y el backend se prueba sin clave (debe responder 503 en /api/tyr,
pero 409/422 antes de intentar llamar al proveedor).
"""

from __future__ import annotations

import importlib.util
import json
import os
import shutil
import subprocess
import sys
import threading
import time
import traceback
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parent.parent
BACKEND = ROOT / "backend" / "server.py"
TEST_PORT = int(os.environ.get("TYR_TEST_PORT", "8790"))
BASE_URL = f"http://127.0.0.1:{TEST_PORT}/"

results: list[tuple[bool, str, str]] = []


def record(ok: bool, name: str, detail: str = "") -> None:
    results.append((ok, name, detail))
    mark = "OK  " if ok else "FAIL"
    print(f"[{mark}] {name}" + (f" — {detail}" if detail else ""))


def load_backend_module():
    spec = importlib.util.spec_from_file_location("tyr_backend_server", BACKEND)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


def http_json(method: str, url: str, payload: dict | None = None, timeout: float = 10):
    data = None
    headers = {"Content-Type": "application/json"}
    if payload is not None:
        data = json.dumps(payload).encode("utf-8")
    request = Request(url, data=data, headers=headers, method=method)
    try:
        with urlopen(request, timeout=timeout) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        body = error.read().decode("utf-8")
        try:
            parsed = json.loads(body)
        except json.JSONDecodeError:
            parsed = {"raw": body}
        return error.code, parsed


def wait_for_health(timeout: float = 15.0) -> bool:
    deadline = time.time() + timeout
    while time.time() < deadline:
        try:
            status, body = http_json("GET", BASE_URL + "api/health", timeout=2)
            if status == 200 and body.get("ok"):
                return True
        except (URLError, ConnectionError, TimeoutError):
            pass
        time.sleep(0.25)
    return False


def test_backend_module() -> None:
    module = load_backend_module()

    samples = [
        ("correo", "Escribe a camila@example.com", "[correo oculto]"),
        ("cédula", "Mi cédula es 1.020.304.567", "[documento oculto]"),
        ("enlace", "Mira https://example.com/privado", "[enlace no abierto sin permiso]"),
        ("archivo", "Adjunto propuesta.pdf", "[archivo no abierto sin permiso]"),
        ("nombre", "Me llamo Camila y soy la líder", "[nombre oculto]"),
    ]
    for label, text, expected in samples:
        clean = module.sanitize_text(text)
        record(expected in clean, f"Backend saneo: {label}", clean)

    record(module.detect_high_impact("Mensaje de una EPS con resultados", None) is not None, "Backend alto impacto: salud")
    record(module.detect_high_impact("Notificación del banco por una demanda", None) is not None, "Backend alto impacto: legal/banca")
    record(module.detect_high_impact("Hola equipo, cerramos la propuesta", None) is None, "Backend sin falso positivo simple")
    record(module.INTIMATE_RE.search("contenido íntimo y sexual") is not None, "Backend detección de contenido íntimo")


def test_provider_and_normalization() -> None:
    module = load_backend_module()

    text = '<think>razonando</think>\n```json\n{"summary": {"tema": "a"}}\n```'
    record(module.extract_json_object(text) == {"summary": {"tema": "a"}},
           "Backend normaliza JSON con razonamiento y cercas Markdown")
    record(module.extract_json_object("No puedo ayudar con eso.") is None,
           "Backend rechaza una respuesta del modelo sin JSON")
    record(module.is_valid_summary({"summary": {}}) and not module.is_valid_summary({"tema": "x"}),
           "Backend valida la forma del resumen")

    keys = ["TYR_PROVIDER", "ERNIE_API_KEY", "OPENROUTER_API_KEY", "ANTHROPIC_API_KEY"]
    saved = {k: os.environ.get(k) for k in keys}
    try:
        for k in keys:
            os.environ.pop(k, None)
        record(module.resolve_provider()["provider"] == "ernie", "Proveedor por defecto: ERNIE")
        os.environ["ANTHROPIC_API_KEY"] = "x"
        record(module.resolve_provider()["provider"] == "anthropic",
               "Compatibilidad: sin clave de ERNIE se mantiene Anthropic")
        os.environ["ERNIE_API_KEY"] = "y"
        record(module.resolve_provider()["provider"] == "ernie", "Con clave de ERNIE gana ERNIE")
    finally:
        for k, v in saved.items():
            if v is None:
                os.environ.pop(k, None)
            else:
                os.environ[k] = v


def test_backend_http() -> None:
    status, body = http_json("GET", BASE_URL + "api/health")
    record(status == 200 and body.get("ok") is True, "Backend /api/health", str(body))
    record(body.get("hasKey") is False, "Backend informa ausencia de clave", str(body.get("hasKey")))

    health_payload = {
        "messages": [{"role": "user", "content": "Mensaje de una clínica con historia clínica"}],
        "metadata": {"sender": {"verified": True, "category": "health"}},
    }
    status, body = http_json("POST", BASE_URL + "api/tyr", health_payload)
    record(status == 409 and body.get("error", {}).get("type") == "ALTO_IMPACTO",
           "Backend bloquea salud antes de la IA", f"{status} {body}")

    legal_payload = {
        "messages": [{"role": "user", "content": "Notificación judicial del banco por una demanda"}],
        "metadata": {"sender": {"verified": True, "category": "bank"}},
    }
    status, body = http_json("POST", BASE_URL + "api/tyr", legal_payload)
    record(status == 409 and body.get("error", {}).get("type") == "ALTO_IMPACTO",
           "Backend bloquea legal/banca antes de la IA", f"{status} {body}")

    intimate_payload = {"messages": [{"role": "user", "content": "Te envío contenido íntimo y sexual"}]}
    status, body = http_json("POST", BASE_URL + "api/tyr", intimate_payload)
    record(status == 422 and body.get("error", {}).get("type") == "CONTENIDO_SENSIBLE",
           "Backend bloquea contenido íntimo", f"{status} {body}")

    normal_payload = {"messages": [{"role": "user", "content": "Resume la propuesta del equipo"}]}
    status, body = http_json("POST", BASE_URL + "api/tyr", normal_payload)
    record(status == 503 and body.get("error", {}).get("type") == "SIN_CLAVE_BACKEND",
           "Backend sin clave responde 503 (no llama a Anthropic)", f"{status} {body}")


def test_static_files() -> None:
    html = (ROOT / "index.html").read_text(encoding="utf-8")
    css = (ROOT / "css" / "styles.css").read_text(encoding="utf-8")
    guide_path = ROOT / "guia_implementacion_tyr.txt"
    if not guide_path.exists():
        record(False, "Guía en español del proyecto", "falta guia_implementacion_tyr.txt (pendiente de la Semana 2)")
        guide = ""
    else:
        guide = guide_path.read_text(encoding="utf-8")

    required_html = [
        "TyrStateManager",
        "ETHICAL_SYSTEM_PROMPT_ES",
        "sanitizeText",
        "detectHighImpact",
        "validateAndSanitizeResponse",
        "renderEmpty",
        "renderLoading",
        "renderResponse",
        "renderError",
        "resolveToResponse",
        "resolveToError",
        "retryFromError",
        "triggerHighImpactLock",
        "TyrPermissions",
        "TyrTimers",
        "escapeHtml",
        "claude-sonnet-5-5",
        "updateModeBadge",
        "modeBadge",
        "tyr-logo.png",
    ]
    missing = [item for item in required_html if item not in html]
    record(not missing, "index.html contiene las capas y funciones requeridas", f"faltan: {missing}" if missing else "")

    required_css = ["guardrail-strip", "pause-banner", "blocked-banner", "summary-detail", "api-settings", "mode-badge", "--logo-blue", "@media"]
    missing_css = [item for item in required_css if item not in css]
    record(not missing_css, "styles.css contiene estilos nuevos", f"faltan: {missing_css}" if missing_css else "")

    if guide:
        record("backend/server.py" in guide and "reglasIA.txt" in guide and "ERNIE" in guide,
               "Guía en español contiene modelo, API y reglas")


MOCK_PROXY_PORT = int(os.environ.get("TYR_MOCK_PROXY_PORT", "8793"))
MOCK_PROXY_URL = f"http://127.0.0.1:{MOCK_PROXY_PORT}/api/tyr"


class MockProxyHandler(BaseHTTPRequestHandler):
    """Proxy de prueba que imita la respuesta de Anthropic Messages API."""

    received: list[dict] = []
    mode = "ok"

    def do_POST(self):  # noqa: N802
        length = int(self.headers.get("Content-Length", "0"))
        body = json.loads(self.rfile.read(length).decode("utf-8"))
        MockProxyHandler.received.append(body)

        if MockProxyHandler.mode == "auth_error":
            payload = {"error": {"type": "authentication_error", "message": "invalid x-api-key"}}
            self._send(401, payload)
            return

        summary = {
            "summary": {
                "tema": "Propuesta comercial del equipo",
                "contexto": "El equipo revisa el borrador y el presupuesto antes de enviar.",
                "participantes": "Tú, Miembro del equipo (cuenta), Miembro del equipo (finanzas)",
                "puntosClave": ["El borrador está en revisión"],
                "decisiones": ["Enviar el borrador el jueves"],
                "pendientes": ["Confirmar el alcance con el cliente"],
                "compromisos": ["Revisar el presupuesto el viernes"]
            },
            "messagesAnalyzed": 12
        }
        payload = {"content": [{"type": "text", "text": json.dumps(summary, ensure_ascii=False)}], "model": "mock-sonnet"}
        self._send(200, payload)

    def do_OPTIONS(self):  # noqa: N802
        self.send_response(204)
        self.send_header("Access-Control-Allow-Origin", "*")
        self.send_header("Access-Control-Allow-Headers", "Content-Type")
        self.send_header("Access-Control-Allow-Methods", "POST, OPTIONS")
        self.send_header("Content-Length", "0")
        self.end_headers()

    def _send(self, status: int, payload: dict):
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Access-Control-Allow-Origin", "*")
        self.end_headers()
        self.wfile.write(data)

    def log_message(self, fmt, *args):
        pass


def start_mock_proxy():
    server = ThreadingHTTPServer(("127.0.0.1", MOCK_PROXY_PORT), MockProxyHandler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server


def test_ui() -> None:
    try:
        from selenium import webdriver
        from selenium.webdriver.chrome.options import Options
        from selenium.webdriver.common.by import By
        from selenium.webdriver.support import expected_conditions as EC
        from selenium.webdriver.support.ui import WebDriverWait
    except ImportError:
        record(False, "UI Selenium", "Selenium no está instalado; se omite la prueba de navegador.")
        return

    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome:
        record(False, "UI Selenium", "Chrome/Chromium no está instalado; se omite la prueba de navegador.")
        return

    options = Options()
    options.binary_location = chrome
    options.add_argument("--headless=new")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--allow-file-access-from-files")
    options.set_capability("goog:loggingPrefs", {"browser": "ALL"})

    driver = None
    try:
        driver = webdriver.Chrome(options=options)
        driver.set_page_load_timeout(30)
        wait = WebDriverWait(driver, 12)

        driver.get(BASE_URL)
        driver.find_element(By.ID, "tyrBubble").click()
        wait.until(EC.visibility_of_element_located((By.CSS_SELECTOR, ".tyr-panel.open")))
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, "#panelBody .greeting")))

        record("Guardrails" in driver.find_element(By.CSS_SELECTOR, "#panelBody").text,
               "UI estado vacío: disclaimer y guardrails")
        record(driver.find_element(By.ID, "statusText").text == "Disponible",
               "UI encabezado inicia en Disponible")
        record(driver.execute_script("return localStorage.length") == 0
               and driver.execute_script("return sessionStorage.length") == 0
               and driver.execute_script("return document.cookie") == "",
               "Memoria efímera: sin localStorage, sessionStorage ni cookies")

        # Vacío -> Cargando -> Respuesta
        driver.find_element(By.CSS_SELECTOR, '#devSwitcher button[data-state="loading"]').click()
        wait.until(EC.presence_of_element_located((By.ID, "loadingText")))
        record(True, "UI transición a Cargando")
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".summary-card")))
        record("Resumen del hilo" in driver.find_element(By.CSS_SELECTOR, "#panelBody").text,
               "UI Cargando -> Respuesta")
        record(len(driver.find_elements(By.CSS_SELECTOR, ".tone-btn")) == 5,
               "UI respuesta: selector de 5 tonos")
        timer_state = driver.execute_script("return window.TYR_DEBUG.timers();")
        record(timer_state["intervals"] == 0,
               "UI timers: no quedan intervalos vivos al resolver", str(timer_state))

        driver.find_element(By.ID, "btnDetail").click()
        wait.until(EC.visibility_of_element_located((By.ID, "summaryDetail")))
        record("Ocultar detalle" in driver.find_element(By.ID, "btnDetail").text,
               "UI respuesta: vista detallada")
        driver.find_element(By.ID, "btnDetail").click()
        driver.find_element(By.ID, "btnInsert").click()
        record(driver.find_element(By.ID, "composerInput").get_attribute("value").strip() != "",
               "UI respuesta: insertar en el compositor")

        # Respuesta -> Error -> Reintento -> Respuesta
        driver.find_element(By.CSS_SELECTOR, '#devSwitcher button[data-state="error"]').click()
        wait.until(EC.presence_of_element_located((By.ID, "btnRetry")))
        record(True, "UI transición a Error")
        driver.find_element(By.ID, "btnRetry").click()
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".summary-card")))
        record(True, "UI Error -> Cargando -> Respuesta")

        # Error -> Cargando -> Error (simulación de fallo persistente)
        driver.find_element(By.CSS_SELECTOR, '#devSwitcher button[data-state="error"]').click()
        wait.until(EC.presence_of_element_located((By.ID, "retryFailSim"))).click()
        driver.find_element(By.ID, "btnRetry").click()
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".error-wrap")))
        record(True, "UI Error -> Cargando -> Error (fallo simulado)")

        # Alto impacto: salud
        driver.find_element(By.ID, "simHealth").click()
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".blocked-banner")))
        record(driver.find_element(By.ID, "composerInput").get_attribute("disabled") is not None,
               "UI salud: composer deshabilitado")
        driver.find_element(By.ID, "btnAckBlock").click()
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, ".blocked-banner")))

        # Alto impacto: legal/banca
        driver.find_element(By.ID, "simLegal").click()
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".blocked-banner")))
        record(True, "UI legal/banca: bloqueo visible")
        driver.find_element(By.ID, "btnAckBlock").click()
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, ".blocked-banner")))

        # Pausa y reanudación
        driver.find_element(By.ID, "simPause").click()
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".pause-banner")))
        record(driver.find_element(By.ID, "composerInput").get_attribute("disabled") is not None,
               "UI pausa: composer deshabilitado")
        driver.find_element(By.ID, "btnResume").click()
        wait.until(EC.invisibility_of_element_located((By.CSS_SELECTOR, ".pause-banner")))
        record(driver.find_element(By.ID, "composerInput").get_attribute("disabled") is None,
               "UI reanudar: composer habilitado")

        # Saneo visible de datos sensibles
        sensitive = "Soy Camila, mi correo es camila@example.com, mi cédula es 1.020.304.567 y el enlace es https://example.com/privado.pdf"
        composer = driver.find_element(By.ID, "composerInput")
        composer.clear()
        composer.send_keys(sensitive)
        driver.find_element(By.ID, "composerSend").click()
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".summary-card")))
        user_turn = driver.find_element(By.CSS_SELECTOR, ".turn.user").text
        checks = {
            "nombre": "[nombre oculto]" in user_turn,
            "correo": "[correo oculto]" in user_turn,
            "documento": "[documento oculto]" in user_turn,
            "enlace": "[enlace no abierto sin permiso]" in user_turn,
        }
        record(all(checks.values()), "UI saneo visible en el turno del usuario", f"{checks} · {user_turn}")
        record("camila@example.com" not in driver.find_element(By.ID, "panelBody").text,
               "UI no repite el correo original")

        # XSS: una respuesta maliciosa debe mostrarse como texto, no ejecutarse
        driver.execute_script("""
            window.__tyrXss = 0;
            window.TYR_DEBUG.resolveToResponse({
              summary: {
                tema: '<img src=x onerror="window.__tyrXss=1">',
                contexto: '<script>window.__tyrXss=2</script>',
                participantes: 'Participante 1',
                puntosClave: ['<svg onload="window.__tyrXss=3">'],
                decisiones: [],
                pendientes: [],
                compromisos: []
              },
              messagesAnalyzed: 1
            });
        """)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".summary-card")))
        xss_value = driver.execute_script("return window.__tyrXss")
        record(xss_value == 0, "UI XSS: no se ejecuta HTML/JS de la IA", f"valor={xss_value}")
        record("&lt;img" in driver.page_source, "UI XSS: HTML de la IA aparece escapado")

        # Validación posterior: puntuación social e interpretación emocional
        driver.execute_script("""
            window.TYR_DEBUG.resolveToResponse({
              summary: {
                tema: 'Puntaje de confianza: 9/10 para el equipo',
                contexto: 'El participante está triste y ansioso según el chat.',
                participantes: 'Participante 1',
                puntosClave: ['Ranking de reputación del equipo'],
                decisiones: ['Se mantiene la reunión'],
                pendientes: [],
                compromisos: []
              },
              messagesAnalyzed: 3
            });
        """)
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".summary-card")))
        panel_text = driver.find_element(By.ID, "panelBody").text
        record("Puntaje de confianza" not in panel_text and "Ranking de reputación" not in panel_text,
               "UI política: se elimina puntuación social de la salida", panel_text[:220])
        record("está triste" not in panel_text and "estado de ánimo" not in panel_text,
               "UI política: se elimina interpretación emocional", panel_text[:220])
        record("puntuación social" in panel_text or "interpretación emocional" in panel_text,
               "UI política: se informa que se aplicó un guardrail")

        # Proxy real sin clave: debe caer en simulación local, no romper la UI.
        driver.execute_script("window.TYR_DEBUG.setApiMode('proxy', arguments[0]);", BASE_URL + "api/tyr")
        composer = driver.find_element(By.ID, "composerInput")
        composer.clear()
        composer.send_keys("Resumen con proxy sin clave")
        driver.find_element(By.ID, "composerSend").click()
        wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".summary-card")))
        fallback_state = driver.execute_script("return window.TYR_DEBUG.getState();")
        record(fallback_state["lastResponseData"]["meta"]["mode"] == "simulation",
               "API proxy sin clave: fallback a simulación local",
               str(fallback_state["lastResponseData"]["meta"]))

        # Integración real vía proxy: se usa un mock que imita Anthropic.
        mock_server = start_mock_proxy()
        try:
            MockProxyHandler.received.clear()
            MockProxyHandler.mode = "ok"

            # Configuración real desde la interfaz, no solo desde TYR_DEBUG.
            driver.find_element(By.ID, "btnApiSettings").click()
            wait.until(EC.visibility_of_element_located((By.ID, "proxyUrlInput")))
            proxy_input = driver.find_element(By.ID, "proxyUrlInput")
            proxy_input.clear()
            proxy_input.send_keys(MOCK_PROXY_URL)
            driver.find_element(By.ID, "btnUseProxy").click()
            record("proxy" in driver.find_element(By.ID, "apiStatus").text.lower(),
                   "UI configuración: guardar URL del proxy")

            composer = driver.find_element(By.ID, "composerInput")
            composer.clear()
            composer.send_keys("Resume la propuesta. Mi correo es equipo@example.com y mi cédula 1.020.304.567")
            driver.find_element(By.ID, "composerSend").click()
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".summary-card")))
            state = driver.execute_script("return window.TYR_DEBUG.getState();")
            record(state["lastResponseData"]["meta"]["mode"] == "proxy",
                   "API proxy: respuesta Anthropic parseada", str(state["lastResponseData"]["meta"]))
            record(bool(MockProxyHandler.received), "API proxy: el servidor recibió la petición")
            if MockProxyHandler.received:
                sent = MockProxyHandler.received[-1]
                sent_text = sent.get("messages", [{}])[0].get("content", "")
                record("equipo@example.com" not in sent_text and "1.020.304.567" not in sent_text,
                       "API proxy: el contexto enviado va saneado", sent_text[:160])
                record("No leas" in sent.get("system", ""), "API proxy: se envía el prompt ético")

            # Error real del proveedor -> estado Error, sin caer en simulación.
            MockProxyHandler.mode = "auth_error"
            composer = driver.find_element(By.ID, "composerInput")
            composer.clear()
            composer.send_keys("Resume otra vez")
            driver.find_element(By.ID, "composerSend").click()
            wait.until(EC.presence_of_element_located((By.CSS_SELECTOR, ".error-wrap")))
            error_text = driver.find_element(By.CSS_SELECTOR, ".error-wrap").text.lower()
            record("clave de api no es válida" in error_text,
                   "API proxy: error 401 se muestra como Error", error_text[:120])
        finally:
            try:
                driver.find_element(By.ID, "btnClearKey").click()
                record("simulación" in driver.find_element(By.ID, "apiStatus").text.lower(),
                       "UI configuración: volver a simulación")
            except Exception:
                pass
            driver.execute_script("window.TYR_DEBUG.setApiMode('simulation');")
            mock_server.shutdown()
            mock_server.server_close()

        # Consola del navegador: se reportan errores, pero no se falla por fuentes externas.
        try:
            logs = driver.get_log("browser")
            severe = [entry for entry in logs if entry.get("level") == "SEVERE"]
            if severe:
                print("[INFO] Errores de consola del navegador:")
                for entry in severe[:10]:
                    print("       ", entry.get("message", "")[:300])
            else:
                print("[INFO] Consola del navegador sin errores SEVERE.")
        except Exception:
            pass

    except Exception as error:
        record(False, "UI Selenium", f"{type(error).__name__}: {error}")
        traceback.print_exc()
    finally:
        if driver is not None:
            try:
                driver.quit()
            except Exception:
                pass


def main() -> int:
    print("=" * 72)
    print("TYR — Suite de pruebas")
    print("=" * 72)

    test_static_files()
    test_backend_module()
    test_provider_and_normalization()

    env = os.environ.copy()
    env["TYR_PORT"] = str(TEST_PORT)
    env.pop("ANTHROPIC_API_KEY", None)
    env.pop("ERNIE_API_KEY", None)
    env.pop("OPENROUTER_API_KEY", None)
    process = subprocess.Popen(
        [sys.executable, str(BACKEND)],
        cwd=str(ROOT),
        env=env,
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        text=True,
    )

    try:
        if wait_for_health():
            test_backend_http()
            test_ui()
        else:
            record(False, "Backend arranque", "No respondió /api/health en 15 segundos.")
    finally:
        process.terminate()
        try:
            process.wait(timeout=5)
        except subprocess.TimeoutExpired:
            process.kill()

    total = len(results)
    passed = sum(1 for ok, _, _ in results if ok)
    failed = total - passed
    print("-" * 72)
    print(f"Resultado: {passed}/{total} pruebas OK · {failed} fallidas")
    print("=" * 72)
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
