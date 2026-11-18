# Week 3 (Days 15-21): Git, GitHub & Scripting

**Phase 1: Foundations** | Time: ~1.5-2 h/day

## Why this week matters
Git is the source of truth for code, infrastructure and policy. Scripting glues tools together. Secure Git habits prevent the most common leak: secrets in repos.

## Outcomes
- Use branches, rebase, `reflog` and PRs confidently
- Write a small Python CLI that calls an API
- Process JSON/YAML with `jq`, `yq` and Python
- Block secrets before they are committed

## Resources
- [Pro Git book](https://git-scm.com/book/en/v2)
- [Learn Git Branching](https://learngitbranching.js.org/)
- [GitHub Skills](https://skills.github.com/) (free interactive courses)
- [Python docs tutorial](https://docs.python.org/3/tutorial/) and [Real Python](https://realpython.com/)
- [jq manual](https://jqlang.github.io/jq/manual/)
- [pre-commit](https://pre-commit.com/)
- [Gitleaks](https://github.com/gitleaks/gitleaks)

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 15 | **Git internals** | Commit, branch, merge, rebase, `reflog`. Complete the main + remote levels on Learn Git Branching. | Screenshot of completion |
| 16 | **Collaboration** | Protect `main`, require PRs and reviews, add `CODEOWNERS`. Open a PR against your own repo and review it. | Link to PR |
| 17 | **Python for automation** | `venv`, `requests`, `argparse`, `pathlib`, `logging`. Write a script that lists stale PRs for a repo using the GitHub REST API. | `scripts/stale_prs.py` |
| 18 | **Data formats** | JSON, YAML, TOML. Use `jq`/`yq` to extract fields from a large JSON file. Render a config with Jinja2. | 5 `jq` one-liners in notes |
| 19 | **Tests & hooks** | Write a `pytest` test for yesterday's script. Add `pre-commit` with `shellcheck`, `ruff`, and a Gitleaks hook. | `.pre-commit-config.yaml` |
| 20 | **Secure Git hygiene** | Sign commits (SSH or GPG). In a throwaway repo, commit a fake AWS key, detect it with Gitleaks, then remove it and explain why you must also **rotate** it. | Gitleaks report + write-up |
| 21 | **Checkpoint project** | Build `repo-janitor`: a CLI that reports stale branches and PRs. Add tests, a README, and a pre-commit config. | Repo link |

## Weekly checkpoint
1. Merge vs rebase: when would you use each?
2. You pushed a secret to a public repo 5 minutes ago. List your steps in order.
3. What does `git reset --hard` destroy and how could you recover?
4. Why use `argparse` instead of `sys.argv`?

## Security thread
Treat any leaked secret as compromised. Deleting the commit is not enough; **rotate it**.

## Stretch goals
- Enable Dependabot alerts and updates on your repo.
- Use `git bisect` to find a bug you introduced on purpose.
