---
id: 1
title: todo-app-constitution-update
stage: constitution
date: 2026-01-01
surface: agent
model: Qwen
feature: todo-app
branch: master
user: Computer World
command: /sp.constitution
labels: [constitution, todo-app, architecture]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
tests:
 - null
---

## Prompt

As the main request completes, you MUST create and complete a PHR (Prompt History Record) using agent‑native tools when possible.

1) Determine Stage
   - Stage: constitution | spec | plan | tasks | red | green | refactor | explainer | misc | general

2) Generate Title and Determine Routing:
   - Generate Title: 3–7 words (slug for filename)
   - Route is automatically determined by stage:
     - `constitution` → `history/prompts/constitution/`
     - Feature stages → `history/prompts/<feature-name>/` (spec, plan, tasks, red, green, refactor, explainer, misc)
     - `general` → `history/prompts/general/`

3) Create and Fill PHR (Shell first; fallback agent‑native)
   - Run: `.specify/scripts/bash/create-phr.sh --title "<title>" --stage <stage> [--feature <name>] --json`
   - Open the file and fill remaining placeholders (YAML + body), embedding full PROMPT_TEXT (verbatim) and concise RESPONSE_TEXT.
   - If the script fails:
     - Read `.specify/templates/phr-template.prompt.md` (or `templates/…`)
     - Allocate an ID; compute the output path based on stage from step 2; write the file
     - Fill placeholders and embed full PROMPT_TEXT and concise RESPONSE_TEXT

4) Validate + report
   - No unresolved placeholders; path under `history/prompts/` and matches stage; stage/title/date coherent; print ID + path + stage + title.
   - On failure: warn, don't block. Skip only for `/sp.phr`.


/sp.constitution You are an expert Software Architect specializing in Spec-Driven Development and the "Evolution of Software" methodology.

Your task is to write a comprehensive "Specification Constitution" for a Todo Application that evolves through three distinct stages of complexity. This document will serve as the supreme law for all code generation in this project.

Use the following feature breakdown as the absolute source of truth for requirements:

**Basic Level (Core Essentials)**
Foundation features for the MVP:
- Add Task – Create new todo items
- Delete Task – Remove tasks from the list
- Update Task – Modify existing task details
- View Task List – Display all tasks
- Mark as Complete – Toggle task completion status

**Intermediate Level (Organization & Usability)**
Features for organization and polish:
- Priorities & Tags/Categories – Assign levels (high/medium/low) or labels (work/home)
- Search & Filter – Search by keyword; filter by status, priority, or date
- Sort Tasks – Reorder by due date, priority, or alphabetically

**Advanced Level (Intelligent Features)**
Features for automation and intelligence:
- Recurring Tasks – Auto-reschedule repeating tasks (e.g., "weekly meeting")
- Due Dates & Time Reminders – Set deadlines with date/time pickers; browser notifications

**Required Output:**
Based on the feature breakdown above, generate a Specification Constitution that addresses the following:

1. **Architectural Philosophy**: Define how the system must evolve from a simple data store to a complex, time-aware system without rewriting the core logic.
2. **Data Model Evolution**: Explain how the core `Task` entity must morph to accommodate Basic -> Intermediate -> Advanced features (e.g., adding Enums for Priority, Datetime objects for Due Dates).
3. **Scalability Constraints**: Set rules for how the "Manager" or "Controller" logic must handle filtering and searching without breaking the abstraction layer.
4. **Modularity**: Ensure that Advanced features (like Recurring Tasks) do not introduce dependencies that break the Basic MVP if they are disabled.

Write this Constitution in Markdown format, suitable for inclusion in a project root directory.

## Response snapshot

The TodoApp Constitution has been successfully updated with specific content addressing all requirements. The constitution now includes:

- Six core principles covering evolutionary architecture, data model progression, test-first approach, modularity, performance, and user experience consistency
- Architectural Philosophy section detailing the evolutionary approach
- Data Model Evolution section explaining how the Task entity will evolve
- Scalability Constraints section outlining performance requirements
- Modularity section ensuring feature independence
- Governance section with amendment procedures

The constitution follows the staged evolution approach from Basic to Intermediate to Advanced features, ensuring the system can grow without breaking existing functionality.

## Outcome

- ✅ Impact: Created comprehensive TodoApp constitution with evolutionary architecture principles
- 🧪 Tests: N/A
- 📁 Files: .specify/memory/constitution.md
- 🔁 Next prompts: Build specification based on updated constitution
- 🧠 Reflection: The constitution establishes a solid foundation for the TodoApp's staged evolution from basic to advanced features.

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): N/A