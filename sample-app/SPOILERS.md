# Spoilers: planted issues

Stop here unless you have already scanned the app.

| Area | Issue | Find it with | Week |
|------|-------|--------------|-----:|
| Code | SQL injection in `/search` (string-formatted query) | Semgrep, manual testing | 10 |
| Code | `debug=True` and binding to `0.0.0.0` | Semgrep / Bandit | 10 |
| Secrets | Hardcoded `SECRET_KEY` | Gitleaks, Semgrep | 10 |
| Dependencies | Old Flask/Werkzeug/requests/PyYAML with known CVEs | pip-audit, OSV-Scanner, Trivy | 10 |
| Container | Runs as root, unpinned heavy base image, `COPY . .`, no `.dockerignore`, no HEALTHCHECK | Hadolint, Trivy | 4 |
| Observability | No metrics, unstructured logs | You | 9 |
