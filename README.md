# Invoice API - Technical Test

Solución desarrollada en Python para una prueba técnica de inteligencia artificial e ingeniería backend. Incluye:

1. API REST para registrar y consultar facturas.
2. Optimización de prompt en `docs/PROMPTS.md`.
3. Estrategia de pruebas volumétricas en `docs/VOLUMETRIC_TEST_STRATEGY.md`.

## Stack técnico

- Python 3.11+
- FastAPI
- SQLAlchemy
- SQLite para ejecución local rápida
- Pydantic para validación
- API Key para protección básica de endpoints
- Swagger automático en `/docs`

## Estructura

```text
invoice_ai_technical_test/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   ├── services.py
│   ├── auth.py
│   └── routers/
│       └── invoices.py
├── database/
│   └── seed_sample.sql
├── docs/
│   ├── PROMPTS.md
│   └── VOLUMETRIC_TEST_STRATEGY.md
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Instalación local en VS Code

### 1. Crear entorno virtual

```bash
python -m venv .venv
```

### 2. Activar entorno virtual

En Windows PowerShell:

```bash
.venv\Scripts\Activate.ps1
```

En Windows CMD:

```bash
.venv\Scripts\activate.bat
```

En macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Instalar dependencias

```bash
pip install -r requirements.txt
```

### 4. Crear archivo `.env`

Copiar `.env.example` como `.env`:

```bash
cp .env.example .env
```

En Windows, si `cp` no funciona:

```bash
copy .env.example .env
```

Contenido sugerido:

```text
API_KEY=technical-test-key-2026
DATABASE_URL=sqlite:///./invoices.db
```

### 5. Ejecutar API

```bash
uvicorn app.main:app --reload
```

La API quedará disponible en:

```text
http://127.0.0.1:8000
```

Swagger:

```text
http://127.0.0.1:8000/docs
```

## Seguridad

Todos los endpoints de facturas requieren el header:

```text
x-api-key: technical-test-key-2026
```

El endpoint `/health` no requiere autenticación.

## Endpoints

### Health check

```http
GET /health
```

Respuesta:

```json
{
  "status": "ok"
}
```

### Registrar factura

```http
POST /invoice
```

Headers:

```text
x-api-key: technical-test-key-2026
Content-Type: application/json
```

Body:

```json
{
  "invoice_number": "INV-2026-0001",
  "client_name": "Banco Ejemplo S.A.",
  "client_document": "900123456-7",
  "issue_date": "2026-04-23",
  "due_date": "2026-05-23",
  "currency": "COP",
  "subtotal": 1000000,
  "tax": 190000,
  "status": "registered"
}
```

Respuesta esperada `201 Created`:

```json
{
  "id": 1,
  "invoice_number": "INV-2026-0001",
  "client_name": "Banco Ejemplo S.A.",
  "client_document": "900123456-7",
  "issue_date": "2026-04-23",
  "due_date": "2026-05-23",
  "currency": "COP",
  "subtotal": "1000000.00",
  "tax": "190000.00",
  "total": "1190000.00",
  "status": "registered",
  "created_at": "2026-04-23T00:00:00"
}
```

### Consultar factura por ID

```http
GET /invoice/1
```

Headers:

```text
x-api-key: technical-test-key-2026
```

### Buscar facturas por cliente

```http
GET /invoice/search/by-client?client=Banco
```

Headers:

```text
x-api-key: technical-test-key-2026
```

## Pruebas rápidas con cURL

### Crear factura

```bash
curl -X POST "http://127.0.0.1:8000/invoice" ^
  -H "Content-Type: application/json" ^
  -H "x-api-key: technical-test-key-2026" ^
  -d "{\"invoice_number\":\"INV-2026-0001\",\"client_name\":\"Banco Ejemplo S.A.\",\"client_document\":\"900123456-7\",\"issue_date\":\"2026-04-23\",\"due_date\":\"2026-05-23\",\"currency\":\"COP\",\"subtotal\":1000000,\"tax\":190000,\"status\":\"registered\"}"
```

### Consultar por ID

```bash
curl -X GET "http://127.0.0.1:8000/invoice/1" -H "x-api-key: technical-test-key-2026"
```

### Buscar por cliente

```bash
curl -X GET "http://127.0.0.1:8000/invoice/search/by-client?client=Banco" -H "x-api-key: technical-test-key-2026"
```

## Decisiones técnicas

### Por qué FastAPI

FastAPI permite construir APIs REST de forma rápida, robusta y documentada. Genera Swagger automáticamente, integra validaciones con Pydantic y facilita el manejo de errores HTTP.

### Por qué SQLite

SQLite permite una entrega portable y ejecutable en pocos minutos sin instalar servidores externos. Para producción, la misma arquitectura puede migrarse a PostgreSQL o SQL Server modificando `DATABASE_URL` y revisando compatibilidad de tipos.

### Por qué SQLAlchemy

SQLAlchemy separa la lógica de persistencia de la lógica de negocio y facilita migrar entre motores relacionales. Aunque la prueba adaptada se resuelve en Python, se mantiene una capa de acceso a datos limpia y mantenible.

### Cómo se manejan errores

- `401 Unauthorized`: API Key faltante o inválida.
- `404 Not Found`: factura inexistente.
- `409 Conflict`: número de factura duplicado.
- `422 Unprocessable Entity`: datos inválidos enviados al POST.
- `400 Bad Request`: búsqueda por cliente demasiado corta.

## Entrega en Git

```bash
git init
git add .
git commit -m "Technical test solution: invoice API, prompt optimization and volumetric strategy"
git branch -M main
git remote add origin https://github.com/<usuario>/<repositorio>.git
git push -u origin main
```

## Documentos incluidos

- `docs/PROMPTS.md`: optimización del prompt, justificación y comparación.
- `docs/VOLUMETRIC_TEST_STRATEGY.md`: definición, escenario, métricas, ejecución, KPIs y cuellos de botella.
