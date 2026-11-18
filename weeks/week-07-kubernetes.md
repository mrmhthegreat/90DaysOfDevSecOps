# Week 7 (Days 43-49): Kubernetes Fundamentals

**Phase 3: Run at Scale** | Time: ~1.5-2 h/day

> Use a local cluster: [kind](https://kind.sigs.k8s.io/) or minikube. Cloud-managed clusters cost money; avoid them until the capstone.

## Outcomes
- Explain the control plane, nodes, pods, Deployments and Services
- Configure apps with ConfigMaps, Secrets and volumes
- Expose apps via Ingress or Gateway API
- Set resource requests/limits, probes and autoscaling
- Debug the 5 most common failure states

## Resources
- [Kubernetes Basics tutorial](https://kubernetes.io/docs/tutorials/kubernetes-basics/)
- [Kubernetes docs: Concepts](https://kubernetes.io/docs/concepts/)
- [Killercoda](https://killercoda.com/) (free browser labs)
- [kubectl cheat sheet](https://kubernetes.io/docs/reference/kubectl/quick-reference/)
- [Kubernetes the Hard Way](https://github.com/kelseyhightower/kubernetes-the-hard-way) (stretch)

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 43 | **Architecture & kubectl** | Create a `kind` cluster. Draw the control plane components from memory. Run your first Pod; `describe`, `logs`, `exec`. | Diagram + `kubectl get nodes` |
| 44 | **Workloads & Services** | Deployment with 3 replicas, rolling update, rollback, ClusterIP and NodePort Services. | `deployment.yaml`, `service.yaml` |
| 45 | **Config & storage** | ConfigMap, Secret (and why base64 is not encryption), PV/PVC. Mount config as env and as file. | Manifests |
| 46 | **Networking & Ingress** | Install an ingress controller on kind. Route two paths to two Services. Explain how Service DNS works. | Ingress manifest + curl output |
| 47 | **Scheduling & reliability** | Requests/limits, liveness/readiness/startup probes, HPA, PodDisruptionBudget. Trigger an OOMKill on purpose. | Manifests + HPA scaling screenshot |
| 48 | **Troubleshooting** | Fix `CrashLoopBackOff`, `ImagePullBackOff`, `Pending` and a bad Service selector. Write a decision tree. | `docs/k8s-debug-tree.md` |
| 49 | **Checkpoint** | Deploy the hardened sample-app with probes, limits and HPA. Complete 3 Killercoda troubleshooting scenarios. | `retros/week-07.md` |

## Weekly checkpoint
1. What happens, step by step, after `kubectl apply -f deployment.yaml`?
2. Readiness vs liveness probe: what does each one do on failure?
3. Why is a Kubernetes `Secret` not secure by default?
4. A Pod is `Pending`. List three possible causes.

## Security thread
Run the app as non-root with `securityContext` right now. Week 12 will enforce it automatically.

## Stretch goals
- Work toward [CKAD](https://training.linuxfoundation.org/certification/certified-kubernetes-application-developer-ckad/) exercises.
- Bootstrap a cluster by hand with `kubeadm`.
