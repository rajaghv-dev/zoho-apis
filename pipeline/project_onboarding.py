"""
Zoho APIs — New-Project Onboarding Pipeline

Chains all 9 Zoho products to automate onboarding when a new project starts:

  1. Zoho Projects   → create the project
  2. Zoho Sprints    → set up Sprint 1
  3. Zoho WorkDrive  → create a project-docs folder
  4. Zoho Connect    → post a network announcement
  5. Zoho Cliq       → notify the team channel
  6. Zoho Mail       → send a welcome email
  7. Zoho Flow       → trigger downstream automation
  8. Zoho Learn      → publish an onboarding course & enroll the team
  9. Zoho Analytics  → create a metrics table and seed initial data
"""

from __future__ import annotations

import os
import sys
import time
import traceback
from dataclasses import dataclass, field
from datetime import date, timedelta
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import requests
from dotenv import load_dotenv
from zoho_auth import get_access_token, get_session

load_dotenv()

# ── Config ────────────────────────────────────────────────────────────────────

PROJECT_NAME = os.getenv("PIPELINE_PROJECT_NAME", "New API Project")
TEAM_EMAIL = os.getenv("PIPELINE_TEAM_EMAIL", "")

PORTAL_ID = os.getenv("ZOHO_PROJECTS_PORTAL_ID", "")
SPRINTS_TEAM_ID = os.getenv("ZOHO_SPRINTS_TEAM_ID", "")
MAIL_ACCOUNT_ID = os.getenv("ZOHO_MAIL_ACCOUNT_ID", "")
CLIQ_CHANNEL = os.getenv("ZOHO_CLIQ_CHANNEL_UNIQUE_NAME", "general")
CONNECT_NETWORK_ID = os.getenv("ZOHO_CONNECT_NETWORK_ID", "")
WORKDRIVE_TEAM_ID = os.getenv("ZOHO_WORKDRIVE_TEAM_ID", "")
FLOW_ORG_ID = os.getenv("ZOHO_FLOW_ORG_ID", "")
FLOW_WEBHOOK_URL = os.getenv("ZOHO_FLOW_WEBHOOK_URL", "")
LEARN_ORG_ID = os.getenv("ZOHO_LEARN_ORG_ID", "")
ANALYTICS_ORG_ID = os.getenv("ZOHO_ANALYTICS_ORG_ID", "")
ANALYTICS_WORKSPACE_ID = os.getenv("ZOHO_ANALYTICS_WORKSPACE_ID", "")


# ── Result type ───────────────────────────────────────────────────────────────

@dataclass
class StepResult:
    step: int
    name: str
    ok: bool
    data: dict = field(default_factory=dict)
    error: str = ""

    def __str__(self):
        status = "OK" if self.ok else "FAIL"
        suffix = f" — {self.error}" if self.error else ""
        return f"  Step {self.step} [{status:4s}] {self.name}{suffix}"


def run_step(step: int, name: str, fn, *args, **kwargs) -> StepResult:
    print(f"\n── Step {step}: {name} {'─' * max(1, 50 - len(name))}")
    try:
        data = fn(*args, **kwargs)
        result = StepResult(step, name, ok=True, data=data or {})
        print(f"  Done.")
        return result
    except Exception as exc:
        print(f"  ERROR: {exc}")
        traceback.print_exc()
        return StepResult(step, name, ok=False, error=str(exc))


# ── Step implementations ──────────────────────────────────────────────────────

def step1_create_project(session) -> dict:
    resp = session.post(
        f"https://projectsapi.zoho.com/restapi/portal/{PORTAL_ID}/projects/",
        json={
            "name": PROJECT_NAME,
            "description": f"Auto-created by the onboarding pipeline on {date.today()}.",
        },
    )
    resp.raise_for_status()
    project = resp.json().get("projects", [{}])[0]
    pid = project.get("id_string") or project.get("id")
    print(f"  Project '{project.get('name')}'  ID: {pid}")
    return {"project_id": pid, "project_name": project.get("name")}


def step2_create_sprint(session, project_name: str) -> dict:
    today = date.today()
    start = today.strftime("%m-%d-%Y")
    end = (today + timedelta(days=14)).strftime("%m-%d-%Y")
    resp = session.post(
        f"https://sprints.zoho.com/apiv3/{SPRINTS_TEAM_ID}/sprints/",
        json={"name": f"{project_name} — Sprint 1", "start_date": start, "end_date": end},
    )
    resp.raise_for_status()
    sprint = resp.json().get("sprint_details", {})
    sid = sprint.get("sprintId") or sprint.get("id")
    print(f"  Sprint '{sprint.get('name')}'  ({start} → {end})  ID: {sid}")
    return {"sprint_id": sid}


