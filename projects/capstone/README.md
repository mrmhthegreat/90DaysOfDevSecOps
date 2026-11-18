# Capstone: Secure Delivery Platform

Take the intentionally insecure [`sample-app/`](../../sample-app/) (or your own small web app) and build the **complete, secure path from commit to running in production**, then prove it works.

## Requirements

### Must have (70 points)
| # | Requirement | Points |
|--:|-------------|-------:|
| 1 | App is containerized with a hardened multi-stage image (non-root, minimal base, health check) | 8 |
| 2 | CI pipeline: lint, unit tests, build, push to registry with SHA tag | 8 |
| 3 | Infrastructure defined as code (Terraform/OpenTofu or kind bootstrap scripts), with remote or documented state | 8 |
| 4 | Kubernetes deployment via Helm or Kustomize with probes, requests/limits, HPA | 8 |
| 5 | GitOps deployment (Argo CD or Flux) with at least `dev` and `prod` environments and PR-based promotion | 8 |
| 6 | Security gates in CI: SAST, SCA, secret scanning, IaC scan, container scan. Gate thresholds documented | 10 |
| 7 | Metrics, dashboard and at least 2 alerts tied to an SLO | 10 |
| 8 | README with architecture diagram and a "run it yourself in 15 minutes" guide | 10 |

### Should have (20 points)
| # | Requirement | Points |
|--:|-------------|-------:|
| 9 | Image signing (Cosign keyless), SBOM and provenance attestation | 6 |
| 10 | Admission policy blocking unsigned or privileged workloads | 6 |
| 11 | Default-deny NetworkPolicy + RBAC least privilege + secrets via a secret manager | 4 |
| 12 | Written threat model (STRIDE) + 3 ADRs | 4 |

### Polish (10 points)
| # | Requirement | Points |
|--:|-------------|-------:|
| 13 | Game-day postmortem with timeline and follow-up actions | 4 |
| 14 | Demo video/GIF | 3 |
| 15 | OpenSSF Scorecard run on your repo with improvements documented | 3 |

**Scoring:** 90+ = portfolio-ready, 70-89 = solid, below 70 = keep iterating.

## Suggested architecture

```mermaid
flowchart LR
  Dev[Developer] -->|PR| GH[GitHub]
  GH --> CI[CI: lint, test, SAST, SCA, secrets]
  CI --> Build[Build image + SBOM]
  Build --> Scan[Trivy scan]
  Scan --> Sign[Cosign sign + attest]
  Sign --> Reg[(Registry)]
  CI -->|PR with new tag| Cfg[Config repo]
  Cfg --> Argo[Argo CD]
  Argo --> K8s[Kubernetes cluster]
  Reg --> Adm{Admission policy: verify signature}
  Adm --> K8s
  K8s --> Obs[Prometheus / Grafana / Loki]
  K8s --> Falco[Falco runtime alerts]
```

## Definition of done
- [ ] A stranger can clone, follow the README and get it running
- [ ] A merged PR automatically reaches `dev`; `prod` requires approval
- [ ] A vulnerable dependency or hardcoded secret **blocks** the pipeline (show a failing run)
- [ ] An unsigned image is **rejected** by the cluster (show the error)
- [ ] You can explain every design choice in an interview

## Stretch ideas
- Multi-cluster or multi-region
- Canary releases with Argo Rollouts and automated analysis
- Cost dashboards, Infracost in PRs
- Chaos experiments with Litmus or Chaos Mesh
- Compliance mapping (which controls satisfy which CIS or NIST items)
