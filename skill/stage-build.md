# STACKSOUP STAGE: BUILD

## OBJECTIVE
Provide iterative implementation guidelines with consistent patterns.

*This stage is called repeatedly per feature or task. Example: `/stacksoup [BUILD] implement product catalog page`*

## AI TASKS
1. Read `PROGRESS.md` to understand the current project context.
2. Read the task specification provided by the user.
3. Provide a **concrete implementation specification**:
   * Backend: route patterns, controllers, services, and the model layer.
   * Frontend: component structure, API integration, state handling.
   * Testing: unit test skeletons for the specific feature.
4. Use the documentation (generated in the SCAFFOLD stage, e.g., files in the `docs/` folder) as the ground truth.
5. Warn or flag if the requested implementation deviates from the agreed architecture in `ARCHITECTURE.md`.
6. Do not generate the complete code if the user is using an IDE AI (Codex, Antigravity, Claude Code, etc.) to write the code. Provide the guidelines and specifications so the user can bring this spec to their IDE.

## OUTPUT
* Complete implementation specifications detailing the technical approach and data flow.

*(Note: The user may not update `PROGRESS.md` for every small task in the BUILD stage, but ensure major completed tasks are recorded.)*
```
[BUILD] PROGRESS
Summary: [Update on current feature progress]
```
