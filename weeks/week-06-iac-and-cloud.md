# Week 6 (Days 36-42): Cloud Basics & Infrastructure as Code

**Phase 2: Build & Ship** | Time: ~1.5-2 h/day

> Pick **one** cloud (AWS, Azure or GCP). Examples use AWS; concepts transfer. **Set a billing alarm before creating anything.** Run `terraform destroy` at the end of every session.

## Outcomes
- Explain IAM, VPCs, compute, storage and regions
- Write Terraform with variables, outputs and modules
- Use remote state with locking
- Scan IaC for misconfigurations and fix them

## Resources
- AWS: [Free Tier](https://aws.amazon.com/free/), [Skill Builder](https://explore.skillbuilder.aws/)
- Azure: [Microsoft Learn](https://learn.microsoft.com/en-us/training/azure/)
- GCP: [Cloud Skills Boost](https://www.cloudskillsboost.google/)
- [Terraform tutorials](https://developer.hashicorp.com/terraform/tutorials) (or [OpenTofu docs](https://opentofu.org/docs/))
- [Checkov](https://www.checkov.io/) and [Trivy config scanning](https://trivy.dev/)
- [TerraGoat](https://github.com/bridgecrewio/terragoat) (intentionally vulnerable Terraform)

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 36 | **Cloud fundamentals** | Create an account, enable MFA, **create a budget alarm**, create a non-root admin user. Tour IAM, VPC, compute and object storage. | Screenshot of budget + MFA |
| 37 | **Terraform basics** | Providers, resources, state, `init/plan/apply/destroy`. Create a storage bucket. | `main.tf` |
| 38 | **Variables & modules** | Variables, outputs, `locals`, data sources. Build a reusable VPC module. | `modules/vpc/` |
| 39 | **State & environments** | Configure a remote backend with locking. Structure `dev` and `prod` configurations. Explain why state files are sensitive. | Backend config |
| 40 | **Deploy the app** | Terraform a VM + security group that runs the sample-app container. Output the public URL. | Working URL + `terraform output` |
| 41 | **IaC security** | Scan with Checkov or Trivy. Fix at least 5 findings (public access, missing encryption, wide security group, over-broad IAM). Scan TerraGoat and explain 3 findings. | Before/after scan |
| 42 | **Checkpoint** | CI runs `fmt`, `validate`, scan and `plan` on every PR. Destroy everything. Retro. | `retros/week-06.md` |

## Weekly checkpoint
1. What happens if two people run `apply` at the same time without locking?
2. Why should you never commit `terraform.tfstate`?
3. What does "least privilege" mean for an IAM policy? Write one.
4. `plan` shows a resource will be destroyed and recreated. What do you check first?

## Security thread
No public buckets, no `0.0.0.0/0` on SSH, encryption on by default, no long-lived admin keys.

## Stretch goals
- Add cost estimation with Infracost to PRs.
- Write a Terraform test (`terraform test`) for your module.
