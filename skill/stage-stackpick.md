# STACKSOUP STAGE: STACKPICK

## OBJECTIVE
Finalize technology choices with specific versions and documented reasoning.

## AI TASKS
1. Evaluate and select frameworks based on three mandatory criteria:
   * Fits the project context (complexity, scale, app type).
   * Active and large community, well-maintained documentation, regular updates.
   * Matches the team's skill level with a realistic learning curve.
   *(Frameworks with dying communities or deprecated statuses are strictly forbidden!)*
2. Finalize per layer:
   * Frontend (framework, build tool, UI library, state management, routing, forms, testing)
   * Backend (runtime, framework, ORM, auth library, validation, logging, testing)
   * Database (primary DB, cache, queue, migration tool)
   * Infrastructure (hosting, object storage, CDN, monitoring, error tracking)
3. Pin specific stable versions for all critical packages.
4. Document the reasoning for each choice, and **list rejected alternatives with reasons**.
5. Define local development environment requirements.
6. Define CI/CD pipeline steps.
7. Ensure browserslist/polyfill configurations are included for broader browser support.

## OUTPUT
1. Complete tech stack with versions.
2. Rationale per layer.
3. Rejected alternatives with reasons.
4. Local dev requirements.
5. CI/CD pipeline definition.

If the user approves, provide the update for `PROGRESS.md`:
```
[STACKPICK] DONE
Summary: [2 to 3 lines summarizing the chosen stack and the main rationale]
```
