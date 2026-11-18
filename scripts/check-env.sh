#!/usr/bin/env bash
# Checks which course tools are installed. Safe: read-only.
set -uo pipefail

check() {
  local group="$1"; shift
  printf '\n== %s ==\n' "$group"
  for tool in "$@"; do
    if command -v "$tool" >/dev/null 2>&1; then
      printf '  [ok]      %s\n' "$tool"
    else
      printf '  [missing] %s\n' "$tool"
    fi
  done
}

check "Weeks 1-3: foundations" git curl dig jq python3 shellcheck
check "Weeks 4-6: build & ship" docker terraform aws hadolint trivy
check "Weeks 7-9: run at scale" kubectl kind helm ansible
check "Weeks 10-12: security" gitleaks semgrep syft grype cosign checkov kyverno

printf '\nMissing tools are only a problem once you reach the matching week.\n'
