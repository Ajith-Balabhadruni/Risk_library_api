# Risk Library API

Simple FastAPI + MongoDB project for risk entries.

## Files

- `requirements.txt`
- `app/main.py`
- `app/seed.py`
- `.gitignore`

## Setup

1. Open PowerShell in `project2`.
2. Activate the virtual environment:
   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```
3. Install packages:
   ```powershell
   pip install -r requirements.txt
   ```
4. Make sure MongoDB is running.
5. Seed the database:
   ```powershell
   python -m app.seed
   ```
6. Start the server:
   ```powershell
   uvicorn app.main:app --reload --port 8000
   ```

## Endpoints

- `GET /health`
- `POST /risks`
- `GET /risks`
- `GET /risks/{risk_id}`
- `PUT /risks/{risk_id}`
- `DELETE /risks/{risk_id}`
- `GET /risks/search?archetype=RAG&severity=high`

## Required fields for a risk

- `name`
- `description`
- `category` (business, technical, security, compliance, deployment)
- `severity` (critical, high, medium, low)
- `archetype`
- `trust_attribute`
- `version`

## Example commands

Create a risk:
```bash
curl -X POST http://127.0.0.1:8000/risks \
  -H "Content-Type: application/json" \
  -d '{"name":"New Risk","description":"Risk details are clear.","category":"security","severity":"high","archetype":"RAG","trust_attribute":"integrity","version":"1.0"}'
```

List risks:
```bash
curl http://127.0.0.1:8000/risks
```

Search by archetype and severity:
```bash
curl "http://127.0.0.1:8000/risks/search?archetype=RAG&severity=high"
```
