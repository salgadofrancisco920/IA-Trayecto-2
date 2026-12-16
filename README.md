
<div align="center">

### Team Tier contributors
* Jose Daniel Pabon Villanueva
* Francisco Javier Salgado Hernandez
* Diego Alejandro Agudelo Torres
* Esnaider Andrey Muñoz Velez

---

# ⚔️ TYR

<img src="./assets/img/tyr-logo.png" alt="Logo oficial de TYR" width="180">

### Inteligencia con carácter

**Asistente de inteligencia artificial para una experiencia de mensajería inteligente.**

<!-- Badges de tecnologías -->
<p>
  <img src="https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white" alt="HTML5">
  <img src="https://img.shields.io/badge/CSS3-1572B6?style=for-the-badge&logo=css3&logoColor=white" alt="CSS3">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Git-F05032?style=for-the-badge&logo=git&logoColor=white" alt="Git">
  <img src="https://img.shields.io/badge/GitHub%20Pages-222222?style=for-the-badge&logo=githubpages&logoColor=white" alt="GitHub Pages">
</p>

<!-- Badges de herramientas de IA -->
<p>
  <img src="https://img.shields.io/badge/IA-7C3AED?style=for-the-badge" alt="IA">
  <img src="https://img.shields.io/badge/ChatGPT-74AA9C?style=for-the-badge&logo=openai&logoColor=white" alt="ChatGPT">
  <img src="https://img.shields.io/badge/Gemini-8E75B2?style=for-the-badge&logo=googlegemini&logoColor=white" alt="Gemini">
  <img src="https://img.shields.io/badge/Claude-D97757?style=for-the-badge&logo=claude&logoColor=white" alt="Claude">
  <img src="https://img.shields.io/badge/OpenCode-111111?style=for-the-badge" alt="OpenCode">
</p>

</div>

---

## 📌 Descripción

TYR es un prototipo de asistente de inteligencia artificial diseñado para optimizar la experiencia de mensajería. Busca facilitar la comprensión de conversaciones, identificar información relevante y generar sugerencias de respuesta bajo principios de inteligencia artificial ética y responsable.

## 🎯 Objetivo del proyecto

Desarrollar una experiencia de mensajería asistida por inteligencia artificial que permita comprender mejor las conversaciones, reconocer información importante y apoyar al usuario en la generación de respuestas.

## 🧰 Tecnologías y herramientas

### Lenguajes y tecnologías

- **HTML5:** estructura de la interfaz.
- **CSS3:** estilos y presentación visual.
- **Python:** tecnología indicada para el proyecto.

### Herramientas de inteligencia artificial

- **ChatGPT:** apoyo en la generación y revisión de ideas.
- **Gemini:** apoyo en la investigación y la exploración de soluciones.
- **Claude:** apoyo en el desarrollo de la maquetación y la integración con IA.
- **OpenCode:** apoyo en la generación de código del backend.

### Herramientas y plataformas

- **Git:** control de versiones.
- **GitHub Pages:** publicación y alojamiento del proyecto.

## ✨ Características principales

- 💬 Interfaz conversacional.
- 🧠 Simulación de respuestas de inteligencia artificial.
- 📝 Resumen de conversaciones.
- 📌 Identificación de decisiones y compromisos.
- 💡 Sugerencias de respuestas.
- 🎭 Personalización del tono.
- 🕒 Historial de conversación durante la sesión.
- ⚙️ Gestión centralizada de estados.
- 🛠️ Panel de pruebas para desarrolladores.
- ⚠️ Manejo de errores y reintentos.

## 📁 Estructura del proyecto

```text
IA-Trayecto-2/
├── assets/
│   └── img/
│       └── tyr-logo.png       # Logo oficial del proyecto
├── backend/
│   └── server.py              # Servidor proxy en Python
├── css/
│   └── styles.css             # Estilos de la interfaz
├── tests/
│   └── run_tests.py           # Pruebas del proyecto
├── .gitignore                 # Archivos excluidos de Git (Python y claves)
├── bitacora.md                # Documentación del proceso
├── index.html                 # Estructura de la aplicación
└── README.md                  # Documentación general
```

## 🎨 Diseño y experiencia de usuario

### Identidad visual

TYR utiliza una identidad visual inspirada en una estética tecnológica y minimalista.

### Paleta de colores

| Color | Código HEX | Aplicación |
|---|---|---|
| Negro obsidiana | `#0B0E14` | Fondo base del asistente. |
| Gris pizarra | `#131822` | Paneles y componentes secundarios. |
| Titanio | `#8E9BAE` | Textos secundarios e iconografía. |
| Plata | `#E2E8F0` | Textos principales. |
| Cian eléctrico | `#00F0FF` | Elementos interactivos y efectos luminosos. |
| Verde esmeralda | `#00E676` | Indicadores positivos. |
| Ámbar | `#FFB020` | Advertencias. |
| Rojo | `#FF4D4D` | Errores y alertas. |

