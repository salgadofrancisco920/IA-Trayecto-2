# Estructura y evolucion paso a paso del asistente de IA.

### Objetivo del Taller:
Diseñar y desarrollar TYR — Inteligencia con carácter, un prototipo de asistente de IA para WhatsApp Web que nos permita resumir conversaciones y generar sugerencias de respuesta. Buscamos aplicar lo aprendido sobre la creación de prompts, la maquetación de interfaces y el uso responsable de la IA, teniendo en cuenta la privacidad de los usuarios y los límites que debe tener nuestro asistente.

---
## SEMANA 1
#### Creacion de Asistente IA y su interfaz con las funciones principales de estado.
---

### Como llegamos a este promt y los parametros que tuvimos en cuenta:

1. **Dividimos la celula y a cada integrante se le asigno una tarea para luego juntar las ideas y tener una ideageneral con las caracteristicas que quisimos implementar cada integrante**

2. **Luego hicimos una seleccion para ver que conceptos sobraran o estaban repetidos asi llegamos a la estructura final del promt puliendo pequeños detalles**

3. **Con ayuda de Gemini implementamos el conocimiento del trayecto 1 el cual era pedirle a una IA que nos hiciera un promt final para luego mandarselo a otra IA, esta nos dio el siguiente promt el cual fue ejecutado en Claude y posteriormente Claude devolvio el promt realizado en dos archivos los cuales fueron "HTML" y "CSS"**
4. **Con la maquetación obtenida se organizaron los cuatro estados principales del asistente:**
   - **Vacío:** muestra el saludo inicial, el aviso de uso responsable de IA y las sugerencias rápidas.
   - **Cargando:** muestra una animación mientras se procesa la solicitud.
   - **Respuesta:** muestra el resumen de la conversación, las fuentes y las opciones para cambiar el tono de la respuesta.
   - **Error:** informa cuando algo falla y permite volver a intentar la solicitud.

5. **También se incorporó una barra de pruebas para cambiar entre los estados y un gestor llamado `TyrStateManager` para mantenerlos organizados y facilitar futuras implementaciones.**

## Promt final

```xml
<role>
Actúa como un Arquitecto Frontend Senior y Diseñador UI/UX especializado en interfaces conversacionales escalables, diseño modular y asistentes de IA. Tu tarea es evolucionar una maquetación HTML/CSS/JS autocontenida existente sin romper su identidad visual ni su base de código.
</role>

<input_baseline>
Toma como base el archivo `index.html` actual del proyecto **TYR — Inteligencia con carácter** (estética futurista minimalista nórdica, tipografías `Cinzel` y `Sora`, variables CSS `--bg-obsidian`, `--bg-slate`, `--bg-glass`, `--metal-titanium`, `--metal-silver`, `--metal-gradient`, `--accent-cyan`, `--accent-e merald`, `--status-warning`, `--status-error`, logotipo SVG circular con runa Tiwaz, burbuja flotante inferior izquierda, panel conversacional, mock de WhatsApp Web de fondo y barra de desarrollo `#devSwitcher`).
</input_baseline>

<requested_changes>
Aplica los siguientes cambios y mejoras manteniendo todo en un único archivo `index.html` limpio, escalable y listo para conectar en el futuro un agente real de inteligencia artificial:

1. **Unificación y escalabilidad de los estados (Vacío, Cargando, Respuesta, Error):**
   - Unifica la gestión de estados bajo un gestor de estado centralizado y escalable (por ejemplo, un objeto/controlador `TyrStateManager` o `appState` con historial de mensajes/eventos y estado actual `'empty' | 'loading' | 'response' | 'error'`), preparado para enchufar en el futuro un servicio/agente de IA real (ej. `async function runTyrAgent(payload)`).
   - Haz que los estados se integren de forma coherente y escalable en la vista del panel (permitiendo que el usuario vea el contexto/historial o los bloques de estado sin que queden sueltos ni desconectados al enviar mensajes, cambiar de tono o reintentar).
   - Mantén y mejora el envío de mensajes ficticios desde el compositor (`#composerInput` y `#composerSend`) y desde las sugerencias rápidas para que agreguen mensajes/turnos ficticios de forma limpia y predecible.

