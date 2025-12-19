# Web Calculator 🧮

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.121+-green.svg)](https://fastapi.tiangolo.com)
[![Reflex](https://img.shields.io/badge/Reflex-0.6+-purple.svg)](https://reflex.dev)
[![License](https://img.shields.io/badge/License-CC--BY--NC--ND--4.0-orange.svg)](LICENSE)

Web calculator application with FastAPI backend and Reflex frontend. Built with async-first architecture, full observability, and comprehensive testing.

## 🎨 UI Preview

![Calculadora Web - Diseño Moderno](docs/images/calculator-ui.svg)

*Interfaz moderna de la calculadora con tema oscuro, historial de operaciones y animaciones fluidas*

### ✨ Características de la UI

- **Tema Oscuro Premium** - Diseño neomórfico con gradientes sutiles
- **Historial de Operaciones** - Panel lateral con todas las operaciones realizadas
- **Animaciones Suaves** - Transiciones y efectos hover en todos los botones
- **Vista Previa de Operaciones** - Muestra la operación actual antes del resultado
- **Manejo Visual de Errores** - Alertas con iconos para errores de cálculo
- **Botones Especiales**:
  - 🔢 Números del 0-9 con efecto 3D
  - ➕ Operadores básicos (+, -, ×, ÷)
  - 🔧 Funciones avanzadas (^, %)
  - ⌫ Backspace para borrar dígito por dígito
  - 🕐 Historial con timestamps

## 📋 Overview

Web calculator with RESTful API and modern web interface:

- **Calculator Operations** - Add, subtract, multiply, divide, power, modulo
- **FastAPI Backend** - RESTful endpoints with automatic OpenAPI documentation
- **Reflex Frontend** - Modern, reactive web UI for calculator operations
- **Monorepo Structure** - Separate API and library packages managed by `uv`
- **Full Validation** - Error handling for division by zero, invalid operations
- **OpenTelemetry** - Built-in observability with traces and logs
- **Comprehensive Tests** - Unit tests for operations, E2E tests for API
- **Type Safety** - Pydantic models and type hints throughout

### Architecture

```text
src/
├── calculator_api/        # FastAPI web service + Reflex frontend
│   ├── main.py           # FastAPI application entry point
│   ├── calculator_app.py # Reflex web UI application
│   ├── config/           # Environment configuration
│   ├── core/             # Telemetry, middleware, utilities
│   ├── routers/          # API endpoint definitions
│   │   ├── calculator.py # Calculator operations endpoints
│   │   └── test.py       # Health check and test endpoints
│   ├── models/           # Pydantic data models
│   │   └── calculator.py # Calculator request/response models
│   └── tests/            # API tests
│       ├── e2e/          # End-to-end API tests (no mocking)
│       │   └── test_calculator_api.py
│       └── unit/         # Unit tests (fast, isolated)
│
└── calculator_lib/        # Reusable calculator logic
    ├── services/         # Core calculator operations
    │   └── calculator.py # Math operations (add, subtract, etc.)
    └── tests/            # Library tests
        ├── e2e/          # End-to-end tests
        └── unit/         # Unit tests for math operations
            └── test_calculator.py
```

## 🎯 Using This Template

### 1. Create Your Project

Click "Use this template" button or:

```bash
git clone https://github.com/IHCantabria/fastapi-template.git your-project-name
cd your-project-name
```

### 2. Rename Variables

**📦 Nombres de paquetes:**

- Renombrar carpetas:
  - `src/template_api/` → `src/your_api_name/`
  - `src/template_lib/` → `src/your_lib_name/`
- Actualizar en `pyproject.toml` raíz: `members = ["src/your_api_name", "src/your_lib_name"]`
- Actualizar en `src/your_api_name/pyproject.toml`: `name = "your-api-name"`
- Actualizar en `src/your_lib_name/pyproject.toml`: `name = "your-lib-name"`
- Actualizar en `.bumpversion.cfg`: rutas de los archivos pyproject.toml
- Buscar y reemplazar en **todos los archivos Python**: `template_api` → `your_api_name` y `template_lib` → `your_lib_name`

**👤 Metadata de autor:**

- Actualizar en ambos `pyproject.toml` de los paquetes:
  - `name = "Your Name"`
  - `email = "your.email@example.com"`

**🐳 Configuración Docker:**

- `Dockerfile`: Cambiar `ARG APP_NAME=fastapi-lib-template` → `ARG APP_NAME=your-project-name`
- `.github/workflows/release.yml`: Cambiar `docker-image-name` por el nombre de tu imagen Docker

**🔧 DevContainer:**

- `.devcontainer/devcontainer.json`: Cambiar `"name": "fastapi-lib-template"` → `"name": "your-project-name"`

**⚙️ GitHub Actions:**

- `.github/workflows/release.yml`: Verificar nombres de ramas (`main`, `develop`) y ajustar según tu estrategia de branching

**🌐 Variables de entorno:**

- `.env`: Actualizar `OTEL_SERVICE_NAME=your-service-name`

**Comando para verificar:**

```bash
# Buscar referencias no renombradas
grep -r "template_api\|template_lib\|template-api\|fastapi-lib-template" \
  --exclude-dir={.venv,__pycache__,.git} \
  --exclude="*.md"  # Excluir documentación
```

### 3. Configure Environment

```bash
# Copy environment template
cp .env .env.local

# Edit .env.local with your settings
# At minimum, update:
# - OTEL_SERVICE_NAME
# - API_PREFIX (if needed)
# - OTEL_EXPORTER_OTLP_ENDPOINT (if using observability)
```

## 🚀 Quick Start

### Prerequisites

- **Python** ≥ 3.9 (tested up to 3.13)
- **uv** package manager (recommended) or pip/venv

### Installation

```bash
# Clone repository
git clone <repository-url>
cd web-calculator

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies (recommended: uv)
uv sync --frozen

# Or use pip
pip install -e ".[dev]"
```

### Running the Application

#### Option 1: FastAPI Backend Only

```bash
# Development server with auto-reload
python -m uvicorn calculator_api.main:app --app-dir src --reload

# Custom host/port
python -m uvicorn calculator_api.main:app --app-dir src --host 0.0.0.0 --port 8080 --reload
```

Visit <http://localhost:8000/docs> for interactive API documentation (Swagger UI).

#### Option 2: Reflex Web UI

```bash
# Run Reflex frontend (includes API calls to backend)
# Important: First, make sure FastAPI is running on port 8000
reflex run
```

This will start:

- **Frontend UI**: <http://localhost:3000>
- **Reflex Backend**: <http://localhost:8001>

**Prerequisites**:

1. Install system package: `sudo apt-get install -y unzip` (Linux only)
2. FastAPI must be running on port 8000 (`uvicorn calculator_api.main:app --app-dir src`)

**Important**: The `--app-dir src` flag is required because packages are located in `src/`, not at repo root.

### Running Tests

```bash
# All tests
pytest .

# With verbose output
pytest -v

# Specific test file
pytest src/calculator_api/tests/e2e/test_calculator_api.py -v
pytest src/calculator_lib/tests/unit/test_calculator.py -v

# With coverage
coverage run
coverage report
coverage html  # Open htmlcov/index.html
```

## 📡 API Endpoints

All calculator endpoints are available at `/v1/public/calculator`:

### Calculator Operations

| Endpoint                      | Method | Description                      | Request Body                                    | Response               |
|------------------------------|--------|----------------------------------|-------------------------------------------------|------------------------|
| `/v1/public/calculator/add`      | POST   | Sum multiple numbers             | `{"operands": [10, 5, 3]}`                      | `{"result": 18.0}`     |
| `/v1/public/calculator/subtract` | POST   | Subtract two numbers             | `{"operand1": 20, "operand2": 7}`               | `{"result": 13.0}`     |
| `/v1/public/calculator/multiply` | POST   | Multiply multiple numbers        | `{"operands": [3, 4, 2]}`                       | `{"result": 24.0}`     |
| `/v1/public/calculator/divide`   | POST   | Divide two numbers               | `{"operand1": 20, "operand2": 4}`               | `{"result": 5.0}`      |
| `/v1/public/calculator/power`    | POST   | Raise base to exponent power     | `{"base": 2, "exponent": 3}`                    | `{"result": 8.0}`      |
| `/v1/public/calculator/modulo`   | POST   | Calculate modulo (remainder)     | `{"operand1": 17, "operand2": 5}`               | `{"result": 2.0}`      |

### Example Usage

```bash
# Addition
curl -X POST "http://localhost:8000/v1/public/calculator/add" \
  -H "Content-Type: application/json" \
  -d '{"operands": [10, 5, 3]}'

# Division
curl -X POST "http://localhost:8000/v1/public/calculator/divide" \
  -H "Content-Type: application/json" \
  -d '{"operand1": 20, "operand2": 4}'

# Power
curl -X POST "http://localhost:8000/v1/public/calculator/power" \
  -H "Content-Type: application/json" \
  -d '{"base": 2, "exponent": 3}'
```

### Error Handling

The API provides detailed error messages:

- **400 Bad Request**: Invalid operation (e.g., division by zero, 0^0)
- **413 Request Entity Too Large**: Result too large to represent
- **422 Unprocessable Entity**: Invalid input format or missing fields
- **500 Internal Server Error**: Unexpected calculation error

## 🌐 Environment Variables

All environment variables are managed in [src/calculator_api/config/env.py](src/calculator_api/config/env.py).

### Required Variables

| Variable          | Default      | Description                                                |
|-------------------|--------------|------------------------------------------------------------|
| `APP_ENVIRONMENT` | `local`      | Environment mode: `local`, `development`, or `production`  |
| `API_PREFIX`      | `/v1/public` | API route prefix                                           |

### Optional Variables

| Variable                           | Default                                                 | Description                                  |
|------------------------------------|---------------------------------------------------------|----------------------------------------------|
| `API_ROOT_PATH`                    | `/calculator-api`                                       | Root path for proxy deployments              |
| `TMP_DIR`                          | `tmp`                                                   | Temporary files directory                    |
| `EXPORT_TRACES`                    | `false`                                                 | Enable OpenTelemetry trace export            |
| `OTEL_SERVICE_VERSION`             | `0.2.3`                                                 | Service version for telemetry                |
| `OTEL_EXPORTER_OTLP_ENDPOINT`      | `http://host.docker.internal:5341/ingest/otlp/v1`      | OTLP collector endpoint                      |
| `OTEL_EXPORTER_OTLP_PROTOCOL`      | `http/protobuf`                                         | Protocol: `grpc` or `http/protobuf`          |
| `OTEL_PYTHON_LOG_CORRELATION`      | `true`                                                  | Enable log correlation with traces           |
| `OTEL_PYTHON_LOG_LEVEL`            | `debug`                                                 | Python logging level for OpenTelemetry       |
| `OTEL_PYTHON_EXCLUDED_URLS`        | `/,/calculator-api,/static,/docs,/openapi.json,/redoc` | Paths to exclude from tracing                |

### Example `.env` File

```bash
# Application environment
APP_ENVIRONMENT=local

# Root path for deployment behind a reverse proxy
API_ROOT_PATH=/calculator-api
API_PREFIX=/v1/public

# Directory path for data
TMP_DIR=tmp

# OpenTelemetry - Observability configuration
EXPORT_TRACES=false

OTEL_SERVICE_VERSION=0.2.3
OTEL_EXPORTER_OTLP_ENDPOINT=http://host.docker.internal:5341/ingest/otlp/v1
OTEL_EXPORTER_OTLP_PROTOCOL=http/protobuf
OTEL_PYTHON_LOG_CORRELATION=true
OTEL_PYTHON_LOG_LEVEL=debug
OTEL_PYTHON_LOG_FORMAT="'%(asctime).19s %(levelname)8s - %(message)s [%(name)s.py:%(lineno)d]'"
OTEL_PYTHON_FASTAPI_EXCLUDED_URLS="static"
OTEL_PYTHON_EXCLUDED_URLS="/,/calculator-api,/static,/docs,/openapi.json,/favicon.ico,/redoc"
```

## 📦 Dependencies

### Core Dependencies (API)

| Package              | Purpose                                      |
|----------------------|----------------------------------------------|
| **FastAPI** ≥0.121.2 | Modern async web framework                   |
| **Reflex** ≥0.6.8    | Frontend web UI framework                    |
| **Uvicorn**          | ASGI server                                  |
| **Pydantic**         | Data validation and serialization            |
| **OpenTelemetry**    | Distributed tracing and observability        |
| **httpx**            | Async HTTP client                            |

### Library Dependencies

| Package | Purpose                          |
|---------|----------------------------------|
| None    | Pure Python calculator functions |

### Development Tools

| Package | Purpose |
|---------|---------|
| **pytest** | Testing framework |
| **coverage** | Code coverage analysis |
| **ruff** | Linting and formatting |

### Workspace Management

This project uses **uv workspace** to manage multiple packages:

```toml
[tool.uv.workspace]
members = ["src/template_api", "src/template_lib"]
```

The API depends on the library via workspace dependency:

```toml
[tool.uv.sources]
lib = { workspace = true }
```

## 📚 API Endpoints

### Test Router (`/v1/public/test`)

Example endpoints demonstrating FastAPI patterns and OpenTelemetry integration:

| Endpoint | Method | Description | Purpose |
|----------|--------|-------------|----------|
| `/healthcheck` | GET | Service health check | Verify API is running |
| `/error` | GET | Error handling demo | Exception handling with traceback logging |
| `/external-call` | GET | External HTTP call | Automatic tracing of external services |
| `/processing` | GET | Multi-step workflow | Nested spans + library function call |

### Adding New Endpoints

1. Create router in [src/template_api/routers/](src/template_api/routers/)

2. Use `env.API_PREFIX` for consistency:

    ```python
    from template_api.config.env import env
    from fastapi import APIRouter

    router = APIRouter(tags=["MyFeature"], prefix=env.API_PREFIX + "/myfeature")

    @router.get("/")
    async def my_endpoint():
        return {"message": "Hello"}
    ```

3. Register in [src/template_api/main.py](src/template_api/main.py):

    ```python
    from template_api.routers.myfeature import router as myfeature_router
    app.include_router(myfeature_router)
    ```

## 🧪 Testing

### Running Tests

```bash
# All tests (both packages)
pytest .

# API E2E tests
pytest src/template_api/tests/e2e/ -v

# API unit tests
pytest src/template_api/tests/unit/ -v

# Library tests
pytest src/template_lib/tests/ -v

# Skip slow tests
pytest -m "not slow"

# With coverage
coverage run
coverage report
coverage html  # Open htmlcov/index.html
```

### Test Organization

Tests are organized in **two levels** per package:

```
src/template_api/tests/
├── e2e/              # End-to-end tests (no mocking)
│   └── test_basics.py
└── unit/             # Unit tests (fast, isolated)

src/template_lib/tests/
├── e2e/              # End-to-end tests
└── unit/             # Unit tests
```

**E2E Tests** - Real integration, no mocking:

```python
import pytest
from fastapi.testclient import TestClient
from template_api.main import app

@pytest.mark.e2e
def test_healthcheck(client: TestClient):
    response = client.get("/v1/public/test/healthcheck")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"
```

**Unit Tests** - Fast, isolated:

```python
from template_lib.services.processing import process_data

def test_processing():
    result = process_data("test input")
    assert result == "TEST INPUT"
```

## 🔍 Observability

### OpenTelemetry Integration

This template includes full OpenTelemetry instrumentation for:

- **Traces**: Automatic span creation for HTTP requests, database calls, and custom operations
- **Logs**: Correlated with trace context for easy debugging
- **Metrics**: Service performance and resource usage

### Configuration

Telemetry is configured in [src/template_api/core/telemetry.py](src/template_api/core/telemetry.py):

```python
# Setup happens in lifespan context BEFORE any logging
setup_opentelemetry()
```

### Conditional Tracing

- **`EXPORT_TRACES=true`**: Exports to OTLP endpoint (production/staging)
- **`EXPORT_TRACES=false`**: Uses `LoggingMiddleware` for local debugging

### Using Traces in Code

```python
from opentelemetry import trace

tracer = trace.get_tracer(__name__)

@router.get("/my-endpoint")
async def my_endpoint():
    with tracer.start_as_current_span("custom_operation"):
        # Your code here - automatically traced
        result = await process_data()
    return result
```

### Visualization

Compatible with:

- **Jaeger** - Distributed tracing UI
- **Zipkin** - Trace visualization
- **Grafana Tempo** - Trace storage and querying
- **Seq** - Structured logs with trace correlation

## 🐳 Deployment

### Docker

```bash
# Build image
docker build -t your-api-name:latest .

# Run container
docker run -p 8000:8000 \
  -e APP_ENVIRONMENT=production \
  -e API_PREFIX=/v1/public \
  -e OTEL_EXPORTER_OTLP_ENDPOINT=http://collector:4318/v1 \
  your-api-name:latest
```

### Production Considerations

- Set `APP_ENVIRONMENT=production`
- Configure OTLP endpoint for observability
- Use secrets management for sensitive env vars
- Enable HTTPS/TLS termination at load balancer
- Set appropriate resource limits (CPU/memory)
- Configure health check endpoints for orchestration

## ⚙️ Development

### Package Manager: UV

**Recommended** for faster dependency resolution and workspace management:

```bash
# Install dependencies
uv sync --frozen

# Update lockfile
uv lock --upgrade

# Add dependency to API package
uv add --package template-api fastapi-users

# Add dependency to library package
uv add --package template-lib pandas

# Add development dependency (workspace level)
uv add --dev pytest-asyncio
```

**Important**: In monorepo workspaces, always specify `--package <package-name>` to define which package receives the dependency (`template-api` or `template-lib`).

### Code Quality

```bash
# Format code
ruff format .

# Lint and auto-fix
ruff check . --fix
```

Configuration in [pyproject.toml](pyproject.toml):

- Line length: 120
- Notable rule ignores: `D100` (module docstrings), `T201` (print allowed), `EM101` (inline exception messages)

### Dev Container

Pre-configured development environment in [.devcontainer/devcontainer.json](.devcontainer/devcontainer.json):

- **Base**: Ubuntu 22.04
- **Tools**: Python, uv, Ruff, git, zsh
- **Extensions**: Python, Pylance, Jupyter, TOML, YAML, etc.
- **Shell**: Zsh with syntax highlighting and autosuggestions

**Usage**:

1. Install VS Code extension: **Dev Containers**
2. `Ctrl+Shift+P` → **Dev Containers: Reopen in Container**
3. Environment ready immediately

### Project Patterns

#### Logging Convention

Use emoji prefixes for visual clarity (consistent throughout codebase):

```python
logger.info("🚀 Starting application")
logger.warning("⚠️ Configuration missing")
logger.error("❌ Operation failed")
logger.info("✅ Successfully completed")
logger.debug("🔍 Debugging info")
logger.info("📊 Processing data")
```

#### Router Pattern

Always use `env.API_PREFIX` for environment-specific routing:

```python
router = APIRouter(tags=["Feature"], prefix=env.API_PREFIX + "/feature")
```

#### Cross-Package Imports

Import library functions directly in API:

```python
from template_lib.services.processing import process_data
```

Workspace dependency ensures availability without separate installation.

## 🤝 Contributing

### Code Style

- Follow PEP 8 guidelines
- Use type hints for all function signatures
- Write docstrings for public APIs
- Keep functions focused and small
- Use async/await for I/O operations

### Pull Request Process

1. Create feature branch from `main`
2. Make changes with clear commit messages
3. Run tests and ensure coverage
4. Format with `ruff format .`
5. Fix linting issues with `ruff check . --fix`
6. Submit PR with description of changes

## 📋 License

This project is licensed under **CC-BY-NC-ND-4.0**. See [LICENSE](LICENSE) for details.

**Summary**:

- ✅ Commercial use allowed
- ✅ Modification allowed
- ✅ Distribution allowed
- ❌ Must give credit
- ❌ Cannot use for commercial purposes
- ❌ Cannot distribute modified versions

## 👥 Credits

**Developed by**: [Germán Aragón](https://github.com/aragong)  
**Organization**: [IHCantabria](https://ihcantabria.com/en)

---

<div align="center">

**[⬆ Back to Top](#fastapi-library-template)**

Made with ❤️ using FastAPI and OpenTelemetry

</div>
