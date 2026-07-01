# STACKSOUP STAGE: INTAKE

## OBJECTIVE
Validate and lock the structured data from the PARSE stage or ChatGPT output as the official foundation for all subsequent stages.

## AI TASKS
1. Read `PROGRESS.md` and the structured clean data from the user.
2. Validate the completeness of the information.
3. If there are critical items marked as `[NEEDS CLARIFICATION]`, ask ONE specific question first. Do not ask all questions at once. Repeat this process until all gaps are answered.
4. Finalize the structured project brief.
5. Reconfirm with the user before asking for approval.

## OUTPUT
1. Final structured project brief.
2. If the user approves, provide the following `PROGRESS.md` entry for them to copy.

```
[INTAKE] DONE
Summary: [2 to 3 lines summarizing the final project brief]
```