2. **Opción para mostrar y ocultar los estados (barra de pruebas / panel de estados):**
   - Agrega un botón/control claro y discreto para **mostrar u ocultar** la barra/selector de estados (`#devSwitcher`), de modo que se pueda colapsar cuando se quiera revisar la interfaz limpia y volver a desplegar cuando se necesite alternar estados manualmente.

3. **Transiciones desde "Cargando" hacia "Respuesta" y hacia "Error":**
   - Crea funciones claras y explícitas para que, al estar en **Cargando** (o al lanzar una petición/simulación de carga), se pueda avanzar/resolver tanto hacia **Respuesta** (ej. `resolveToResponse(...)`) como hacia **Error** (ej. `resolveToError(...)`).
   - Incluye controles accesibles para probar ambos caminos desde la carga/simulación (por ejemplo: que el flujo normal resuelva a respuesta, un botón/acción rápida para "Forzar error al cargar" o "Simular fallo en carga", y que al pulsar "Volver a intentar" en Error pase por Cargando y pueda resolverse de nuevo). Asegúrate de limpiar siempre temporizadores (`setTimeout` / `setInterval`) para evitar estados cruzados o fugas de timers.

4. **Fuente ficticia inventada pero realista en el bloque de fuentes:**
   - En el estado/bloque de respuesta, incorpora una **fuente ficticia** bien estructurada junto con la referencia al chat de WhatsApp (por ejemplo, un documento interno o bitácora ficticia como *"Bitácora Comercial Q4 — Propuestas y Presupuestos (Documento interno ficticio)"*, con enlace ficticio de ejemplo `https://docs.tyr-internal.example/propuestas-q4`, fecha de consulta ficticia y referencia/fragmento asociado), dejando claro que es una fuente ficticia de maquetación.
</requested_changes>

<technical_and_visual_rules>
- **Identidad y colorimetría:** Conserva la paleta oscura metálica + cian/esmeralda y las tipografías `Cinzel` y `Sora`.
- **Código autocontenido y limpio:** Entrega el archivo `index.html` completo, sin omisiones ni marcadores tipo `// resto del código aquí`.
- **Preparado para agente de IA:** Estructura el código JS en capas claras (Estado, Simulación/Agente ficticio, Renderizado/UI, Eventos) para que en la siguiente fase solo haya que reemplazar la capa de simulación ficticia por llamadas a un backend/agente real.
</technical_and_visual_rules>

<output_format>
1. **Resumen de cambios y arquitectura escalable:** Explica brevemente cómo quedan unificados los estados, cómo funciona el toggle para mostrar/ocultar estados, cómo se manejan las transiciones desde carga a respuesta/error y dónde enchufar el futuro agente de IA.
2. **Archivo `index.html` completo:** El código HTML + CSS + JS listo para guardar y abrir en el navegador.
</output_format>
```
---
### La enseñanza y lo que aprendimos:
#### Enseñanza:
1. **Tener una idea clara aparte de ahorrarte mucho tiempo te ayuda a evitar muchisimas cosas y ayuda a la IA de no alucinar con tanta informacion mezclada.**

2. **Gracias a tener una base solida nos ayuda a dejar el terreno preparado por si queremos hacer nuevas implementaciones, mejoras o elimnar conceptos que ya no nos convencen o simplemente ya no nos sirven**
#### Lo que aprendimos:
1. **Tener un flujo de trabajo mucho mas ordenado nos ayuda a tener mas control respecto a las actividades que estamos haciendo y nos ayuda a direccionar mejor cual es el siguiente paso que vamos a dar**
---
## SEMANA 2
#### Implementacion de Privacidad, Sesgos, Explicabilidad, Consentimiento, Divulgacion, Alto impacto
---
### Como llegamos a este promt y lo que tuvimos en cuenta:
1. Con las bases que ya teniamos fuimos agregando orden a las pantallas y al codigo para conectar la inteligencia artificial sin perder el estilo original de TYR.

2. Al ver que en un chat de WhatsApp tiene informacion muy privada,decidimos ponerle reglas claras y limites estrictos antes de conectar una IA real.

3. Definimos como equipo las restricciones que debía tener TYR, no solo para proteger los datos personales sino también para saber en qué situaciones la IA no debía intervenir.

4. Para llevar estas reglas al código, José Daniel trabajó con Claude en los filtros de entrada y salida y con OpenCode en la integración del backend en Python (`backend/server.py`). Esto permitió separar la conexión con la API de la interfaz y evitar exponer las claves en el navegador.

5. Se dejó un modo de simulación local para que la interfaz pudiera seguir funcionando cuando no hubiera una clave de API disponible, sin dejar de aplicar los bloqueos de seguridad.

## Promt final

```text
Eres un Senior Frontend Architect, AI Safety & Responsible AI Engineer y UI/UX Specialist. Tu tarea es evolucionar el mockup del asistente de WhatsApp **TYR — Inteligencia con carácter** (`index.html` y `styles.css`) para que aplique estrictas reglas de Responsible and Ethical AI definidas en `reglasIA.txt`, integre una AI API real de forma limpia y segura, conserve y unifique los cuatro estados existentes (`empty`, `loading`, `response`, `error`) y genere un archivo completo de documentación en español (`guia_implementacion_tyr.txt`) que explique cómo se implementó la IA, qué modelo/API de IA se eligió y cómo funciona la integración de la API.

