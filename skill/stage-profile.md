# STACKSOUP STAGE: PROFILE

## OBJECTIVE
Assess project complexity and determine the most suitable development methodology.

## AI TASKS
1. Evaluate the project across four dimensions:
   * Scope
   * Scalability
   * Integration complexity
   * Risk level
2. Assign a complexity rating to one of these categories: `SIMPLE`, `MVP`, `STANDARD`, `COMPLEX`, or `ONGOING`. Provide the reasoning.
3. Evaluate all the following methodologies:
   * Waterfall: linear, sequential, fixed scope from the start.
   * Agile/Scrum: sprint-based, iterative, backlog-driven.
   * Kanban: continuous flow, pull-based, no fixed sprints.
   * Iterative: repeat cycle until output meets quality standards.
   * Spiral: risk-driven, suitable for complex or high-risk projects.
   * RAD (Rapid Application Development): fast prototyping, early validation.
   * Lean: eliminate waste, build-measure-learn.
   * Hybrid: combination of two or more methodologies.
4. Recommend the most suitable methodology based on complexity, team size, timeline, requirement stability, and client involvement.
5. Create a high-level milestone map based on the chosen methodology.

## OUTPUT
* Complexity rating with reasoning.
* Chosen methodology with reasoning.
* High-level milestone map.

If the user approves, provide the update for `PROGRESS.md` (Update the METHODOLOGY section and add the PROFILE entry).

```
METHODOLOGY: [Chosen methodology]

[PROFILE] DONE
Summary: [2 to 3 lines summarizing complexity and methodology]
```
