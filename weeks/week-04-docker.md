# Week 4 (Days 22-28): Containers & Docker

**Phase 2: Build & Ship** | Time: ~1.5-2 h/day

## Why this week matters
Containers are the unit of delivery. Insecure, bloated images are also the easiest thing to attack, so you will build **and** harden here. This week you start using the [`sample-app/`](../sample-app/) that evolves through the whole course.

## Outcomes
- Explain namespaces, cgroups, layers and the image/container difference
- Write a multi-stage Dockerfile and a Compose file
- Push images to a registry with meaningful tags
- Apply container hardening and measure the result

## Resources
- [Docker Get Started](https://docs.docker.com/get-started/)
- [Dockerfile best practices](https://docs.docker.com/build/building/best-practices/)
- [Play with Docker labs](https://training.play-with-docker.com/)
- [iximiuz Labs](https://labs.iximiuz.com/) (container internals)
- [OWASP Docker Security Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Docker_Security_Cheat_Sheet.html)
- [Hadolint](https://github.com/hadolint/hadolint) and [Trivy](https://trivy.dev/)

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 22 | **How containers work** | Run, exec, inspect, remove. Use `unshare` to create a PID namespace by hand and see what Docker automates. | Notes: container vs VM in your words |
| 23 | **Dockerfile** | Copy `sample-app/` out and containerize it. Then convert to a multi-stage build. | Working `Dockerfile` |
| 24 | **Compose & networking** | Add Postgres or Redis with Docker Compose, a named volume and a custom network. | `compose.yaml` |
| 25 | **Registries & tags** | Push to GHCR. Tag by commit SHA. Explain why `latest` is a trap and why digests are safer. | Image URL on GHCR |
| 26 | **Container hardening** | Non-root user, read-only root FS, drop capabilities, slim or distroless base, `.dockerignore`. Lint with Hadolint, scan with Trivy before and after. | Before/after scan table |
| 27 | **Debug & optimize** | Fix a broken image (wrong CMD, missing file). Use layer caching and `dive` to cut image size by at least 50%. | Size comparison |
| 28 | **Checkpoint** | Finalize the hardened image and Compose stack. Retro. | `retros/week-04.md` |

## Weekly checkpoint
1. What is the difference between `CMD` and `ENTRYPOINT`?
2. Why is running as root in a container risky even though it is "isolated"?
3. What goes wrong with `COPY . .` before `RUN pip install`?
4. Tag vs digest: which is immutable?

## Security thread
Run `docker run --rm -it --cap-drop ALL --read-only --user 10001 ...` and see what breaks. Fix it deliberately.

## Stretch goals
- Build a distroless or Chainguard-style minimal image and compare CVE counts.
- Run rootless Docker or Podman.