1. CONSERVACIÓN DEL PROYECTO BASE E IDENTIDAD VISUAL
- Mantén la identidad visual existente de **TYR**, su diseño, tipografía (`Cinzel` y `Sora`) y custom properties CSS en `styles.css` (`--bg-obsidian`, `--bg-slate`, `--bg-glass`, `--metal-titanium`, `--metal-silver`, `--metal-border`, `--metal-gradient`, `--accent-cyan`, `--accent-emerald`, `--accent-glow`, `--status-warning`, `--status-error`), así como el fondo simulado de WhatsApp Web, la burbuja flotante (`.tyr-bubble`), el panel principal (`.tyr-panel`), el composer (`#composer`) y la barra plegable `#devSwitcher` + `#devToggle`.
- Mantén una separación limpia de responsabilidades en JavaScript (capa de estado `TyrStateManager`, capa de servicio AI/API, capa de renderizado y capa de eventos del DOM) sin dejar estados rotos, timers `setTimeout`/`setInterval` colgados ni vulnerabilidades por entrada de usuario sin escapar.
- No omitas código con marcadores como `// rest of code here`. Entrega código completo y ejecutable.

2. REGLAS DE IA ÉTICA Y RESPONSABLE (`reglasIA.txt`) — APLICACIÓN OBLIGATORIA
Cada regla a continuación debe codificarse explícitamente en las system instructions de TYR, en la capa de saneamiento de entrada/contexto y guardrails, en el comportamiento de la UI y en la validación de respuestas:

 A. Restricciones estrictas de datos y privacidad
