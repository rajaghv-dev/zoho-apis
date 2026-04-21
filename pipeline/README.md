# Pipeline — New-Project Onboarding

`project_onboarding.py` wires all nine Zoho products together into a single automated workflow that runs when a new project kicks off.

## What it does (in order)

```
Step 1  Zoho Projects   → Create the project
Step 2  Zoho Sprints    → Set up Sprint 1 (14-day window)
Step 3  Zoho WorkDrive  → Create a "Project Docs" folder
Step 4  Zoho Connect    → Post a network announcement
Step 5  Zoho Cliq       → Notify the team channel
Step 6  Zoho Mail       → Send a welcome email to the team
Step 7  Zoho Flow       → Trigger any downstream automations
Step 8  Zoho Learn      → Publish an onboarding course & enroll the team
Step 9  Zoho Analytics  → Create a metrics table & seed initial project data
```

Each step prints its result and the pipeline continues even if an optional step fails (a `StepResult` is returned for every step — check `.ok` and `.error`).

## Required env vars

All vars from `.env.example` must be filled in.

## Run

```bash
cd zoho-apis
source .zoho-apis/bin/activate
python pipeline/project_onboarding.py
```

You can also pass a custom project name:

```bash
PIPELINE_PROJECT_NAME="Q2 Marketing Launch" python pipeline/project_onboarding.py
```
