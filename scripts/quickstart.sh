#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="422"
SKILL_SLUG="doc-faq-troubleshooting-trees"
REPO_URL="https://github.com/vbc-official/doc-faq-troubleshooting-trees.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Top Symptoms / Tickets" "Exact error messages, HTTP codes, or user-visible failure symptoms."
  printf '  - %s: %s\n' "Diagnostic Checks" "Logs, CLI commands, UI indicators, or settings to inspect to narrow down causes."
  printf '  - %s: %s\n' "Verified Fixes & Workarounds" "Concrete steps to resolve each root cause and when to escalate."
  printf '  - %s: %s\n' "Escalation Path" "What diagnostic bundle/info the user should attach if they still need support."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Symptom-indexed Troubleshooting Guide with Quick Triage Table and binary diagnostic steps."
  printf '%s\n' "2. [ ] Mermaid decision tree (optional/helpful for multi-branch flows)."
  printf '%s\n' "3. [ ] Verified Fix + Confirmation step for every root cause."
  printf '%s\n' "4. [ ] Escalation checklist specifying exact diagnostic info to gather."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
