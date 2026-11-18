# Week 1 (Days 1-7): Linux & Shell

**Phase 1: Foundations** | Time: ~1.5-2 h/day

## Why this week matters
Every container, CI runner, Kubernetes node and cloud VM you will touch is Linux. If the shell feels slow, everything after this feels slow.

## Outcomes (you can do these by Sunday)
- Navigate, search and edit on a Linux box without a GUI
- Explain file permissions, users, groups and `sudo`
- Manage a service with `systemd` and read its logs with `journalctl`
- Write a safe Bash script (`set -euo pipefail`, quoting, `trap`) that passes `shellcheck`

## Resources
- [Linux Journey](https://linuxjourney.com/) (Grasshopper + Novice sections)
- [The Missing Semester of Your CS Education](https://missing.csail.mit.edu/) (Shell Tools, Editors)
- [explainshell](https://explainshell.com/) to decode any command
- [ShellCheck](https://www.shellcheck.net/) and its wiki
- [OverTheWire: Bandit](https://overthewire.org/wargames/bandit/) for practice

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 1 | **Setup** | Get a Linux environment (WSL2, VM, or cloud free tier). Create a Git repo called `devsecops-journey`. Run `scripts/check-env.sh`. | `notes/day-01.md` + output of `uname -a` |
| 2 | **Filesystem & permissions** | Learn the FHS, `ls -l`, `chmod`, `chown`, `umask`. Create two users and a shared directory using the setgid bit. | Command log showing user A can write, user C cannot |
| 3 | **Processes & services** | `ps`, `top`, signals, `systemd`. Write a unit file that runs `python3 -m http.server` and restarts on failure. Kill it and watch it recover. | Unit file + `journalctl -u` excerpt |
| 4 | **Text processing** | `grep`, `sed`, `awk`, `cut`, `sort`, `uniq`, `find`, `xargs`. Using a sample `auth.log`, print the top 10 IPs with failed SSH logins. | One-liner saved in `notes/day-04.md` |
| 5 | **Bash scripting** | Variables, conditionals, loops, functions, exit codes, `trap`. Write `backup.sh` that tars a directory and keeps the last 5 backups. | Script that passes `shellcheck` |
| 6 | **Operating a box** | Package manager, `cron` / systemd timers, disk usage (`df`, `du`), logs. **Security:** configure SSH key-only login and disable root login. | `sshd_config` diff + proof password login fails |
| 7 | **Checkpoint** | Finish Bandit levels 0-10. Fill in the weekly retro. | `retros/week-01.md` |

## Weekly checkpoint (answer without looking)
1. What is the difference between `>` , `>>` and `2>&1`?
2. What does mode `750` mean, and who can do what?
3. A service is "failed". Which three commands do you run first?
4. Why quote `"$var"` in Bash?
5. What does `set -euo pipefail` change?

## Security thread
Principle of least privilege starts here: no root logins, key-only SSH, services that run as non-root users.

## Stretch goals
- Write a systemd unit with `NoNewPrivileges=true`, `ProtectSystem=strict` and `PrivateTmp=true`, then check it with `systemd-analyze security`.
- Finish Bandit up to level 20.

## Common pitfalls
- Copy-pasting `sudo` commands you do not understand. Use explainshell first.
- Editing files as root "to make it work". Fix the permissions instead.
