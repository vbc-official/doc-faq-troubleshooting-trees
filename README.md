# Building Symptom-to-Fix Troubleshooting Decision Trees and FAQs (Xây dựng cây quyết định xử lý sự cố và FAQ theo triệu chứng)

> **Category / Danh mục:** Technical & Business Writing | **Repository:** `vbc-official/doc-faq-troubleshooting-trees` | **License:** MIT

- **EN:** Builds structured symptom-to-fix troubleshooting guides, decision trees, and high-signal FAQs that let users and support engineers diagnose and resolve issues without escalating.
- **VI:** **Xây dựng cây quyết định xử lý sự cố và FAQ theo triệu chứng** - Thiết lập tài liệu gỡ lỗi theo mô hình triệu chứng-đến-cách-sửa, cây quyết định và FAQ chất lượng cao giúp người dùng và bộ phận hỗ trợ tự xử lý mà không cần chuyển cấp.

---

## 1. Overview & Core Capabilities / Tổng quan & Chức năng

This bilingual SEO skill equips AI agents and practitioners with a complete, repeatable execution workflow for **Building Symptom-to-Fix Troubleshooting Decision Trees and FAQs** (**Xây dựng cây quyết định xử lý sự cố và FAQ theo triệu chứng**):
1. **Input Schema Enforcement / Kiểm tra đầu vào:** Validates 4 required input fields before execution begins.
2. **Structured 5-Step Workflow / Quy trình 5 bước chuẩn:** Guides execution from discovery and standards checks through final deliverable generation.
3. **Guardrails & Quality Gate / Kiểm soát chất lượng:** Enforces domain rules, highlights common failure modes, and provides a 4-item verification checklist.

## 2. When to Use & Sample Prompts / Khi nào sử dụng & Câu lệnh mẫu

- Creating a help center troubleshooting guide or internal support playbook for recurring customer issues.
- Converting a pile of resolved support tickets into self-serve diagnostic trees.
- Rewriting vague FAQs into actionable, symptom-indexed answers.

**Sample Prompts (EN / VI):**
- *"Use `doc-faq-troubleshooting-trees` to execute Building Symptom-to-Fix Troubleshooting Decision Trees and FAQs for my current project."*
- *"Áp dụng skill `doc-faq-troubleshooting-trees` (Xây dựng cây quyết định xử lý sự cố và FAQ theo triệu chứng) cho dự án hiện tại và xuất checklist nghiệm thu."*
- *"Generate the required input template and verification checklist for Building Symptom-to-Fix Troubleshooting Decision Trees and FAQs."*

## 3. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn

- Organize by user symptom, not internal architecture: users search for what they see ('403 Forbidden on upload'), not your microservice name.
- Diagnose before prescribing: use binary Yes/No checks to isolate the root cause before giving a fix.
- Exact verification: every fix must tell the user how to confirm the issue is actually resolved.

## 4. Required Inputs / Dữ liệu đầu vào

| Input Field | Requirement & Format |
| :--- | :--- |
| **Top Symptoms / Tickets** | Exact error messages, HTTP codes, or user-visible failure symptoms. |
| **Diagnostic Checks** | Logs, CLI commands, UI indicators, or settings to inspect to narrow down causes. |
| **Verified Fixes & Workarounds** | Concrete steps to resolve each root cause and when to escalate. |
| **Escalation Path** | What diagnostic bundle/info the user should attach if they still need support. |

**Sample JSON Payload (`input.json`):**
```json
{
  "Top Symptoms / Tickets": "<Exact error messages, HTTP codes, or user-visibl>",
  "Diagnostic Checks": "<Logs, CLI commands, UI indicators, or settings t>",
  "Verified Fixes & Workarounds": "<Concrete steps to resolve each root cause and wh>",
  "Escalation Path": "<What diagnostic bundle/info the user should atta>"
}
```

## 5. Step-by-Step Workflow / Quy trình thực hiện từng bước

### Step 1: Group Issues by Exact Error or Symptom
  - Use verbatim error strings or observable symptoms as headings so search engines and Ctrl+F find them instantly.
  - Add a quick 'Quick Triage Table' at the top mapping Symptom -> Likely Cause -> Jump Link.

### Step 2: Build Binary Diagnostic Decision Trees
  - Order checks from fastest/most common to rarest (e.g., Check 1: Network/Auth -> Check 2: Permissions -> Check 3: Payload).
  - Format each branch clearly ('If command returns X -> go to Fix A; if Y -> go to Fix B') or include a clean Mermaid decision flowchart.

### Step 3: Write Concrete, Safe Remediation Steps
  - Provide exact commands, config snippets, or UI clicks for each fix.
  - Include a 'Verify Resolution' step and warn before any destructive reset or cache clear.

### Step 4: Structure High-Signal FAQs
  - Write questions in the user's natural voice ('Why does my webhook time out after 5s?') and answer directly in Sentence 1.
  - Link related troubleshooting sections rather than duplicating steps.

### Step 5: Define the Escalation Payload
  - End with a 'Still Stuck? Contact Support With:' checklist (timestamp UTC, request ID, OS/SDK version, sanitized logs) to eliminate back-and-forth.
  - Specify expected support channels and response SLAs by severity or plan tier.

## 6. Rules, Formulas & Guardrails / Quy tắc & Định mức kiểm soát

- Symptom-Cause-Fix-Verify Pattern: Every troubleshooting entry must contain all 4 blocks.
- Fastest-Check-First Rule: Always place 10-second checks (env vars, token expiry) before 10-minute checks (reinstalling).
- Zero Dead-End FAQs: Every FAQ answer must either solve the question directly or link to the exact next action.

## 7. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu

### Common Pitfalls to Avoid
- [!] Writing 'Check your configuration' without specifying which file, key, or expected value.
- [!] Hiding error codes in prose instead of placing them in headings for searchability.
- [!] Telling users to 'contact support' without specifying what logs or IDs support needs.

### Verification Checklist
- [ ] Symptom-indexed Troubleshooting Guide with Quick Triage Table and binary diagnostic steps.
- [ ] Mermaid decision tree (optional/helpful for multi-branch flows).
- [ ] Verified Fix + Confirmation step for every root cause.
- [ ] Escalation checklist specifying exact diagnostic info to gather.

## 8. Installation & Repository Layout / Hướng dẫn Cài đặt & Cấu trúc Kho

### Quick Install / Cài đặt nhanh
```bash
git clone https://github.com/vbc-official/doc-faq-troubleshooting-trees.git
```

- **Antigravity Plugin:** Copy this repository into `%USERPROFILE%\.gemini\config\plugins\doc-faq-troubleshooting-trees` (Windows) or `~/.gemini/config/plugins/doc-faq-troubleshooting-trees` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** Copy `skills/doc-faq-troubleshooting-trees/` into `.agents/skills/doc-faq-troubleshooting-trees` or `.claude/skills/doc-faq-troubleshooting-trees`.

### Repository Layout / Cấu trúc tệp
```text
doc-faq-troubleshooting-trees/
├── SKILL.md                              # Bilingual EN/VI agent instruction specification
├── skills/doc-faq-troubleshooting-trees/SKILL.md         # Plugin-compatible skill path
├── plugin.json                           # Antigravity plugin manifest
├── README.md                             # Bilingual EN/VI user & SEO guide
└── assets/icon.svg
```

## License / Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
