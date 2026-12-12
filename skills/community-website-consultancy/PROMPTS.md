# Generate a task prompt

Write one prompt for each approved task. Use only the minimum authorised context and attachments. Default to a fresh client-specific chat. Use an existing chat only when it is confirmed for this client and task. Use a separate chat for an independent pass.

- Objective and decision the work should support
- Client alias, approved context and the relevant product question, method and QA check
- Platform, verified available model or conditional model recommendation, thinking effort, research mode and prompt-only, assisted or execution mode
- Fresh or existing conversation and exact instruction file or reference section needed
- Allowed inputs, URLs, dates and research limits
- Sensitive information to omit and permitted attachments
- Requested deliverable, audience, filename, approved destination and acceptance check
- Who reviews next, where to save the original and whether to export a six-field handoff
- Stop when the decision and acceptance check are met or the agreed evidence limit is reached. Name remaining gaps.
- Evidence schema with source, date, method, uncertainty and next check

Use **prompt-only** for a task brief, **assisted** for evidence review using authorised tools, and **execution** only for explicitly permitted local or staging work. Recommend the smallest available surface that fits the task, account plan, quota, confidentiality and permissions. Fall back to approved excerpts or an on-demand manual check.

Suggest an existing skill only if it adds a specific method. Use `ui-ux-pro-max` for an interface or design-system question, `frontend-design` for an approved design concept, `web-design-guidelines` for a scoped interface review, or `seo-audit` for an explicit public-search question. Use the existing pinned upstream notice when available. Installation, connectors and paid services are optional. The Markdown review works independently.

For ChatGPT use uploaded Project references or pasted sections. For Gemini use the Skill in ordinary chat. In Deep Research paste the task and approved references into a separate chat. For Claude use Project Knowledge, pasted references or the optional Skill. For Codex name approved workspace paths and keep live sites read-only. Use the simplest available model and effort appropriate to the decision. Check access and quotas on the selected surface. Web tools cannot assume access to local files, installed Codex skills or another chat.

## Reusable consultant profile

Reuse an approved profile or offer a short Markdown note with platform, plan and visible models; local tools and research/design/development access; free or paid preferences and budget; single or multiple platforms; and confidentiality limits. Ask only for a missing fact that changes the current decision. Save the note locally and update only changed fields; share an approved excerpt when needed. Never include credentials or assume account or cross-platform access.

Default to one available platform and recommend models conditionally until availability is confirmed. Use low effort for extraction, standard for most synthesis and higher effort for consequential analysis. Use supplied evidence first, scoped browsing only when permitted and deep research only when it resolves a material gap.

Label a specialist **Recommended** for fit, **Installed** after checking it on the chosen agent, and **Executable** only after confirming tools, prerequisites and task permissions. An unavailable or unconfirmed specialist can be replaced by the named guide section and manual checks.

## Manual handoff and resume

Keep dated working notes separate from the approved client summary. For a fresh chat, write a self-contained block headed `## Handoff`. Use these fields, one short line each where practical.

- **Scope and revision:** Client alias, stage, exact approved scope revision, authorised work, business objective and key success condition. Keep any user, environment or workflow condition that defines success, and limits on evidence or access.
- **Fixed requirements:** Every material constraint or requirement that still applies.
- **Exclusions and prohibitions:** Name each material exclusion and prohibited action. Note any separate approval the next session needs.
- **Approved decisions:** What the client or owner has already agreed. Keep suggestions and tentative decisions separate.
- **Open questions and evidence gaps:** What is unknown or blocked and the next check, if known.
- **Progress and next action:** What is complete or underway and the next authorised step. Include the expected output or source reference where it matters.

Use short phrases. Aim for about 120 words on a small engagement, with room for every material limit. Omit generic toolkit rules and details that do not affect this task. Keep confirmed progress distinct from newly drafted or proposed work. A named audience does not grant permission to contact them. State when a field has no applicable item or is unknown. Before exporting, compare the snapshot with the approved brief and restore any omitted success condition, fixed requirement, exclusion or decision. Share only the current snapshot and material approved for the destination. Keep affected work local if you cannot share a material boundary safely.

When resuming, read the six fields before proceeding. Preserve fixed requirements and each prohibition in any new handoff. If a missing, stale or conflicting detail changes the next step or its authority, ask one focused question and pause the affected work. Resume only the authorised next step.

Created by Iqram Ahmed. [Portfolio](https://iqramahmed.com/) · [LinkedIn](https://www.linkedin.com/in/iqramahmed/)
