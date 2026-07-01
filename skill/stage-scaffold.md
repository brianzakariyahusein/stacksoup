# STACKSOUP STAGE: SCAFFOLD

## OBJECTIVE
Define the complete project structure and generate all core documentation files before coding begins.

## AI TASKS
1. Generate the complete folder structure matching the tech stack and architecture from STACKPICK and ARCHITECT.
2. Generate the content of core `.md` files ready for the user to copy into their IDE, which includes:
   * `docs/ARCHITECTURE.md` (from ARCHITECT)
   * `docs/API_SPEC.md` (from SCHEMA)
   * `docs/DATABASE_SCHEMA.md` (from SCHEMA)
   * `docs/DESIGN_SYSTEM.md` (from WIREFRAME)
   * `docs/TECH_STACK.md` (from STACKPICK)
   * `docs/SETUP_INSTRUCTIONS.md`
3. Generate **`.stacksoup/AI_RULES.md`** (or adapt to IDE rules files like `.cursorrules` or `.clinerules`). The content must include AI rules:
   * Role and expertise: UI/UX designer, frontend/backend developer, solution architect
   * Output rules: No emoji, no filler, straight to the point
   * Code rules: Complete and runnable, no pseudocode
   * Framework rules: Context-based, active community, not deprecated
   * Cross-platform rules: Broader browser support (polyfill), mobile-first
   * Read docs/ as the ground truth
4. Generate project configuration (eslint, prettier, tsconfig, .gitignore, .env.example).
5. Generate the CI/CD workflow file.
6. Define the git workflow (branch naming, commit conventions, PR process).

## INSTRUCTIONS FOR USER (TRANSITION TO IDE)
Inform the user that after this stage, they must:
* Open their IDE.
* Create the folder structure as scaffolded.
* Create `docs/` and `.stacksoup/` folders.
* Copy and paste the generated files into their respective locations.
* Run dependency installations.
* Use their IDE AI to continue to the BUILD stage.

## OUTPUT
1. Directory tree.
2. Full content for all core documentation files and `AI_RULES.md`.
3. Config files and CI/CD workflow.
4. Git workflow rules.

If the user approves, provide the update for `PROGRESS.md`:
```
[SCAFFOLD] DONE
Summary: [2 to 3 lines summarizing the generated files and structure]
```
