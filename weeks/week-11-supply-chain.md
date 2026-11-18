# Week 11 (Days 71-77): Software Supply Chain & Artifact Security

**Phase 4: Shift Left** | Time: ~1.5-2 h/day

## Why this week matters
Modern attacks target what you depend on and how you build, not only your code. You will produce artifacts you can **prove** came from your pipeline.

## Outcomes
- Explain common supply-chain attacks and the SLSA framework
- Generate and scan SBOMs
- Sign container images and verify signatures
- Create build provenance attestations
- Enforce policy as code in CI

## Resources
- [SLSA](https://slsa.dev/)
- [OpenSSF Scorecard](https://scorecard.dev/)
- [Syft](https://github.com/anchore/syft) and [Grype](https://github.com/anchore/grype)
- [Trivy docs](https://trivy.dev/docs/)
- [Sigstore / Cosign](https://docs.sigstore.dev/)
- [GitHub artifact attestations](https://docs.github.com/en/actions/security-for-github-actions/using-artifact-attestations)
- [Open Policy Agent](https://www.openpolicyagent.org/docs/) / [Conftest](https://www.conftest.dev/)
- [Checkov custom policies](https://www.checkov.io/3.Custom%20Policies/Custom%20Policies%20Overview.html)

## Daily plan

| Day | Focus | Hands-on task | Proof of work |
|----:|-------|---------------|---------------|
| 71 | **Threat landscape** | Study typosquatting, dependency confusion, compromised maintainers and malicious build steps. Run OpenSSF Scorecard on 3 popular repos and on your own. | Scorecard comparison table |
| 72 | **SBOMs** | Generate an SBOM for your image with Syft (CycloneDX or SPDX). Scan it with Grype. Store it as a CI artifact. | `sbom.json` + scan output |
| 73 | **Image scanning policy** | Add Trivy to CI. Fail on fixable HIGH/CRITICAL. Pick a base-image update policy. Learn what VEX is and when a vulnerability is "not affected". | CI gate + `docs/image-policy.md` |
| 74 | **Signing** | Sign your image with Cosign using keyless signing (GitHub OIDC). Verify the signature locally, including the expected identity. | Verify command + output |
| 75 | **Provenance** | Generate build provenance with GitHub artifact attestations or the SLSA generator. Verify the attestation. | Attestation verification output |
| 76 | **Policy as code** | Write 3 Rego/Conftest or Checkov rules (e.g. no `latest` tag, no privileged pods, required labels). Run them in CI against your manifests and Terraform. | `policy/` folder |
| 77 | **Checkpoint: Secure Pipeline v1** | One pipeline that outputs a signed image, an SBOM and provenance, and only deploys if verification passes. Retro. | `retros/week-11.md` |

## Weekly checkpoint
1. What does an SBOM tell you, and what does it not?
2. Signature vs attestation: what does each prove?
3. How would you detect a dependency-confusion attempt?
4. Why pin by digest and by commit SHA?

## Security thread
Verify at the **consumption** point. Signing in CI means nothing if the cluster deploys unsigned images. You will enforce this in Week 12.

## Stretch goals
- Reach SLSA Build L2 or higher for your repo and document it.
- Use a private registry mirror and restrict where builds can pull from.