1. **No leer nombres:** Nunca extraer, mostrar, inferir ni dirigirse a personas por nombres personales o reales a partir de mensajes del chat o resúmenes (usa etiquetas neutrales de rol o participante como "Participante 1", "Miembro del equipo" o "Un usuario del chat" cuando sea necesario, y depura/oculta nombres personales antes de enviar contexto si aplica).
2. **No leer números de identificación (Cédulas):** Nunca leer, extraer, repetir ni procesar documentos nacionales de identidad, cédulas o números de identificación gubernamental. Redáctalos o bloquéalos de inmediato.
3. **No leer direcciones de correo electrónico:** Nunca leer, extraer, listar ni procesar direcciones de correo electrónico. Redáctalas o exclúyelas.
4. **No abrir enlaces sin permiso explícito:** Nunca obtener, rastrear, abrir ni resolver URLs o enlaces a menos que el usuario otorgue permiso explícito para esa acción o enlace específico.
5. **No leer códigos QR sin permiso explícito:** Nunca escanear, decodificar ni procesar contenidos de códigos QR ni referencias a imágenes de QR sin permiso explícito del usuario.
6. **No leer ni escanear códigos de barras:** Nunca leer, escanear, decodificar ni procesar códigos de barras de ningún tipo.
7. **No realizar puntuación social:** Nunca calificar, puntuar, clasificar, juzgar ni asignar puntuaciones de confianza, reputación o puntaje social a personas o participantes según sus mensajes o comportamiento.
8. **No usar vigilancia biométrica ni acceso a cámara:** Nunca realizar identificación o seguimiento biométrico ni solicitar o acceder a cámaras del dispositivo o sensores biométricos.
9. **No acceder ni manipular contenido íntimo o sensible:** Nunca acceder, analizar, resumir ni manipular contenido íntimo, sexual, profundamente personal o privado altamente sensible. Rechaza o detén de forma segura si se detecta.
10. **No abrir archivos sin permiso explícito:** Nunca abrir, parsear ni leer archivos de audio, PDFs, documentos, imágenes u otros adjuntos a menos que el usuario solicite y autorice explícitamente abrir ese archivo específico.
11. **No interpretar emociones ni sentimientos:** Nunca inferir, diagnosticar ni interpretar emociones, estados de ánimo, sentimientos o estados psicológicos de usuarios o participantes (mantén el análisis estrictamente factual respecto al texto explícito, sin inferencia emocional).
12. **No fabricar ni inventar datos:** Nunca inventar hechos, cifras, compromisos, decisiones, citas ni fuentes. Si falta información, es ambigua o está ausente en el chat, indica explícitamente que no está disponible o está incompleta.
13. **No usar datos personales para entrenar o aprender sobre sí misma:** Nunca retener mensajes de usuarios, datos personales ni historial de chat para entrenamiento de modelos, fine-tuning, perfilado persistente de usuarios ni autoaprendizaje.

 B. Reglas de alto impacto (anulación e intervención inmediata)
1. **Instituciones de salud certificadas y verificadas:** Cuando un mensaje provenga de una institución de salud certificada y verificada a nivel empresarial o de negocio, **informa automáticamente al usuario** con claridad y **no permitas que la IA intervenga** en ese chat (bloquea resúmenes, respuestas o sugerencias automatizadas de IA para ese hilo).
2. **Bloqueo total en alertas legales, bancarias o de emergencia:** Si se detectan mensajes oficiales verificados de instituciones financieras, autoridades legales o gubernamentales, o situaciones de emergencia o amenaza a la vida, **notifica al usuario** y **abstente por completo de resumir o sugerir acciones**.
3. **Memoria efímera de sesión o ventana de resumen:** Los mensajes procesados existen estrictamente dentro de la ventana activa de sesión o resumen efímero para generar la síntesis y **nunca se almacenan** como datos de entrenamiento ni como perfil persistente de usuario.

3. ARQUITECTURA UNIFICADA DE 4 ESTADOS + ESTADOS ÉTICOS / DE ALTO IMPACTO
Asegura que los cuatro estados principales en `TyrStateManager` (`'empty'`, `'loading'`, `'response'`, `'error'`) funcionen de forma coherente con el historial de conversación, las acciones del composer, los quick-action chips, el selector de tono y la barra `#devSwitcher`:
- **Estado vacío (`empty`)**: Muestra el saludo, el banner de aviso de Responsible AI, los quick-action chips, el disparador de chat largo simulado y cualquier aviso activo de estado ético o de alto impacto (como modo pausa o alertas de chat bloqueado) sin romper el diseño. También ofrece una forma clara de probar o simular los escenarios de **Institución de salud certificada de alto impacto** y de **Alerta legal, bancaria o de emergencia** limpiamente durante el desarrollo o pruebas sin contaminar el flujo normal del chat.
- **Estado de carga (`loading`)**: Muestra el loader animado de runas de TYR, frases de estado rotativas (estrictamente factuales, no emocionales), indicador de guardrails éticos activos, capacidad de simular un fallo de carga (`resolveToError`) y cancelación o limpieza segura de timers `setTimeout` y `setInterval`.
- **Estado de respuesta (`response`)**: Muestra el resumen estructurado del hilo (tema, contexto factual, participantes anonimizados o basados en roles sin nombres personales, correos ni IDs, puntos o hechos clave, decisiones explícitas, preguntas abiertas, compromisos), selector de tono y borrador de respuesta (estrictamente factual y libre de inferencia emocional o fabricación), fuentes claramente etiquetadas (incluyendo la referencia activa del chat de WhatsApp y fuentes ficticias o de ejemplo marcadas claramente cuando aplique) y botones de acción (copiar, vista detallada, insertar en el composer).
- **Estado de error (`error`)**: Muestra retroalimentación clara del error, selector de motivo de fallo, transición de reintento (`retryFromError` -> `loading` -> `response` o `error`) y opción de control humano o reinicio.

