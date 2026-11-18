# Week 5 (Days 29-35): CI/CD with GitHub Actions

**Phase 2: Build & Ship** | Time: ~1.5-2 h/day

## Why this week matters
CI/CD is the heart of DevOps and the place security gates will live later. You will also learn that the pipeline itself is an attack target.

## Outcomes
- Build a pipeline: lint -> test -> build -> push -> deploy
- Use environments, approvals, reusable workflows and caching
- Authenticate to the cloud with OIDC instead of long-lived keys
- Harden workflows (least privilege, pinned actions)

## Resources
- [GitHub Actions docs](https://docs.github.com/en/actions)
- [Security hardening for GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-guides/security-hardening-for-github-actions)
- [DORA research](https://dora.dev/) (the four key metrics)
- [Trunk-based development](https://trunkbaseddevelopment.com/)
- [OpenID Connect in GitHub Actions](https://docs.github.com/en/actions/security-for-github-actions/security-hardening-your-deployments/about-security-hardening-with-openid-connect)

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 29 | **CI/CD concepts** | CI vs CD vs continuous deployment. Learn workflow syntax (events, jobs, steps, runners). Create a "hello" workflow triggered by push and PR. | Green run link |
| 30 | **Build & test** | Run lint and tests on a matrix of Python versions. Add dependency caching and upload test results as an artifact. | `ci.yml` |
| 31 | **Build & publish image** | Build the Docker image in CI and push to GHCR tagged with the commit SHA. | Published image |
| 32 | **Secrets, environments, OIDC** | Create `staging` and `production` environments with required reviewers. Configure OIDC trust to a cloud account (or a local equivalent) with no stored access keys. | Workflow + trust policy |
| 33 | **Deploy strategies** | Compare rolling, blue/green and canary. Implement a deploy job with a health check and an automatic rollback step. | Run showing a rollback |
| 34 | **Secure the pipeline** | Set `permissions:` to read-only by default, pin third-party actions to full commit SHAs, enable Dependabot for Actions, and review the risks of `pull_request_target`. | Audit checklist in `docs/pipeline-audit.md` |
| 35 | **Checkpoint** | One workflow chain: PR checks -> merge -> build -> push -> deploy to staging -> manual approval -> production. | `retros/week-05.md` |

## Weekly checkpoint
1. What is a runner and where does it execute untrusted code?
2. Why is OIDC better than storing `AWS_SECRET_ACCESS_KEY` in secrets?
3. What can go wrong when a workflow checks out and runs code from a fork's PR with secrets?
4. Name the four DORA metrics.

## Security thread
Pipelines hold your most powerful credentials. Use least-privilege tokens, short-lived credentials and pinned dependencies.

## Stretch goals
- Create a reusable workflow and call it from two repos.
- Self-host a runner on a VM and compare the risk model.
