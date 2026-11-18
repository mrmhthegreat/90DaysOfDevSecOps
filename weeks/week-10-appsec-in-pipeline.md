# Week 10 (Days 64-70): DevSecOps Foundations & Application Security Gates

**Phase 4: Shift Left** | Time: ~1.5-2 h/day

## Why this week matters
You now have a working delivery pipeline. This phase makes it **trustworthy**. You will add automated security checks (SAST, SCA, secrets, DAST) and learn to triage results instead of drowning in them.

## Outcomes
- Threat-model a simple system with STRIDE
- Exploit and fix common OWASP Top 10 issues
- Add SAST, SCA, secret scanning and DAST to CI
- Define severity thresholds that break the build (and a process for exceptions)

## Resources
- [OWASP DevSecOps Guideline](https://owasp.org/www-project-devsecops-guideline/)
- [OWASP Top 10](https://owasp.org/www-project-top-ten/)
- [OWASP Juice Shop](https://owasp.org/www-project-juice-shop/)
- [PortSwigger Web Security Academy](https://portswigger.net/web-security) (free)
- [Semgrep docs](https://semgrep.dev/docs/) and [CodeQL](https://codeql.github.com/docs/)
- [OSV-Scanner](https://google.github.io/osv-scanner/) / `pip-audit`
- [OWASP ZAP](https://www.zaproxy.org/docs/)
- [OWASP WrongSecrets](https://github.com/OWASP/wrongsecrets)

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 64 | **Mindset & threat modeling** | Read what "shift left" really means. Draw a data-flow diagram of sample-app and list threats using STRIDE. | `docs/threat-model.md` |
| 65 | **OWASP Top 10 hands-on** | Run Juice Shop locally. Exploit three issues (e.g. injection, broken access control, XSS) and note the matching fix. | Write-up with 3 findings |
| 66 | **SAST** | Add Semgrep (and optionally CodeQL) to CI. Find the SQL injection in sample-app, fix it, confirm the finding disappears. | PR "fix: SQLi" |
| 67 | **SCA & dependencies** | Scan `requirements.txt` with `pip-audit` / OSV-Scanner. Upgrade vulnerable packages. Enable Dependabot or Renovate. | Before/after report |
| 68 | **Secrets** | Add Gitleaks to CI. Move the hardcoded secret out of sample-app. Run a local Vault dev server or use your cloud secret manager. Solve 3 WrongSecrets challenges. | Secret-free PR |
| 69 | **DAST** | Deploy sample-app to staging and run the ZAP baseline scan from CI. Triage alerts: true positive, false positive, accepted risk. | ZAP report + triage table |
| 70 | **Checkpoint** | Write a security gate policy: which severities fail the build, how exceptions are approved and tracked. Retro. | `docs/security-gates.md` |

## Weekly checkpoint
1. SAST vs DAST vs SCA vs IAST: what does each see and miss?
2. How do you handle a scanner flood of 400 findings on day one?
3. Why can a scanner's "critical" be unimportant in your context?
4. Where in the pipeline should each scan run and why?

## Security thread
Fast feedback wins. Scans that take 30 minutes and are ignored are worse than a 2-minute scan developers trust. Start with **report-only**, tune, then enforce.

## Stretch goals
- Write a custom Semgrep rule for a pattern specific to your code.
- Add Semgrep or CodeQL results to the GitHub Security tab (SARIF upload).