### Tipografía

- **Cinzel:** utilizada en títulos y elementos de identidad visual, reforzando la inspiración mitológica del asistente.
- **Sora:** utilizada en textos, botones y componentes de la interfaz, favoreciendo la legibilidad y la estética tecnológica.

### Estados de la interfaz

| Estado | Identificador | Descripción |
|---|---|---|
| Inicial | `empty` | Estado inicial del asistente. |
| Cargando | `loading` | Simulación del procesamiento de información. |
| Respuesta | `response` | Presentación de los resultados. |
| Error | `error` | Gestión de errores y reintentos. |

## 🏗️ Arquitectura y funcionamiento

### Componentes principales

| Componente | Responsabilidad |
|---|---|
| `TyrStateManager` | Gestión de estados e historial. |
| `runTyrAgent()` | Simulación del procesamiento del asistente. |
| `render()` | Actualización de la interfaz. |
| `escapeHtml()` | Escape de caracteres HTML. |
| Event Listeners | Gestión de las interacciones del usuario. |

### Flujo de funcionamiento

1. El usuario abre el asistente mediante la burbuja flotante.
2. Introduce una solicitud o selecciona una acción rápida.
3. El gestor de estados actualiza la interfaz al estado `loading`.
4. Se aplican las validaciones y restricciones correspondientes.
5. La solicitud se procesa mediante la simulación local o el servidor proxy, según la configuración disponible.
6. El asistente organiza la información obtenida.
7. La interfaz cambia al estado `response` y presenta los resultados.
8. Si ocurre un fallo, se activa el estado `error`, permitiendo al usuario realizar un nuevo intento.

### Decisiones técnicas

- **Variables CSS:** centralización de los colores para facilitar el mantenimiento y garantizar la consistencia visual.

- **Gestión centralizada de estados:** utilización de `TyrStateManager` para administrar el comportamiento de la interfaz y el historial de conversación.

- **Separación de responsabilidades:** organización de la estructura HTML, los estilos CSS y el servidor desarrollado en Python.

- **Servidor proxy:** implementación de un servidor Python para gestionar la comunicación con servicios externos de inteligencia artificial.

- **Protección de credenciales:** utilización de variables de entorno para evitar la exposición directa de las claves de acceso.

- **Filtros de privacidad:** incorporación de mecanismos de protección de información personal y contenido sensible.

- **Control de versiones:** utilización de Git y GitHub para gestionar los cambios y facilitar el trabajo colaborativo.

## 🛡️ Inteligencia artificial ética y responsable

El proyecto contempla los siguientes aspectos:

- **Privacidad y protección de datos.**
- **Prevención de sesgos.**
- **Transparencia y explicabilidad.**
- **Consentimiento del usuario.**
- **Gestión de la memoria.**
- **Tratamiento de situaciones de alto impacto.**
- **Supervisión humana.**

## 🤖 Evaluación de modelos de inteligencia artificial

### Modelos evaluados

- Gemma 4 31B.
- Nemotron 3 Ultra.
- ERNIE-5.5-Flash-Preview.

### Criterios de evaluación

| Criterio | Descripción | Ponderación |
|---|---|---|
| Pendiente de documentar | Pendiente de documentar | Pendiente de documentar |

### Matriz comparativa

| Modelo | Puntuación | Observaciones |
|---|---:|---|
| Gemma 4 31B | Pendiente | Pendiente |
| Nemotron 3 Ultra | Pendiente | Pendiente |
| ERNIE-5.5-Flash-Preview | Pendiente | Pendiente |

### Modelo seleccionado

**ERNIE-5.5-Flash-Preview**

#### Justificación de la selección

Pendiente de documentar.

## 🚀 Instalación y ejecución

### Requisitos previos

- Navegador web moderno.
- Editor de código.
- Git.
- Live Server (opcional).

### Pasos

1. **Clonar el repositorio:**

   ```bash
   git clone https://github.com/Daniel696996/Trayecto2-IA.git
   ```

2. **Acceder al directorio del proyecto:**

   ```bash
   cd Trayecto2-IA
   ```

3. **Abrir el proyecto en Visual Studio Code:**

   ```bash
   code .
   ```

4. **Ejecutar la aplicación:**

   Abre `index.html` directamente en el navegador o utiliza la extensión Live Server de Visual Studio Code.

## 🧪 Pruebas y validaciones

| Prueba | Resultado esperado | Resultado obtenido | Estado |
|---|---|---|---|
| Ejecución de pruebas automatizadas | Verificar el cumplimiento del comportamiento esperado del sistema. | Pendiente de verificar | Pendiente |

