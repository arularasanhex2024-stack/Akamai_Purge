# Akamai Purge-as-Code

Automate content purging on Akamai via GitHub commits or a REST API trigger. Supports URL, tag, and CPCode-based purging.

## Features

- Purge URLs, tags, or CPCodes from Akamai Edge
- GitHub-based trigger using a YAML config (`purge.yaml`)
- REST API support to trigger purges from external systems
- Audit logging for all purge requests
- Supports both staging and production environments

## Tech Stack

- Python
- FastAPI
- GitHub Actions (optional)
- Akamai OPEN APIs (Fast Purge API)
- dotenv

## Usage

### Run Locally

```bash
cp .env.example .env
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Trigger Purge via API

```bash
curl -X POST http://localhost:8000/purge -H "Content-Type: application/json" \
     -d '{"objects": ["https://example.com/image.jpg"], "type": "url", "env": "production"}'
```
