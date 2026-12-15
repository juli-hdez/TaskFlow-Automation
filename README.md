# TaskFlow API Test Automation

Suite de pruebas automatizadas de API REST desarrollada en Python con **pytest** y **requests** para validar los endpoints principales de **TaskFlow** (`/api/v1`).

## Estructura del proyecto

```text
TaskFlow-Automation/
├── tests/
│   ├── conftest.py          # Fixtures compartidas (URL base, usuarios dinámicos y headers con token)
│   ├── test_auth.py         # Registro, inicio de sesión, cierre de sesión y manejo de credenciales
│   ├── test_tasks.py        # Creación y listado de tareas, validación de datos y control de acceso
│   └── test_dashboard.py    # Consulta de resumen de métricas y validación de acceso autenticado
└── .gitignore

```

## Cobertura de pruebas

- **Autenticación (`/auth`):** registro con usuarios únicos por ejecución (`uuid`), login con obtención de token Bearer, rechazo de usuarios duplicados o credenciales inválidas (`400`/`401`/`409`) y cierre de sesión.
- **Gestión de tareas (`/tasks`):** creación (`201`), consulta del listado verificando la estructura JSON (`items`), bloqueo de peticiones sin token (`401`) y rechazo de entradas inválidas (`400`/`422`).
- **Dashboard (`/dashboard/summary`):** consulta de resumen autenticado (`200`), verificación de actualización al registrar nuevas tareas y bloqueo sin autenticación (`401`).

## Requisitos y ejecución

1. Clonar el repositorio e instalar dependencias:
   ```bash
   pip install pytest requests
   ```
2. Asegurarse de tener el servidor local de TaskFlow corriendo en `[http://127.0.0.1:8000](http://127.0.0.1:8000)`.
3. Ejecutar toda la suite desde la raíz del proyecto:
   ```bash
   pytest
   ```