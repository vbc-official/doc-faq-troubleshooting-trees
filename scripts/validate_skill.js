#!/usr/bin/env node
"use strict";

const fs = require("fs");
const path = require("path");

const SKILL_SPEC = {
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
};

function buildTemplate() {
  const tpl = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    tpl[item.field] = "";
  }
  return tpl;
}

function validateInput(payload) {
  const present = [];
  const missing = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const val = payload[item.field];
    if (val === undefined || val === null || String(val).trim() === "") missing.push(item.field);
    else present.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const score = total > 0 ? Math.round((present.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missing.length === 0, readinessPercent: score, presentFields: present, missingFields: missing };
}

function main() {
  const args = process.argv.slice(2);
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const target = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(target, JSON.stringify(buildTemplate(), null, 2) + "\n", "utf8");
    console.log("Created template:", target);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const result = validateInput(JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")));
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  if (args.includes("--checklist")) {
    SKILL_SPEC.checklist.forEach((item, i) => console.log(`${i + 1}. [ ] ${item}`));
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    requiredFields: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (require.main === module) {
  main();
}

module.exports = { SKILL_SPEC, buildTemplate, validateInput };
