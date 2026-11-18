# Week 12 (Days 78-84): Kubernetes, Runtime & Cloud Security

**Phase 4: Shift Left** | Time: ~1.5-2 h/day

> **Note:** the default `kind` CNI does **not** enforce NetworkPolicy. Create the cluster with Calico or Cilium for Day 80 ([kind docs](https://kind.sigs.k8s.io/docs/user/configuration/#disable-default-cni)).

## Outcomes
- Apply RBAC, Pod Security Standards and NetworkPolicy
- Enforce policy at admission time (including signed-image verification)
- Manage secrets properly
- Detect suspicious runtime behavior
- Assess a cloud account and cluster against benchmarks

## Resources
- [Kubernetes security concepts](https://kubernetes.io/docs/concepts/security/)
- [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/)
- [Kyverno docs](https://kyverno.io/docs/) or [OPA Gatekeeper](https://open-policy-agent.github.io/gatekeeper/)
- [External Secrets Operator](https://external-secrets.io/) and [Vault tutorials](https://developer.hashicorp.com/vault/tutorials)
- [Falco docs](https://falco.org/docs/)
- [kube-bench](https://github.com/aquasecurity/kube-bench) and [CIS Benchmarks](https://www.cisecurity.org/cis-benchmarks)
- [Prowler](https://github.com/prowler-cloud/prowler)
- [Kubernetes Goat](https://github.com/madhuakula/kubernetes-goat)
- [MITRE ATT&CK for Containers](https://attack.mitre.org/matrices/enterprise/containers/)

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 78 | **RBAC & ServiceAccounts** | Create a least-privilege Role for a ServiceAccount. Prove it with `kubectl auth can-i`. Disable token auto-mount where not needed. | RBAC manifests + test output |
| 79 | **Pod hardening** | Enforce the `restricted` Pod Security Standard on a namespace. Make sample-app comply (non-root, no privilege escalation, seccomp, dropped caps). | Namespace labels + passing Pod |
| 80 | **NetworkPolicy** | Apply default-deny ingress and egress, then allow only app -> DB and DNS. Prove blocked traffic with a test Pod. | Policies + curl failures/successes |
| 81 | **Admission control** | Install Kyverno (or Gatekeeper). Write policies: block `latest`, require resource limits, and **verify Cosign signatures** from Week 11. | Policy YAML + rejected deployment |
| 82 | **Secrets** | Move secrets out of plain manifests with External Secrets, Sealed Secrets or Vault. Enable or read about etcd encryption at rest. | Manifests with no secret values |
| 83 | **Runtime detection & benchmarks** | Install Falco, open a shell in a container and capture the alert. Run kube-bench and fix 3 findings. | Falco alert + kube-bench diff |
| 84 | **Checkpoint: attack and defend** | Complete 3 Kubernetes Goat scenarios, mapping each to the control that would stop it. If using a cloud account, run Prowler and fix 3 findings. | `docs/attack-defend.md` |

## Weekly checkpoint
1. What does `restricted` PSS block that `baseline` allows?
2. Why does a default-deny NetworkPolicy need an explicit DNS allow rule?
3. Admission controller vs runtime detection: what does each stop?
4. How can a compromised Pod reach the cloud metadata service, and how do you prevent it?

## Security thread
Defense in depth: build-time scanning (Week 10-11) + admission (Day 81) + runtime detection (Day 83). No single layer is enough.

## Stretch goals
- Work through [CKS](https://training.linuxfoundation.org/certification/certified-kubernetes-security-specialist-cks/) practice scenarios.
- Add Tetragon or Tracee for eBPF-based runtime visibility.
