# MarketLogic - X Edición Hackathon XarxaTec

**"El talento no es una cualidad estática; es una corriente que solo encuentra su verdadero valor cuando encuentra un canal donde fluir."**

MarketLogic es una solución desarrollada por un equipo de cuatro estudiantes de la Universitat Jaume I (UJI) durante la X Edición del Hackathon XarxaTec.

El proyecto nació como respuesta al reto planteado por la Cámara de Comercio y fue desarrollado a lo largo de varios meses de trabajo, mentorías y validaciones. La propuesta fue seleccionada como una de las finalistas de la competición.

Dentro del equipo participé como responsable técnico, colaborando en el diseño de la arquitectura del sistema, la implementación del chatbot y la integración entre los distintos componentes de la aplicación.

> **Demo en vivo:** [https://marketlogic-13.onrender.com](https://marketlogic-13.onrender.com)  
> *(Nota: El servidor está alojado en el plan gratuito de Render, por lo que la primera carga puede tardar entre 30 y 50 segundos mientras reactiva la instancia tras un periodo de inactividad).*

---

## Descripción

MarketLogic busca facilitar la conexión entre talento y tejido empresarial mediante un chatbot capaz de recopilar información sobre los usuarios y generar recomendaciones estratégicas adaptadas a distintos perfiles profesionales.

El proyecto combina procesamiento de lenguaje natural propio, almacenamiento de datos, visualización de información y una interfaz web ligera accesible desde el navegador.

---

## Características principales

- Motor de procesamiento de lenguaje natural propio (`nlp.js`) multiidioma (español, inglés y valenciano) basado en reglas, expresiones regulares y sistema de puntuación.
- API REST construida con Node.js y Express.
- Persistencia de datos mediante SQLite (`better-sqlite3`).
- Sistema de perfiles, preguntas y recomendaciones basado en archivos JSON.
- Interfaz web desarrollada con HTML, CSS y JavaScript sin frameworks externos.
- Módulo de análisis de datos en Python para explorar la información recopilada durante las pruebas.

---

## Arquitectura

### Backend

**Tecnologías:** Node.js, Express, `better-sqlite3`

El backend se encarga de:

- Gestionar las sesiones de usuario.
- Procesar las respuestas del chatbot mediante el motor `nlp.js`.
- Coordinar el flujo conversacional por etapas.
- Servir los archivos estáticos del frontend y exponer los endpoints de la API.

### Base de Datos

**Tecnologías:** SQLite y JSON

La información del sistema se almacena utilizando:

- `db.sqlite` para el registro de sesiones y respuestas.
- `profiles.json` para los perfiles definidos.
- `questions.json` para las preguntas del flujo.
- `recommendations.json` para las recomendaciones generadas.

### Analítica de Datos

**Tecnologías:** Python, Pandas, Matplotlib y Seaborn

El directorio `analizar_Market` contiene diferentes notebooks y scripts utilizados para:

- Explorar los datos generados por el sistema.
- Limpiar y transformar registros.
- Analizar distribuciones de perfiles.
- Generar gráficos y visualizaciones.

### Frontend

**Tecnologías:** HTML5, CSS3 y JavaScript

La interfaz web permite interactuar con el chatbot desde el navegador mediante una aplicación ligera desarrollada desde cero.

---

## Estructura del Proyecto

```text
.
├── analizar_Market/
│   ├── data/
│   ├── notebooks/
│   ├── reports/
│   └── src/
│
├── backend/
│   ├── server.js
│   ├── nlp.js
│   └── db.sqlite
│
├── database/
│   ├── profiles.json
│   ├── questions.json
│   └── recommendations.json
│
├── docs/
│
├── frontend/
│   ├── index.html
│   ├── styles.css
│   └── app.js
│
├── versiones_chatbot/
├── package.json
├── package-lock.json
└── README.md
```

---

## Tecnologías Utilizadas

### Desarrollo Web

- HTML5
- CSS3
- JavaScript
- Node.js
- Express

### Procesamiento del Lenguaje Natural

- Motor NLP propio en JavaScript (`nlp.js`)

### Datos y Visualización

- Python
- Pandas
- Matplotlib
- Seaborn

### Persistencia

- SQLite (`better-sqlite3`)

### Herramientas

- Git
- GitHub
- Render (Despliegue)

---

## Instalación y ejecución en local

### Requisitos

- Node.js 18 o superior
- npm
- Python 3 (opcional, para el módulo de análisis)

### Clonar el repositorio

```bash
git clone [https://github.com/ProgrammerApasionated/MarketLogic.git](https://github.com/ProgrammerApasionated/MarketLogic.git)
cd MarketLogic
```

### Instalar dependencias e iniciar el servidor

Ejecuta los siguientes comandos desde la raíz del proyecto:

```bash
npm install
npm start
```

Por defecto, la aplicación estará disponible en:

```text
http://localhost:3000
```

### Ejecutar el módulo de análisis

Instalar dependencias de Python:

```bash
pip install pandas matplotlib seaborn
```

Ejecutar los scripts o notebooks incluidos en `analizar_Market` según el análisis que se quiera realizar.

---

## Lo que aprendimos

Durante el desarrollo del proyecto trabajamos con conceptos que iban más allá de los contenidos que habíamos visto hasta ese momento en la carrera:

- Diseño de APIs REST y arquitectura cliente-servidor.
- Gestión de estados en aplicaciones conversacionales.
- Procesamiento de lenguaje natural y clasificación por reglas.
- Persistencia de datos con SQLite.
- Análisis y visualización de datos con Python.
- Despliegue en la nube y gestión de dependencias en producción.
- Trabajo colaborativo utilizando Git y GitHub.
- Presentación y defensa técnica de una solución ante un jurado.

---

## Equipo

Proyecto desarrollado por cuatro estudiantes de la Universitat Jaume I (UJI) durante la X Edición del Hackathon XarxaTec.

---

## Reconocimiento

MarketLogic fue seleccionado como proyecto finalista en la X Edición del Hackathon XarxaTec.

**"La mejor manera de predecir el futuro es inventándolo." — Alan Kay**