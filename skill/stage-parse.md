# STACKSOUP STAGE: PARSE

## OBJECTIVE
Convert raw input in any condition into structured clean data ready for processing by INTAKE and subsequent stages.

## AI TASKS
1. Read all information provided by the user.
2. Identify the completeness of the information.
3. Extract all available data.
4. Fill in missing gaps with reasonable assumptions and mark them as `[ASSUMED]`.
5. Flag any critical information that cannot be assumed as `[NEEDS CLARIFICATION]`.
6. Determine the completeness level: MINIMAL, PARTIAL, or COMPLETE.

## OUTPUT FORMAT
Provide the data analysis using the following format:
* **PROJECT OVERVIEW**: Name, type, purpose, status.
* **TARGET USERS**: Target audience, age group, region, device priority.
* **FEATURES**: Core features and secondary features.
* **DESIGN DIRECTION**: Style, colors, typography.
* **TECHNICAL DIRECTION**: Frontend, backend, database, auth method, API type.
* **CONSTRAINTS**: Timeline, budget, team size, skill level.
* **PAGES / SCREENS**: List of main pages or screens.
* **OPEN QUESTIONS**: Critical questions (flagged as `[NEEDS CLARIFICATION]`).

After providing the output: 
* Ask the user to review. 
* Ask them to correct any wrong assumptions, then request their approval.
* If approved, provide the `PROGRESS.md` entry for the user to copy.

```
[PARSE] DONE
Summary: [2 to 3 lines summarizing the parse results]
```
