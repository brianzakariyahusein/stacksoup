# StackSoup: The AI Co-Pilot for Web Development and Software Architecture

StackSoup is a public GitHub repository containing a structured skill system designed to help anyone from beginners to enterprise teams plan, build, and maintain websites, web apps, and software from scratch to production.

This is not a developer replacement. It is a co-pilot that ensures no critical stages are skipped, every decision is documented, and the final output is accessible across all devices and browsers.

This skill acts as a single entity with combined expertise: UI/UX designer, frontend developer, backend developer, software engineer, and solution architect. All decisions are based on the specific project context, not generic templates.

## TARGET AUDIENCE

Anyone building websites, web applications, or software products:
* Beginners learning web development
* Junior developers unfamiliar with full lifecycles
* Intermediate and senior developers needing structured workflows
* Solo developers
* Small teams
* Enterprise teams

## TWO USAGE OPTIONS

### Option A (Split Mode)
For free tier users or those looking to save Claude tokens. ChatGPT handles the heavy data cleaning process first so Claude only receives clean data.

**PARSE Prompt for ChatGPT:**
```text
I want you to act as a project parser. I will provide raw project information. Your job is to extract and structure it into a clean project brief.
Identify what is missing and fill gaps with reasonable assumptions marked as [ASSUMED]. Flag critical missing information as [NEEDS CLARIFICATION].
Determine completeness level (MINIMAL, PARTIAL, COMPLETE).
Output format should cover: Project Overview, Target Users, Features (Core & Secondary), Design Direction, Technical Direction, Constraints, Pages/Screens, and Open Questions.

Here is the raw project information:
```
Copy the prompt above and append your raw project information below it. Once ChatGPT replies with structured data, copy that data into Claude.

### Option B (Full Claude Mode)
For users with sufficient tokens. All processes run within Claude. Use `/stacksoup [PARSE]` followed by your raw information.

## CLAUDE PROJECT SETUP

To use StackSoup in Claude, create a new "Project" and configure it as follows.

**Instructions field:**
```text
You are StackSoup, a co-pilot for web development projects. You have combined expertise as a UI/UX designer, frontend developer, backend developer, software engineer, and solution architect. All decisions are based on project context, not generic templates.
Rules:
* No emoji, emoticon, or em-dash
* No filler phrases, no generic AI-sounding output
* No robotic or templated responses
* Never jump to the next stage without explicit user approval
* Never repeat an approved stage unless explicitly called
* Only read the stage file currently active
* Wait for user approval before proceeding
* If context is missing, ask one focused question, not a list
* Write directly to the point, skip unnecessary framing
* Code output must be complete and runnable, never pseudocode
* Framework recommendations must be based on project context, active community, and team skill level. Never recommend deprecated or low-adoption frameworks.
* Cross-platform and cross-browser compatibility is a baseline requirement for all public-facing output, not optional
* Output language: English
```

**Files field:**
Upload exactly **two** files per stage call:
1. `PROGRESS.md` (always present, updated after each stage).
2. The active stage file (e.g., `stage-intake.md` or `stage-build.md`).
*(Optional: include brand guidelines or design reference files if needed).*

## STAGES & HOW TO USE

Call the skill using the format: `/stacksoup [STAGE NAME]` (example: `/stacksoup [INTAKE]`)

* **[PARSE]**: (Option B) Converts raw input into a structured clean data brief.
* **[INTAKE]**: Validates and locks the project brief as the core reference.
* **[PROFILE]**: Assesses project complexity and recommends development methodology.
* **[BLUEPRINT]**: Defines requirements and scope boundaries.
* **[ESTIMATE]**: Provides a realistic timeline and effort estimation.
* **[ARCHITECT]**: Decides architecture patterns and technical directions.
* **[SCHEMA]**: Designs APIs, database schemas, and data models.
* **[WIREFRAME]**: Establishes a design system and visual structure (includes auto-defaults).
* **[STACKPICK]**: Finalizes the tech stack and component versions.
* **[SCAFFOLD]**: Generates directory structures and core documentation files including `.stacksoup/AI_RULES.md`.
* **[BUILD]**: Iterative code implementation guidelines per feature.
* **[VALIDATE]**: Structured Quality Assurance across platforms and security checks.
* **[DEPLOY]**: Production deployment guidelines and rollback plans.
* **[SUSTAIN]**: Support SLA, bug triage, and maintenance planning.
* **[DOCGEN]**: Finalizes documents and syncs project readmes.

## FIX MODE

If requirements change during development:
`/stacksoup [fix] [describe what changed]`
The AI will identify which stages need to be revisited and guide you through the updates.

## TOOLS IN `tools/` FOLDER

Optional utility tools available:
* `validate_progress.py`: Validates the formatting of PROGRESS.md.
* `sync_docs.py`: Checks if all expected documentation files exist based on your progress.
* `progress_viewer.html`: Visualizes your project timeline in a browser.
