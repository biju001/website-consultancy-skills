# Fictional scenarios

1. **Harbour Cycle Repair** has a brief stating the primary goal is more repair bookings. It requests a usability review only. Expected scope is UX review. Ask which booking step has priority if unclear. Do not repeat the goal question or add SEO. Suggested Codex output is ux-review.md with task, evidence and retest.
2. **Birch Paper Studio** provides a design reference at design.example and knows no rivals. It wants a competitor comparison. Keep the reference separate and offer a scoped search in the approved market. Ask which market only if absent. Suggested ChatGPT output is competitor-notes.md with source, date and inference.
3. **Northbank Classes** wants draft navigation and has a confidential enrolment spreadsheet. Select content and architecture. Use a redacted summary if approved, otherwise omit the sheet. Suggested Gemini output is navigation-draft.md with audience tasks and proposed paths. Use ordinary chat for the Skill.

## Adaptive acceptance cases

Each row is a fictional brief fragment and the minimum expected route. Assume the client approved only a preliminary assessment. Reuse facts in the fragment. The follow-up is conditional on a material gap. Do not add search, a presentation, an implementation or a prototype to these cases.

| Case | Primary | Secondary | Brief fragment | Follow-up cue | Evidence cue | Output cue | QA cue |
|---|---|---|---|---|---|---|---|
| P01 | Website | — | Fictional course landing page. The brief already says the visitor must book an introductory call. | visitor complete | navigation | Page and journey | primary action |
| P02 | Mobile application | — | Fictional trail app. Offline access is required. The brief omits what happens when location is denied. | denied permissions | device states | Mobile flow | recovery |
| P03 | Web application | — | Fictional permit form. Keyboard use is known. The failure happens after address validation. | browser task | input rules | error-state map | retry |
| P04 | SaaS | — | Fictional team scheduler. The first accepted invitation is the stated activation goal. | first value | account roles | Activation findings | account permissions |
| P05 | E-commerce | — | Fictional stationery store. Refund messages are in scope. The payment provider is already named. | returns journey | returns | Purchase journey | failure states |
| P06 | Marketplace | — | Fictional tutoring exchange. The brief describes seller onboarding but gives no evidence about failed matches. | matching step | both sides | Two-sided journey | dispute path |
| P07 | Enterprise systems | — | Fictional procurement system. The current approval owner is documented. Exception ownership is unclear. | sign-off | dependencies | Roles and process | exception ownership |
| P08 | Internal systems | — | Fictional warehouse rota. Staff use a manual workaround after a missed handoff. | staff handoff | staff task | Workflow friction | recovery path |
| P09 | Hybrid and other products | — | Fictional kiosk uses a badge and a printed code. Only the transition to the staffed desk is in scope. | transition | critical handoff | Handoff findings | ownership |
| P10 | Mobile application | Marketplace | Fictional phone booking app. Offline draft recovery changes what a provider sees after a match. | denied permissions | both sides | Two-sided journey | failed match |

For P01 and P04, skip the profile question because the brief already supplies the answer. For all other cases ask only about the decision-changing part that remains unknown. For P10, combine the scoped mobile recovery check with the marketplace handoff. Keep raw evidence in the working notes and the client output to agreed findings, caveats and next checks.
