# Start Here

## 1. Pick your track
| Track | Do this | Time |
|-------|---------|------|
| **DevOps** | Weeks 1-9, then the "security-lite" days (66, 68, 73, 79), then the capstone (must-have rows only) | ~90 days |
| **DevSecOps** (default) | Everything, Weeks 1-13 | ~90 days |
| **Already know Linux/Git** | Take the Week 1-3 checkpoint questions cold. Skip any week you pass. Spend the saved time on the capstone | ~60-75 days |

## 2. Set your pace
- **Standard:** 1.5-2 h on weekdays, 3 h on one weekend day, 1 rest day. The day numbers are a guide, not a deadline.
- **Full-time sprint:** 2 course days per calendar day is realistic only if you already have a technical background.
- **If you fall behind:** never "catch up" by skipping Day 7 checkpoints or the security days. Cut stretch goals instead.

## 3. Lab environment
| Need | Cheapest option |
|------|-----------------|
| Linux | WSL2, a local VM (VirtualBox/UTM) or an always-free cloud VM |
| Containers & K8s | Docker or Podman + `kind` (needs ~8 GB RAM; 16 GB is comfortable) |
| Cloud | One free-tier account **with a budget alarm set on Day 36** |
| Registry & CI | GitHub (GHCR + Actions free tier) |

Run `scripts/check-env.sh` to see which tools you still need.

## 4. Cost and safety rules
1. Set a billing alarm **before** creating cloud resources.
2. `terraform destroy` at the end of every cloud session.
3. Never commit credentials; Gitleaks hook from Day 19 is mandatory.
4. Only attack systems you own or that are explicitly built for practice (Juice Shop, Kubernetes Goat, your own cluster).
5. Use a fresh, non-production cloud account.

## 5. How each day works
Each week file gives you **Focus -> Hands-on task -> Proof of work**.
1. Spend ~25% reading or watching.
2. Spend ~75% **doing**; if you only read, you did not do the day.
3. Commit your proof of work to your own repo (`notes/day-XX.md`).
4. Day 7 of every week is a checkpoint: answer the questions without looking, then fill in a retro.

## 6. Track your progress
1. Fork or use this repo as a template.
2. Copy `templates/progress-tracker.md` to your repo and tick days off.
3. Use `templates/daily-log.md` and `templates/weekly-retro.md`.
4. Post a weekly update in Discussions or on social media with `#90DaysDevSecOps`.

## 7. How to learn effectively
- **Break things on purpose**, then fix them. That is where debugging skill comes from.
- **Explain it out loud** or write it down; if you cannot, you do not know it yet.
- **Automate what you did twice.**
- **Use AI assistants as tutors, not as autopilot**: ask them to explain errors and review your work, but type the commands yourself.