El proyecto cuenta con el archivo `tests/run_tests.py`, destinado a la ejecución de pruebas automatizadas. Los resultados obtenidos deberán documentarse una vez realizadas las pruebas correspondientes.

## 📊 Estado actual del proyecto

Actualmente, TYR funciona como un prototipo con respuestas simuladas.



### ⚠️ Limitaciones del proyecto

---
### 🔮 Próximas mejoras

---
### 📅 Evolución del proyecto

### Semana 1 — Diseño y prototipado

- **Objetivo:** diseñar y desarrollar un prototipo de asistente de inteligencia artificial aplicado a un entorno de mensajería.

- **Actividades realizadas:** distribución de responsabilidades, definición de la identidad visual, diseño de la colorimetría, elaboración y unificación de prompts, desarrollo de la maquetación e implementación de los estados de la interfaz.

- **Resultados obtenidos:** desarrollo de un prototipo interactivo con una identidad visual propia y cuatro estados principales: inicial, cargando, respuesta y error.

### Semana 2 — Inteligencia artificial responsable

- **Objetivo:** incorporar principios éticos, mecanismos de privacidad y restricciones de seguridad dentro del funcionamiento del asistente.

- **Actividades realizadas:** implementación de restricciones éticas, incorporación de filtros de privacidad, desarrollo del servidor proxy en Python, incorporación de pruebas automatizadas y actualización de la documentación del proyecto.

- **Resultados obtenidos:** incorporación de mecanismos iniciales de protección de información personal y una estructura preparada para establecer comunicación con servicios externos de inteligencia artificial.

### Semana 3 — Evaluación y selección de modelos

- **Objetivo:** identificar un modelo de inteligencia artificial que se adapte a las necesidades funcionales, técnicas y éticas del asistente TYR.

- **Actividades realizadas:** identificación de los modelos candidatos y selección de ERNIE-5.5-Flash-Preview como modelo para la evolución del proyecto. Los detalles del proceso de evaluación se encuentran pendientes de documentar.

- **Resultados obtenidos:** selección de ERNIE-5.5-Flash-Preview. Los resultados cuantitativos de la evaluación comparativa y la validación de su integración se encuentran pendientes de documentar.

## 👨‍💻 Equipo de desarrollo

### ⚔️ Team Tier

| Integrante | Rol | Responsabilidad | GitHub |
|---|---|---|---|
| José Daniel Pabón Villanueva | Backend | Desarrollo del backend y de la página con herramientas de IA. | [@Dani3VILL_99](https://github.com/Dani3VILL_99) |
| Francisco Javier Salgado Hernández | Frontend | Diseño de la colorimetría y del estilo del asistente de IA. | [@salgadofrancisco920](https://github.com/salgadofrancisco920) |
| Diego Alejandro Agudelo Torres | Unificación de prompts | Unificar los prompts y los ajustes de los demás integrantes. | [@alejo761-collab](https://github.com/alejo761-collab) |
| Esnaider Andrey Muñoz Velez | Documentador | Verificar que el trabajo cumpla con lo requerido en la documentación. | [@Lumine](https://github.com/Lumine) |

### 📧 Contacto de los integrantes

- **José Daniel Pabón Villanueva:** danielpabon899@gmail.com
- **Francisco Javier Salgado Hernández:** salgadofrancisco920@gmail.com
- **Diego Alejandro Agudelo Torres:** alejandroagudelo761@gmail.com
- **Esnaider Andrey Muñoz Velez:** luminevelez@gmail.com

## 🏫 Contexto académico

- **Institución:** RIWI.
- **Clan:** TESLA.
- **Proyecto:** Trayecto 2 de Inteligencia Artificial.
- **Equipo:** Team Tier.
- **Año:** 2026.

## 📝 Conclusiones

El desarrollo de TYR permitió aplicar conocimientos relacionados con el diseño de interfaces, desarrollo frontend, backend, ingeniería de prompts e inteligencia artificial responsable.

Mediante el trabajo colaborativo, Team Tier desarrolló un prototipo de asistente con una identidad visual propia, gestión de estados y mecanismos orientados a la protección de información personal.

El proyecto permitió comprender la importancia de establecer restricciones éticas, proteger los datos del usuario y mantener la supervisión humana durante el uso de herramientas de inteligencia artificial.

TYR representa una base para continuar desarrollando soluciones tecnológicas que prioricen la seguridad, la innovación y la experiencia del usuario.

---

<div align="center">

<img src="./assets/img/tyr-logo.png" alt="Logo de TYR" width="80">

### ⚔️ TYR

**Inteligencia con carácter.**

Desarrollado con 💻, 🧠 y ⚡ por **Team Tier**.

*«Roma caerá, pero no caeremos con Roma.»*

**RIWI — 2026**

</div>
