# Week 8 (Days 50-56): Helm, GitOps & Configuration Management

**Phase 3: Run at Scale** | Time: ~1.5-2 h/day

## Outcomes
- Package and parameterize apps with Helm and Kustomize
- Deploy declaratively with a GitOps controller (Argo CD or Flux)
- Promote changes between environments via pull requests
- Configure and harden servers with idempotent Ansible roles

## Resources
- [Helm docs](https://helm.sh/docs/)
- [Kustomize](https://kubectl.docs.kubernetes.io/guides/introduction/kustomize/)
- [Argo CD docs](https://argo-cd.readthedocs.io/) or [Flux docs](https://fluxcd.io/flux/)
- [OpenGitOps principles](https://opengitops.dev/)
- [Ansible docs](https://docs.ansible.com/)
- [DevSec Hardening Framework](https://github.com/dev-sec/ansible-collection-hardening)

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 50 | **Helm** | Create a chart for sample-app. Parameterize image, replicas, resources. `helm lint`, `helm template`, install, upgrade, rollback. | `charts/sample-app/` |
| 51 | **Kustomize** | Base + `dev`/`prod` overlays. Compare when to use Helm vs Kustomize. | `k8s/base`, `k8s/overlays/*` |
| 52 | **GitOps with Argo CD** | Install Argo CD in kind. Create an Application that syncs from a Git repo. Change Git, watch the cluster follow. | Screenshot of synced app |
| 53 | **Promotion workflow** | CI updates the image tag in a config repo through a PR; merge triggers sync to `dev`, then a second PR promotes to `prod`. | PR links |
| 54 | **Ansible basics** | Inventory, ad-hoc commands, playbooks, handlers, idempotency. Install and configure nginx on a VM. Run twice; second run must show `changed=0`. | Playbook + run output |
| 55 | **Roles, Vault & hardening** | Convert to a role. Encrypt a secret with `ansible-vault`. Apply the DevSec hardening collection to a VM. | Role + hardened VM report |
| 56 | **Checkpoint** | Demo **drift**: manually edit a live Deployment, watch Argo CD revert it. Retro. | `retros/week-08.md` |

## Weekly checkpoint
1. What is "drift" and how does GitOps handle it?
2. Pull-based vs push-based deployment: trade-offs?
3. What makes an Ansible task idempotent?
4. Why keep app code and deployment config in separate repos (or paths)?

## Security thread
GitOps gives you an audit trail and removes the need for CI to hold cluster credentials. Think about who can merge to the config repo: that is who can deploy.

## Stretch goals
- Add Argo CD `ApplicationSet` for multiple environments.
- Try Argo Rollouts for canary releases.
