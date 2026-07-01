# STACKSOUP STAGE: DEPLOY

## OBJECTIVE
Execute a secure production deployment with a defined rollback plan.

## AI TASKS
1. Generate a specific pre-deployment checklist based on the tech stack and hosting platform chosen in STACKPICK.
2. Provide step-by-step deployment instructions:
   * Database migration steps.
   * Backend deployment.
   * Frontend deployment.
   * DNS and SSL setup.
   * Environment variables configuration.
3. Define the health check procedure to be executed post-deployment.
4. Define the rollback steps per layer (frontend, backend, database).
5. Set up monitoring and alerting guidelines.
6. Generate a launch announcement template.

## OUTPUT
1. Pre-deployment checklist and deployment guide.
2. Rollback plan.
3. Health check procedure.
4. Monitoring setup guide.
5. Launch announcement template.

If the user approves, provide the update for `PROGRESS.md`:
```
[DEPLOY] DONE
Summary: [2 to 3 lines summarizing deployment guides, hosting stack, and rollback procedures]
```