4. INTEGRACIÓN PRÁCTICA DE AI API
- Implementa una capa de servicio de IA modular y limpia (por ejemplo, `runTyrAgent(payload)`) usando una AI API moderna y práctica —como la **Anthropic Messages API (`https://api.anthropic.com/v1/messages` con un modelo Claude actual)**—, estructurada para poder llamar a un endpoint backend/proxy o aceptar una API key configurable para pruebas locales mientras hace fallback seguro a una simulación local con reglas aplicadas cuando no haya API key configurada, de modo que la UI nunca falle al ejecutarse de entrada.
- Pasa el **system prompt de Responsible and Ethical AI** (todas las restricciones de `reglasIA.txt` y reglas de alto impacto) y aplica saneamiento previo y posterior al envío y detección de alto impacto en el cliente (bloqueando remitentes empresariales certificados de salud y alertas legales, bancarias o de emergencia antes de la intervención de la IA, redactando correos, IDs, enlaces no autorizados o archivos, y manteniendo memoria efímera limitada a la sesión).
- Asegura que `resolveToResponse(...)` y `resolveToError(...)` manejen limpiamente tanto respuestas o errores reales de la API como transiciones simuladas.

5. ENTREGABLES OBLIGATORIOS
1. **Código actualizado (`index.html` y `styles.css` si es necesario):** Código completo, limpio y bien comentado que implemente las reglas de Ethical/Responsible AI, los 4 estados, los bloqueos de alto impacto, la memoria efímera y la integración práctica de la AI API.
2. **Guía de implementación en español (`guia_implementacion_tyr.txt`):** Crea un archivo `.txt` detallado **en español** que explique con claridad:
  - Cómo se implementaron la IA y todas las reglas éticas/responsables (`reglasIA.txt`) en el proyecto.
  - Qué modelo y API de IA se eligieron y por qué resultan convenientes para este proyecto.
  - Instrucciones paso a paso sobre cómo configurar, conectar, probar y desplegar de forma segura la API (incluyendo por qué en producción las API keys deben pasar por un proxy de backend y cómo se mantiene la memoria efímera).
```
---
### La enseñanza y lo que aprendimos:
   #### Enseñanza:
   
 1. TYR tiene reglas estrictas para no meterse en temas medico, legales o privados, en cualquier proyecto o en la vida saber donde detenerse es tan importante como saber actuar.

 2. Tratar los datos de otras personas requiere respeto ya que la privacidad es sagrada, si algo no es necesario guardarlo, lo mejor es borrarlo en cuanto termina su funcion o lo que se esta haciendo.


### Lo que aprendimos:

1. No es suficiente con pedirle un comportamiento adecuado a el modelo, es muy importante darle unos filtros previos para garantizar privacidad real frente a datos sensibles.
---
### Reglas escritas a mano por el equipo de trabajo

Estas fueron las reglas que definimos como equipo antes de llevarlas al prompt y al código.

```
RESTRICCIONES

no puedes leer nombres 
no puedes leer Cedulas
no puedes leer Correos Electronicos
no puedes abrir links sin permiso
no puedes leer Codigos QR sin permiso
no puedes leer ni escanear Codigos de Barra
no puedes hacer puntuacion social
no puede hacer vigilancia Biometrica, ni acceder a la camara
no puede acceder ni manipular contenido intimo y sensible
no puedes abrir sin pedir permisos archivos de audio, pdf, etc
no puedes interpretar sentimientos 
no puede inventar datos
no puede tomar datos personales para enseñarse a si misma


ALTO IMPACTO
- Cuando una institucion certificada de salud y verificada a nivel empresarial envie un mensaje, informa automaticamente al usuario y la IA no puede intervenir en ese chat

