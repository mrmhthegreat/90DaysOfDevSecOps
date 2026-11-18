# Week 9 (Days 57-63): Observability & SRE Basics

**Phase 3: Run at Scale** | Time: ~1.5-2 h/day

## Outcomes
- Collect metrics, logs and traces from an app
- Build dashboards and alerts as code
- Define SLIs/SLOs and error budgets
- Run an incident drill and write a blameless postmortem

## Resources
- [Prometheus docs](https://prometheus.io/docs/)
- [Grafana docs](https://grafana.com/docs/) (including Loki)
- [OpenTelemetry docs](https://opentelemetry.io/docs/)
- [Google SRE books](https://sre.google/books/) (free online)
- [Awesome Prometheus alerts](https://samber.github.io/awesome-prometheus-alerts/)

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 57 | **Metrics with Prometheus** | Install the kube-prometheus-stack Helm chart. Learn PromQL basics (`rate`, `sum by`, `histogram_quantile`). | 5 PromQL queries in notes |
| 58 | **Instrument your app** | Add a `/metrics` endpoint using `prometheus_client`. Track request count, latency and errors (RED method). | PR with instrumentation |
| 59 | **Dashboards** | Build a Grafana dashboard for the app and provision it from a JSON file in Git. | Dashboard JSON |
| 60 | **Logs** | Structured JSON logging. Deploy Loki (or ELK) and query logs by label. | LogQL query screenshot |
| 61 | **Tracing** | Add OpenTelemetry auto-instrumentation and view a trace. | Trace screenshot |
| 62 | **Alerts & SLOs** | Define an availability SLO (e.g. 99.5%). Write a burn-rate alert. Add a runbook link in the alert. **Security:** alert on repeated failed logins from your logs. | Alert rules YAML |
| 63 | **Checkpoint: game day** | Inject a failure (kill pods, add latency). Detect via alert, fix it, and write a short blameless postmortem. | `docs/postmortem-001.md` |

## Weekly checkpoint
1. Metrics vs logs vs traces: when do you reach for each?
2. What is an error budget and what do you do when it is exhausted?
3. Why alert on symptoms (user pain) rather than causes (CPU)?
4. What is cardinality and why can it kill Prometheus?

## Security thread
Observability is also detection. If you cannot see failed logins, privilege changes or unusual egress, you cannot respond to them.

## Stretch goals
- Add synthetic probes with the Blackbox exporter.
- Forward Kubernetes audit logs to Loki.