def step3_create_workdrive_folder(session, project_name: str) -> dict:
    token = get_access_token()
    s = requests.Session()
    s.headers.update({"Authorization": f"Zoho-oauthtoken {token}", "Content-Type": "application/json"})

    # Get the first workspace as the parent
    ws_resp = s.get(f"https://www.zohoapis.com/workdrive/api/v1/teams/{WORKDRIVE_TEAM_ID}/workspaces")
    ws_resp.raise_for_status()
    workspaces = ws_resp.json().get("data", [])
    if not workspaces:
        raise RuntimeError("No WorkDrive workspaces found.")
    parent_id = workspaces[0]["id"]

    folder_resp = s.post(
        "https://www.zohoapis.com/workdrive/api/v1/files",
        json={
            "data": {
                "attributes": {"name": f"{project_name} — Docs", "parent_id": parent_id},
                "type": "files",
            }
        },
    )
    folder_resp.raise_for_status()
    folder = folder_resp.json().get("data", {})
    fid = folder.get("id")
    print(f"  Folder '{folder.get('attributes', {}).get('name')}'  ID: {fid}")
    return {"folder_id": fid}


def step4_post_connect_announcement(session, project_name: str) -> dict:
    resp = session.post(
        f"https://connect.zoho.com/api/v1/networks/{CONNECT_NETWORK_ID}/feeds/",
        json={"message": f"Project '{project_name}' has been kicked off! Check Projects & Sprints for details."},
    )
    resp.raise_for_status()
    data = resp.json()
    pid = data.get("feedId") or data.get("id")
    print(f"  Connect post ID: {pid}")
    return {"connect_post_id": pid}


def step5_cliq_notification(session, project_name: str) -> dict:
    resp = session.post(
        f"https://cliq.zoho.com/api/v2/channels/{CLIQ_CHANNEL}/message",
        json={
            "text": f"New project onboarded: *{project_name}*",
            "slides": [
                {
                    "type": "text",
                    "title": f"Project Kickoff: {project_name}",
                    "data": [
                        {"text": "Sprint 1 is ready. WorkDrive folder created. Welcome email sent."}
                    ],
                }
            ],
        },
    )
    resp.raise_for_status()
    print(f"  Cliq message sent to #{CLIQ_CHANNEL}")
    return {"cliq_channel": CLIQ_CHANNEL}


def step6_send_welcome_email(session, project_name: str) -> dict:
    if not TEAM_EMAIL:
        print("  Skipped — PIPELINE_TEAM_EMAIL not set.")
        return {}
    resp = session.post(
        f"https://mail.zoho.com/api/accounts/{MAIL_ACCOUNT_ID}/messages",
        json={
            "toAddress": TEAM_EMAIL,
            "subject": f"Welcome to {project_name}",
            "content": (
                f"Hi team,\n\n"
                f"The project '{project_name}' has been set up.\n\n"
                f"  • Sprint 1 is ready in Zoho Sprints\n"
                f"  • Project docs folder created in WorkDrive\n"
                f"  • Onboarding course available in Zoho Learn\n\n"
                f"Let's get to work!\n\n— Onboarding Bot"
            ),
            "mailFormat": "plaintext",
        },
    )
    resp.raise_for_status()
    print(f"  Email sent to {TEAM_EMAIL}")
    return {"email_sent_to": TEAM_EMAIL}


def step7_trigger_flow(project_name: str, context: dict) -> dict:
    if not FLOW_WEBHOOK_URL:
        print("  Skipped — ZOHO_FLOW_WEBHOOK_URL not set.")
        return {}
    resp = requests.post(
        FLOW_WEBHOOK_URL,
        json={
            "event": "project_onboarded",
            "project_name": project_name,
            "project_id": context.get("project_id"),
            "sprint_id": context.get("sprint_id"),
            "folder_id": context.get("folder_id"),
        },
        timeout=15,
    )
    resp.raise_for_status()
    print(f"  Flow triggered — response: {resp.text[:100]}")
    return {"flow_triggered": True}


def step8_learn_onboarding(session, project_name: str) -> dict:
    # Create a course
    portal_id = LEARN_ORG_ID
    course_resp = session.post(
        f"https://learn.zoho.com/api/v2/portals/{portal_id}/courses",
        json={
            "name": f"{project_name} — Onboarding",
            "description": f"Team onboarding course for {project_name}.",
            "status": "draft",
        },
    )
    course_resp.raise_for_status()
    course = course_resp.json().get("data", {})
    course_id = course.get("id")
    print(f"  Course '{course.get('name')}'  ID: {course_id}")

    # Enroll team
    if TEAM_EMAIL and course_id:
        enroll_resp = session.post(
            f"https://learn.zoho.com/api/v2/portals/{portal_id}/courses/{course_id}/enrollments",
            json={"email": TEAM_EMAIL},
        )
        enroll_resp.raise_for_status()
        print(f"  Enrolled {TEAM_EMAIL}")

    return {"course_id": course_id}


