---
name: doc-faq-troubleshooting-trees
description: >-
  Use when: Creating a help center troubleshooting guide or internal support playbook for recurring customer issues. Builds structured symptom-to-fix troubleshooting guides, decision trees, and high-signal FAQs that let users and support engineers diagnose and resolve issues without escalating. Produces: Symptom-indexed Troubleshooting Guide with Quick Triage Table and binary diagnostic steps. | Kích hoạt khi cần: Xây dựng cây quyết định xử lý sự cố và FAQ theo triệu chứng - Thiết lập tài liệu gỡ lỗi theo mô hình triệu chứng-đến-cách-sửa, cây quyết định và FAQ chất lượng cao giúp người dùng và bộ phận hỗ trợ tự xử lý mà không cần chuyển cấp..
---

# Building Symptom-to-Fix Troubleshooting Decision Trees and FAQs (Xây dựng cây quyết định xử lý sự cố và FAQ theo triệu chứng)

> **Language Rule / Quy tắc ngôn ngữ:** Respond in the user's language (English or Vietnamese) or bilingually when requested.
> **Category / Danh mục:** Technical & Business Writing | **Repository:** `vbc-official/doc-faq-troubleshooting-trees`
> **VI Summary:** Thiết lập tài liệu gỡ lỗi theo mô hình triệu chứng-đến-cách-sửa, cây quyết định và FAQ chất lượng cao giúp người dùng và bộ phận hỗ trợ tự xử lý mà không cần chuyển cấp.

## 1. When to Use / Khi nào kích hoạt
- Creating a help center troubleshooting guide or internal support playbook for recurring customer issues.
- Converting a pile of resolved support tickets into self-serve diagnostic trees.
- Rewriting vague FAQs into actionable, symptom-indexed answers.

## 2. Core Principles & Standards / Nguyên tắc & Tiêu chuẩn
- Organize by user symptom, not internal architecture: users search for what they see ('403 Forbidden on upload'), not your microservice name.
- Diagnose before prescribing: use binary Yes/No checks to isolate the root cause before giving a fix.
- Exact verification: every fix must tell the user how to confirm the issue is actually resolved.

## 3. Required Inputs / Dữ liệu đầu vào
| Input Field | Requirement & Format |
| :--- | :--- |
| **Top Symptoms / Tickets** | Exact error messages, HTTP codes, or user-visible failure symptoms. |
| **Diagnostic Checks** | Logs, CLI commands, UI indicators, or settings to inspect to narrow down causes. |
| **Verified Fixes & Workarounds** | Concrete steps to resolve each root cause and when to escalate. |
| **Escalation Path** | What diagnostic bundle/info the user should attach if they still need support. |

## 4. Step-by-Step Workflow / Quy trình thực hiện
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

## 5. Rules, Formulas & Guardrails / Quy tắc kiểm soát
- Symptom-Cause-Fix-Verify Pattern: Every troubleshooting entry must contain all 4 blocks.
- Fastest-Check-First Rule: Always place 10-second checks (env vars, token expiry) before 10-minute checks (reinstalling).
- Zero Dead-End FAQs: Every FAQ answer must either solve the question directly or link to the exact next action.

## 6. Common Pitfalls & Verification Checklist / Lỗi thường gặp & Checklist nghiệm thu
### Common Pitfalls to Avoid
- [!] Writing 'Check your configuration' without specifying which file, key, or expected value.
- [!] Hiding error codes in prose instead of placing them in headings for searchability.
- [!] Telling users to 'contact support' without specifying what logs or IDs support needs.

### Verification Checklist
- [ ] Symptom-indexed Troubleshooting Guide with Quick Triage Table and binary diagnostic steps.
- [ ] Mermaid decision tree (optional/helpful for multi-branch flows).
- [ ] Verified Fix + Confirmation step for every root cause.
- [ ] Escalation checklist specifying exact diagnostic info to gather.