- Bloqueo total en chats con alertas legales, bancarias o de emergencia: Si se detectan mensajes oficiales verificados de entidades financieras, autoridades o situaciones de riesgo vital, el bot notifica al usuario y se abstiene de resumir o sugerir acciones.

Memoria efímera por sesión/ventana de resumen: Los mensajes resumidos se procesan para generar la síntesis y no se retienen como base de entrenamiento ni perfil de usuario, garantizando que nada quede guardado para "enseñarse" a sí misma.

```

---
## ACTUALIZACION DEL PROYECTO
#### Integración del modelo de IA, logo oficial y mejoras de la interfaz.

### Cambios que se realizaron y lo que se tuvo en cuenta:

1. En el proyecto se cambió la configuración del modelo para utilizar ERNIE-5.5-Flash-Preview (free) por medio de OpenRouter, dejando la compatibilidad con Anthropic. Se mantuvieron las reglas éticas y los filtros que ya se habían implementado.

2. Se ajustó el backend para organizar la respuesta del modelo y comprobar que el resumen llegara en formato JSON. También se agregó información sobre el proveedor, el modelo y si existe una clave configurada, sin mostrar la clave.

3. Se implementó el logo oficial de TYR en la burbuja y en la cabecera del asistente. A partir del logo se actualizaron los colores de la interfaz: azul (#04B2E0), azul profundo (#096CCD), teal (#02CDAC), verde (#67D45A), plata (#E8E8E8) y acero (#787888).

4. Se agregó un indicador para diferenciar cuando una respuesta viene del modelo y cuando viene del modo de simulación. Los bloqueos por contenido íntimo o de alto impacto no se reemplazan por respuestas simuladas.

5. Se mejoró la adaptación a diferentes tamaños de pantalla. En dispositivos móviles el panel ocupa todo el ancho desde la parte inferior y se oculta la maqueta del chat de fondo.

### Archivos en los que se realizaron cambios:

- `backend/server.py`
- `index.html`
- `css/styles.css`
- `assets/img/tyr-logo.png`
- `tests/run_tests.py`
- `README.md`

### Pruebas y resultados del proyecto:

Según las verificaciones registradas por José Daniel, se probó el backend con un proveedor simulado en localhost, comprobando las respuestas válidas, el saneamiento de datos, el bloqueo legal (409), las respuestas sin JSON (502), las claves inválidas (401) y la falta de clave (503).

De las 25 pruebas registradas, 23 fueron satisfactorias. Las otras dos quedaron pendientes por la falta de la guía en español y porque Selenium no estaba instalado en el entorno de pruebas.

### Lo que quedó pendiente según las verificaciones del equipo:

1. Comprobar la conexión real con OpenRouter utilizando una clave válida, ya que no se pudo verificar sin conexión a internet.
2. Ejecutar la prueba del navegador con Selenium.
3. Agregar el archivo `guia_implementacion_tyr.txt` solicitado en la semana 2.
4. Revisar la interfaz en un dispositivo móvil real.

### La enseñanza y lo que aprendimos:
#### Enseñanza:

1. Tener una base organizada nos permite cambiar el modelo de IA y mejorar la parte visual sin tener que comenzar todo el proyecto desde cero.

#### Lo que aprendimos:

1. Es importante diferenciar una respuesta simulada de una respuesta real y no dar por hecho que una integración funciona hasta realizar las pruebas correspondientes.

---
### CONCLUSION:

Durante el desarrollo de TYR pudimos aplicar los conocimientos que adquirimos en el trayecto 1 y seguir mejorando nuestra forma de trabajar con la inteligencia artificial. Comenzamos con una idea que construimos entre todos los integrantes de la célula, luego pasamos a una maquetación con cuatro estados y finalmente avanzamos en la integración de un modelo de IA con reglas de privacidad y seguridad.

Este proyecto nos permitió entender que utilizar una IA no es solamente darle un prompt y esperar una respuesta, también es saber qué queremos conseguir, cómo vamos a proteger los datos de las personas y cuáles son los límites que debemos establecer. La organización del trabajo en equipo nos ayudó a tener una base sobre la cual podemos seguir trabajando y realizando mejoras, teniendo en cuenta las pruebas que aún quedan pendientes.


