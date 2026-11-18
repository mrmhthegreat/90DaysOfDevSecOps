# 90 Days of DevOps & DevSecOps

A free, hands-on, **project-driven** 90-day plan that takes you from Linux basics to shipping a secure, observable, GitOps-deployed application on Kubernetes, and gives you a portfolio to prove it.

> Inspired by [90DaysOfCyberSecurity](https://github.com/farhanashrafdev/90DaysOfCyberSecurity) (MIT). This repo keeps the "one plan, 90 days, free resources" idea and adds daily tasks, proof-of-work, weekly checkpoints, a shared sample app and a graded capstone.

## What makes this different
| | Typical link-list roadmap | This repo |
|---|---|---|
| Daily structure | Topic + links | **Focus -> hands-on task -> proof of work** for every day |
| Progress check | Self-assessed | **Weekly checkpoint questions** + retro template |
| Practice target | Different tutorials | One **sample app** that you containerize, deploy, observe, attack and secure |
| Security | Separate, at the end | **Security thread every week**, then 3 dedicated DevSecOps weeks |
| Outcome | "Completed" | A **graded capstone** with rubric and definition of done |
| Cost safety | Rarely mentioned | Budget alarms, destroy rules, local-first labs |
| Maintenance | Manual | Link-check CI + Dependabot + issue templates |

## Roadmap

```mermaid
flowchart LR
  A[Phase 1<br/>Foundations<br/>Days 1-21] --> B[Phase 2<br/>Build & Ship<br/>Days 22-42]
  B --> C[Phase 3<br/>Run at Scale<br/>Days 43-63]
  C --> D[Phase 4<br/>Shift Left<br/>Days 64-84]
  D --> E[Phase 5<br/>Capstone<br/>Days 85-90]
```

| Week | Days | Topic | Phase |
|-----:|------|-------|-------|
| [1](weeks/week-01-linux-shell.md) | 1-7 | Linux & shell | Foundations |
| [2](weeks/week-02-networking.md) | 8-14 | Networking, DNS, HTTP, TLS | Foundations |
| [3](weeks/week-03-git-and-scripting.md) | 15-21 | Git, GitHub, Python/Bash scripting, secure Git | Foundations |
| [4](weeks/week-04-docker.md) | 22-28 | Docker + container hardening | Build & Ship |
| [5](weeks/week-05-cicd.md) | 29-35 | CI/CD with GitHub Actions + pipeline security | Build & Ship |
| [6](weeks/week-06-iac-and-cloud.md) | 36-42 | Cloud basics, Terraform, IaC scanning | Build & Ship |
| [7](weeks/week-07-kubernetes.md) | 43-49 | Kubernetes fundamentals | Run at Scale |
| [8](weeks/week-08-helm-gitops-ansible.md) | 50-56 | Helm, Kustomize, Argo CD (GitOps), Ansible | Run at Scale |
| [9](weeks/week-09-observability-sre.md) | 57-63 | Prometheus, Grafana, Loki, OpenTelemetry, SLOs | Run at Scale |
| [10](weeks/week-10-appsec-in-pipeline.md) | 64-70 | Threat modeling, SAST, SCA, secrets, DAST | Shift Left |
| [11](weeks/week-11-supply-chain.md) | 71-77 | SBOM, signing, provenance, policy as code | Shift Left |
| [12](weeks/week-12-runtime-and-cloud-security.md) | 78-84 | K8s RBAC/PSS/NetworkPolicy, admission, Falco, Prowler | Shift Left |
| [13](weeks/week-13-capstone-and-career.md) | 85-90 | **Capstone**, publish | Prove It |
| [13](weeks/week-13-capstone-and-career.md#bonus-landing-the-job-days-91-95) | 91-95 | Bonus: resume, interviews, applying | Career |

## Who this is for
- Beginners and career changers aiming at Junior DevOps, Platform, SRE, Cloud or DevSecOps roles
- Developers or sysadmins who want to own delivery and security end to end
- Security people who want to move into DevSecOps / AppSec / cloud security

**Prerequisites:** comfort with a computer and basic programming concepts. No prior DevOps experience required.

## Pick your track
- **DevSecOps (default):** do everything.
- **DevOps:** Weeks 1-9, plus Days 66, 68, 73, 79 for security-lite, then the capstone's must-haves.
- **Experienced:** test out of any week by passing its checkpoint cold.

Details: [`docs/00-start-here.md`](docs/00-start-here.md).

## How to use this repo
1. **Fork** it (or use as a template) and enable GitHub Actions.
2. Read [`docs/00-start-here.md`](docs/00-start-here.md): pace, lab setup, cost and safety rules.
3. Run `./scripts/check-env.sh` to see what tools you need.
4. Copy [`templates/progress-tracker.md`](templates/progress-tracker.md) and tick off days.
5. Each day: read the week file, do the task, **commit your proof of work**.
6. Each Day 7: answer the checkpoint questions from memory and write a retro.
7. Build the [capstone](projects/capstone/README.md) and publish it.

## Repository map
```
weeks/         13 week guides with daily plans, checkpoints and stretch goals
sample-app/    intentionally insecure Flask app used throughout the course
projects/      capstone spec, architecture and grading rubric
resources/     curated links by topic + certification paths
templates/     progress tracker, daily log, weekly retro, portfolio README
scripts/       environment checker
docs/          start-here guide
.github/       issue templates, link checker, Dependabot
```

## Ground rules
- **Practice only on systems you own or that are built for practice.**
- **Set a cloud billing alarm first; destroy resources after every session.**
- **Never commit real secrets.** If you do, rotate them.

## Contributing
Fixes, new resources and translations are welcome; see [CONTRIBUTING.md](CONTRIBUTING.md). Use Issues for broken links and content bugs.

## License
MIT; see [LICENSE](LICENSE).
