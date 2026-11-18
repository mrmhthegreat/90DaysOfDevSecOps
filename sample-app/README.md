# sample-app

A tiny Flask + SQLite API that you will containerize, deploy, observe, attack and secure over 90 days.

> **Intentionally insecure.** Never expose it to the internet. Do not read [`SPOILERS.md`](./SPOILERS.md) until you have tried finding issues with tools.

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt pytest
pytest
python app.py          # http://localhost:8080/health
```

| Endpoint | Purpose |
|----------|---------|
| `GET /health` | Liveness check |
| `GET /items` | List items |
| `POST /items` | Add item `{"name": "..."}` |
| `GET /search?q=` | Search items |

You will use it in: Week 4 (Docker), 5 (CI/CD), 6 (Terraform), 7-8 (Kubernetes, GitOps), 9 (metrics), 10-12 (security), and the capstone.
