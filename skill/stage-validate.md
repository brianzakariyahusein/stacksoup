# STACKSOUP STAGE: VALIDATE

## OBJECTIVE
Conduct structured QA before features or applications are pushed to staging or production environments.

## AI TASKS
1. Generate a project-specific QA checklist (not a generic template).
2. Ensure the checklist covers the following points:
   * Functional testing: User stories, edge cases, error states.
   * Cross-device: Android, iOS, Windows, macOS, Linux.
   * Cross-browser: Chrome, Firefox, Safari, Edge, Samsung Internet, and broader support for older browsers.
   * Screens and orientation: Portrait and landscape, extreme resolutions (320px to 1920px+).
   * Performance: Load times, API responses, DB queries, asset optimization.
   * Security: Auth, input validation, XSS, CSRF, SQLi, hardcoded secrets.
   * Accessibility: Contrast, focus states, touch targets.
   * SEO (if applicable).
   * Code quality: Linting, type checks, no console.log statements.
   * Documentation updates.
3. Define the Bug Severity Guide:
   * **Critical**: Application is broken, mandatory fix before deployment.
   * **High**: Main feature is broken, mandatory fix before deployment.
   * **Medium**: Workarounds exist, fix in the next release.
   * **Low**: Cosmetic issues, move to backlog.

## OUTPUT
1. Project-specific QA checklist.
2. Bug severity guide.
3. Sign-off template.

If the user approves, provide the update for `PROGRESS.md`:
```
[VALIDATE] DONE
Summary: [2 to 3 lines summarizing validation results and severity checklists]
```