def step9_analytics_seed(session, project_name: str, context: dict) -> dict:
    import json as _json
    workspace_id = ANALYTICS_WORKSPACE_ID

    # Create a metrics table for this project
    table_resp = session.post(
        f"https://analyticsapi.zoho.com/restapi/v2/workspaces/{workspace_id}/views",
        params={"orgId": ANALYTICS_ORG_ID},
        json={
            "viewName": f"{project_name} — Metrics",
            "columns": [
                {"columnName": "Metric",    "dataType": "PlainText"},
                {"columnName": "Value",     "dataType": "DecimalNumber"},
                {"columnName": "CreatedAt", "dataType": "PlainText"},
            ],
        },
    )
    table_resp.raise_for_status()
    view_id = table_resp.json().get("data", {}).get("viewId")
    print(f"  Analytics table ID: {view_id}")

    # Seed initial project metrics
    from datetime import date as _date
    today = str(_date.today())
    seed_data = {
        "columns": ["Metric", "Value", "CreatedAt"],
        "rows": [
            ["sprint_count",  1,   today],
            ["task_count",    0,   today],
            ["team_size",     1,   today],
        ],
    }
    session.post(
        f"https://analyticsapi.zoho.com/restapi/v2/workspaces/{workspace_id}/views/{view_id}/data",
        params={"orgId": ANALYTICS_ORG_ID},
        json={"jsonData": _json.dumps(seed_data)},
    ).raise_for_status()
    print(f"  Seeded 3 initial metrics rows.")
    return {"analytics_view_id": view_id}


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    print(f"\n{'═' * 60}")
    print(f"  Zoho APIs — New-Project Onboarding Pipeline")
    print(f"  Project: {PROJECT_NAME}")
    print(f"{'═' * 60}")

    session = get_session()
    context: dict[str, Any] = {}
    results: list[StepResult] = []

    # ── Step 1: Projects ───────────────────────────────────────────────────────
    if PORTAL_ID:
        r = run_step(1, "Zoho Projects — create project", step1_create_project, session)
        results.append(r)
        if r.ok:
            context.update(r.data)
    else:
        print("\n  Step 1 SKIPPED — ZOHO_PROJECTS_PORTAL_ID not set.")

    # ── Step 2: Sprints ────────────────────────────────────────────────────────
    if SPRINTS_TEAM_ID:
        r = run_step(2, "Zoho Sprints — create Sprint 1", step2_create_sprint, session, PROJECT_NAME)
        results.append(r)
        if r.ok:
            context.update(r.data)
    else:
        print("\n  Step 2 SKIPPED — ZOHO_SPRINTS_TEAM_ID not set.")

    # ── Step 3: WorkDrive ──────────────────────────────────────────────────────
    if WORKDRIVE_TEAM_ID:
        r = run_step(3, "Zoho WorkDrive — create docs folder", step3_create_workdrive_folder, session, PROJECT_NAME)
        results.append(r)
        if r.ok:
            context.update(r.data)
    else:
        print("\n  Step 3 SKIPPED — ZOHO_WORKDRIVE_TEAM_ID not set.")

    # ── Step 4: Connect ────────────────────────────────────────────────────────
    if CONNECT_NETWORK_ID:
        r = run_step(4, "Zoho Connect — post announcement", step4_post_connect_announcement, session, PROJECT_NAME)
        results.append(r)
    else:
        print("\n  Step 4 SKIPPED — ZOHO_CONNECT_NETWORK_ID not set.")

    # ── Step 5: Cliq ───────────────────────────────────────────────────────────
    r = run_step(5, "Zoho Cliq — notify channel", step5_cliq_notification, session, PROJECT_NAME)
    results.append(r)

    # ── Step 6: Mail ───────────────────────────────────────────────────────────
    if MAIL_ACCOUNT_ID:
        r = run_step(6, "Zoho Mail — send welcome email", step6_send_welcome_email, session, PROJECT_NAME)
        results.append(r)
    else:
        print("\n  Step 6 SKIPPED — ZOHO_MAIL_ACCOUNT_ID not set.")

    # ── Step 7: Flow ───────────────────────────────────────────────────────────
    r = run_step(7, "Zoho Flow — trigger webhook", step7_trigger_flow, PROJECT_NAME, context)
    results.append(r)

    # ── Step 8: Learn ──────────────────────────────────────────────────────────
    if LEARN_ORG_ID:
        r = run_step(8, "Zoho Learn — onboarding course", step8_learn_onboarding, session, PROJECT_NAME)
        results.append(r)
    else:
        print("\n  Step 8 SKIPPED — ZOHO_LEARN_ORG_ID not set.")

    # ── Step 9: Analytics ──────────────────────────────────────────────────────
    if ANALYTICS_ORG_ID and ANALYTICS_WORKSPACE_ID:
        r = run_step(9, "Zoho Analytics — seed metrics table", step9_analytics_seed, session, PROJECT_NAME, context)
        results.append(r)
        if r.ok:
            context.update(r.data)
    else:
        print("\n  Step 9 SKIPPED — ZOHO_ANALYTICS_ORG_ID / ZOHO_ANALYTICS_WORKSPACE_ID not set.")

    # ── Summary ────────────────────────────────────────────────────────────────
    print(f"\n{'═' * 60}")
    print("  Pipeline Summary")
    print(f"{'═' * 60}")
    for r in results:
        print(r)

    ok_count = sum(1 for r in results if r.ok)
    print(f"\n  {ok_count}/{len(results)} steps completed successfully.")

    if context:
        print("\n  Created resources:")
        for k, v in context.items():
            print(f"    {k}: {v}")


if __name__ == "__main__":
    main()
