#!/usr/bin/env python3
"""Python runner and input validator for doc-faq-troubleshooting-trees."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "422",
  "slug": "doc-faq-troubleshooting-trees",
  "title": "Building Symptom-to-Fix Troubleshooting Decision Trees and FAQs",
  "description": "Builds structured symptom-to-fix troubleshooting guides, decision trees, and high-signal FAQs that let users and support engineers diagnose and resolve issues without escalating.",
  "category": "Technical & Business Writing",
  "language": "en",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Top Symptoms / Tickets",
      "detail": "Exact error messages, HTTP codes, or user-visible failure symptoms."
    },
    {
      "field": "Diagnostic Checks",
      "detail": "Logs, CLI commands, UI indicators, or settings to inspect to narrow down causes."
    },
    {
      "field": "Verified Fixes & Workarounds",
      "detail": "Concrete steps to resolve each root cause and when to escalate."
    },
    {
      "field": "Escalation Path",
      "detail": "What diagnostic bundle/info the user should attach if they still need support."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Group Issues by Exact Error or Symptom",
      "actions": [
        "Use verbatim error strings or observable symptoms as headings so search engines and Ctrl+F find them instantly.",
        "Add a quick 'Quick Triage Table' at the top mapping Symptom -> Likely Cause -> Jump Link."
      ]
    },
    {
      "stepTitle": "Build Binary Diagnostic Decision Trees",
      "actions": [
        "Order checks from fastest/most common to rarest (e.g., Check 1: Network/Auth -> Check 2: Permissions -> Check 3: Payload).",
        "Format each branch clearly ('If command returns X -> go to Fix A; if Y -> go to Fix B') or include a clean Mermaid decision flowchart."
      ]
    },
    {
      "stepTitle": "Write Concrete, Safe Remediation Steps",
      "actions": [
        "Provide exact commands, config snippets, or UI clicks for each fix.",
        "Include a 'Verify Resolution' step and warn before any destructive reset or cache clear."
      ]
    },
    {
      "stepTitle": "Structure High-Signal FAQs",
      "actions": [
        "Write questions in the user's natural voice ('Why does my webhook time out after 5s?') and answer directly in Sentence 1.",
        "Link related troubleshooting sections rather than duplicating steps."
      ]
    },
    {
      "stepTitle": "Define the Escalation Payload",
      "actions": [
        "End with a 'Still Stuck? Contact Support With:' checklist (timestamp UTC, request ID, OS/SDK version, sanitized logs) to eliminate back-and-forth.",
        "Specify expected support channels and response SLAs by severity or plan tier."
      ]
    }
  ],
  "rules": [
    "Symptom-Cause-Fix-Verify Pattern: Every troubleshooting entry must contain all 4 blocks.",
    "Fastest-Check-First Rule: Always place 10-second checks (env vars, token expiry) before 10-minute checks (reinstalling).",
    "Zero Dead-End FAQs: Every FAQ answer must either solve the question directly or link to the exact next action."
  ],
  "pitfalls": [
    "Writing 'Check your configuration' without specifying which file, key, or expected value.",
    "Hiding error codes in prose instead of placing them in headings for searchability.",
    "Telling users to 'contact support' without specifying what logs or IDs support needs."
  ],
  "checklist": [
    "Symptom-indexed Troubleshooting Guide with Quick Triage Table and binary diagnostic steps.",
    "Mermaid decision tree (optional/helpful for multi-branch flows).",
    "Verified Fix + Confirmation step for every root cause.",
    "Escalation checklist specifying exact diagnostic info to gather."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
