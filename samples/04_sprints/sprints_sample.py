"""
Zoho Sprints API — comprehensive sample
Scopes needed:
  ZohoSprints.teams.READ
  ZohoSprints.sprints.ALL
  ZohoSprints.items.ALL
  ZohoSprints.epics.ALL
  ZohoSprints.releases.ALL
  ZohoSprints.comments.ALL
"""

import os
import sys
from pathlib import Path
from datetime import date, timedelta

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from dotenv import load_dotenv
from zoho_auth import get_session

load_dotenv()

BASE = "https://sprints.zoho.com/apiv3"


# ── Teams ─────────────────────────────────────────────────────────────────────

def list_teams(s):
    r = s.get(f"{BASE}/")
    r.raise_for_status()
    return r.json().get("login_workbook", [])


def get_team(s, team_id):
    r = s.get(f"{BASE}/{team_id}/")
    r.raise_for_status()
    return r.json()


def list_team_members(s, team_id):
    r = s.get(f"{BASE}/{team_id}/users/")
    r.raise_for_status()
    return r.json().get("users", {}).get("userdetails", [])


# ── Projects ──────────────────────────────────────────────────────────────────

def list_projects(s, team_id):
    r = s.get(f"{BASE}/{team_id}/projects/")
    r.raise_for_status()
    return r.json().get("projects", {}).get("projectdetails", [])


def get_project(s, team_id, project_id):
    r = s.get(f"{BASE}/{team_id}/projects/{project_id}/")
    r.raise_for_status()
    return r.json().get("project_details", {})


def create_project(s, team_id, name, description=""):
    r = s.post(f"{BASE}/{team_id}/projects/",
               json={"name": name, "description": description})
    r.raise_for_status()
    return r.json().get("project_details", {})


def update_project(s, team_id, project_id, **fields):
    r = s.put(f"{BASE}/{team_id}/projects/{project_id}/", json=fields)
    r.raise_for_status()
    return r.json().get("project_details", {})


def delete_project(s, team_id, project_id):
    r = s.delete(f"{BASE}/{team_id}/projects/{project_id}/")
    r.raise_for_status()
    return r.json()


# ── Sprints ───────────────────────────────────────────────────────────────────

def list_sprints(s, team_id, project_id):
    r = s.get(f"{BASE}/{team_id}/sprints/", params={"projectId": project_id})
    r.raise_for_status()
    return r.json().get("sprints", {}).get("sprintdetails", [])


def get_sprint(s, team_id, sprint_id):
    r = s.get(f"{BASE}/{team_id}/sprints/{sprint_id}/")
    r.raise_for_status()
    return r.json().get("sprint_details", {})


def create_sprint(s, team_id, name, project_id, start_date, end_date):
    r = s.post(f"{BASE}/{team_id}/sprints/",
               json={"name": name, "projectId": project_id,
                     "start_date": start_date, "end_date": end_date})
    r.raise_for_status()
    return r.json().get("sprint_details", {})


def update_sprint(s, team_id, sprint_id, **fields):
    r = s.put(f"{BASE}/{team_id}/sprints/{sprint_id}/", json=fields)
    r.raise_for_status()
    return r.json().get("sprint_details", {})


def start_sprint(s, team_id, sprint_id):
    r = s.post(f"{BASE}/{team_id}/sprints/{sprint_id}/startSprint/")
    r.raise_for_status()
    return r.json()


def complete_sprint(s, team_id, sprint_id):
    r = s.post(f"{BASE}/{team_id}/sprints/{sprint_id}/completeSprint/")
    r.raise_for_status()
    return r.json()


def delete_sprint(s, team_id, sprint_id):
    r = s.delete(f"{BASE}/{team_id}/sprints/{sprint_id}/")
    r.raise_for_status()
    return r.json()


# ── Work Items ────────────────────────────────────────────────────────────────

def list_items(s, team_id, sprint_id):
    r = s.get(f"{BASE}/{team_id}/sprints/{sprint_id}/item/")
    r.raise_for_status()
    return r.json().get("item_details", [])


def get_item(s, team_id, sprint_id, item_id):
    r = s.get(f"{BASE}/{team_id}/sprints/{sprint_id}/item/{item_id}/")
    r.raise_for_status()
    return r.json().get("item_details", {})


def create_item(s, team_id, sprint_id, name, item_type="Story",
                priority="Medium", description=""):
    r = s.post(f"{BASE}/{team_id}/sprints/{sprint_id}/item/",
               json={"name": name, "type": item_type,
                     "priority": priority, "description": description})
    r.raise_for_status()
    return r.json().get("item_details", {})


def update_item(s, team_id, sprint_id, item_id, **fields):
    r = s.put(f"{BASE}/{team_id}/sprints/{sprint_id}/item/{item_id}/", json=fields)
    r.raise_for_status()
    return r.json().get("item_details", {})


def delete_item(s, team_id, sprint_id, item_id):
    r = s.delete(f"{BASE}/{team_id}/sprints/{sprint_id}/item/{item_id}/")
    r.raise_for_status()
    return r.json()


def list_backlog_items(s, team_id, project_id):
    r = s.get(f"{BASE}/{team_id}/backlog/item/", params={"projectId": project_id})
    r.raise_for_status()
    return r.json().get("item_details", [])


def create_backlog_item(s, team_id, project_id, name, item_type="Story"):
    r = s.post(f"{BASE}/{team_id}/backlog/item/",
               json={"name": name, "type": item_type, "projectId": project_id})
    r.raise_for_status()
    return r.json().get("item_details", {})


# ── Item Comments ─────────────────────────────────────────────────────────────

def list_comments(s, team_id, sprint_id, item_id):
    r = s.get(f"{BASE}/{team_id}/sprints/{sprint_id}/item/{item_id}/comment/")
    r.raise_for_status()
    return r.json().get("comment_details", [])


def add_comment(s, team_id, sprint_id, item_id, content):
    r = s.post(f"{BASE}/{team_id}/sprints/{sprint_id}/item/{item_id}/comment/",
               json={"content": content})
    r.raise_for_status()
    return r.json().get("comment_details", {})


def delete_comment(s, team_id, sprint_id, item_id, comment_id):
    r = s.delete(f"{BASE}/{team_id}/sprints/{sprint_id}/item/{item_id}/comment/{comment_id}/")
    r.raise_for_status()
    return r.json()


# ── Epics ─────────────────────────────────────────────────────────────────────

def list_epics(s, team_id, project_id):
    r = s.get(f"{BASE}/{team_id}/epic/", params={"projectId": project_id})
    r.raise_for_status()
    return r.json().get("epic_details", [])


def create_epic(s, team_id, project_id, name, description=""):
    r = s.post(f"{BASE}/{team_id}/epic/",
               json={"name": name, "description": description, "projectId": project_id})
    r.raise_for_status()
    return r.json().get("epic_details", {})


def delete_epic(s, team_id, epic_id):
    r = s.delete(f"{BASE}/{team_id}/epic/{epic_id}/")
    r.raise_for_status()
    return r.json()


# ── Releases ──────────────────────────────────────────────────────────────────

def list_releases(s, team_id, project_id):
    r = s.get(f"{BASE}/{team_id}/release/", params={"projectId": project_id})
    r.raise_for_status()
    return r.json().get("release_details", [])


def create_release(s, team_id, project_id, name, end_date):
    r = s.post(f"{BASE}/{team_id}/release/",
               json={"name": name, "end_date": end_date, "projectId": project_id})
    r.raise_for_status()
    return r.json().get("release_details", {})


def delete_release(s, team_id, release_id):
    r = s.delete(f"{BASE}/{team_id}/release/{release_id}/")
    r.raise_for_status()
    return r.json()


# ── Reports ───────────────────────────────────────────────────────────────────

def get_burndown(s, team_id, sprint_id):
    r = s.get(f"{BASE}/{team_id}/sprints/{sprint_id}/report/burndown/")
    r.raise_for_status()
    return r.json()


def get_velocity(s, team_id, project_id):
    r = s.get(f"{BASE}/{team_id}/report/velocity/", params={"projectId": project_id})
    r.raise_for_status()
    return r.json()


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    s = get_session()

    # 1. List teams
    print("\n── 1. Teams ────────────────────────────────────────────────────")
    teams = list_teams(s)
    if not teams:
        print("  No teams."); return
    for t in teams:
        print(f"  [{t.get('teamId')}] {t.get('teamName')}")
    team_id = os.getenv("ZOHO_SPRINTS_TEAM_ID") or teams[0]["teamId"]
    print(f"\n  Using team: {team_id}")

    # 2. Team members
    print("\n── 2. Team members ─────────────────────────────────────────────")
    members = list_team_members(s, team_id)
    for m in members[:4]:
        print(f"  {m.get('name',''):30s}  {m.get('emailId','')}")

    # 3. List projects
    print("\n── 3. Projects ─────────────────────────────────────────────────")
    projects = list_projects(s, team_id)
    for p in projects[:3]:
        print(f"  [{p.get('projectId')}] {p.get('name')}")

    # 4. Create project
    print("\n── 4. Create project ───────────────────────────────────────────")
    proj = create_project(s, team_id, "API Tutorial Project")
    project_id = proj.get("projectId")
    print(f"  Created: {proj.get('name')}  ID: {project_id}")

    # 5. Create sprint
    print("\n── 5. Create sprint ────────────────────────────────────────────")
    today = date.today()
    sprint = create_sprint(s, team_id, "Sprint 1", project_id,
                           today.strftime("%m-%d-%Y"),
                           (today + timedelta(days=14)).strftime("%m-%d-%Y"))
    sprint_id = sprint.get("sprintId") or sprint.get("id")
    print(f"  Sprint: {sprint.get('name')}  ID: {sprint_id}")

    # 6. Create work items
    print("\n── 6. Create work items ────────────────────────────────────────")
    item_ids = []
    for name, itype, prio in [
        ("Design API schema", "Story", "High"),
        ("Implement endpoints", "Task", "High"),
        ("Fix null pointer bug", "Bug", "Critical"),
        ("Write unit tests", "Task", "Medium"),
    ]:
        item = create_item(s, team_id, sprint_id, name, itype, prio)
        iid = item.get("itemId") or item.get("id")
        item_ids.append(iid)
        print(f"  [{itype:5s}|{prio:8s}] {item.get('name')}  ID: {iid}")

    item_id = item_ids[0] if item_ids else None

    # 7. Update item
    if item_id:
        print("\n── 7. Update item status ───────────────────────────────────────")
        updated = update_item(s, team_id, sprint_id, item_id, statusId="In Progress")
        print(f"  Updated status: {updated.get('statusName','OK')}")

    # 8. Add comment
    if item_id:
        print("\n── 8. Add comment ──────────────────────────────────────────────")
        comment = add_comment(s, team_id, sprint_id, item_id, "Working on this item.")
        comment_id = comment.get("commentId") or comment.get("id")
        print(f"  Comment ID: {comment_id}")

    # 9. List comments
    if item_id:
        print("\n── 9. List comments ────────────────────────────────────────────")
        comments = list_comments(s, team_id, sprint_id, item_id)
        print(f"  {len(comments)} comment(s)")

    # 10. Backlog item
    print("\n── 10. Create backlog item ─────────────────────────────────────")
    backlog_item = create_backlog_item(s, team_id, project_id,
                                       "Future feature: analytics dashboard")
    backlog_id = backlog_item.get("itemId") or backlog_item.get("id")
    print(f"  Backlog item: {backlog_item.get('name')}  ID: {backlog_id}")

    print("\n── 11. List backlog ────────────────────────────────────────────")
    backlog = list_backlog_items(s, team_id, project_id)
    print(f"  {len(backlog)} item(s) in backlog")

    # 11. Epic
    print("\n── 12. Create epic ─────────────────────────────────────────────")
    epic = create_epic(s, team_id, project_id, "User Authentication Epic")
    epic_id = epic.get("epicId") or epic.get("id")
    print(f"  Epic: {epic.get('name')}  ID: {epic_id}")

    print("\n── 13. List epics ──────────────────────────────────────────────")
    epics = list_epics(s, team_id, project_id)
    for e in epics:
        print(f"  {e.get('name')}")

    # 12. Release
    print("\n── 14. Create release ──────────────────────────────────────────")
    release = create_release(s, team_id, project_id, "v1.0",
                              (today + timedelta(days=30)).strftime("%m-%d-%Y"))
    release_id = release.get("releaseId") or release.get("id")
    print(f"  Release: {release.get('name')}  ID: {release_id}")

    print("\n── 15. List releases ───────────────────────────────────────────")
    releases = list_releases(s, team_id, project_id)
    for rel in releases:
        print(f"  {rel.get('name')}")

    # 13. Reports
    print("\n── 16. Burndown report ─────────────────────────────────────────")
    try:
        bd = get_burndown(s, team_id, sprint_id)
        print(f"  Burndown data keys: {list(bd.keys())}")
    except Exception as e:
        print(f"  {e}")

    print("\n── 17. Velocity report ─────────────────────────────────────────")
    try:
        vel = get_velocity(s, team_id, project_id)
        print(f"  Velocity data keys: {list(vel.keys())}")
    except Exception as e:
        print(f"  {e}")

    # Cleanup
    print("\n── Cleanup ─────────────────────────────────────────────────────")
    for item_id in item_ids:
        try:
            delete_item(s, team_id, sprint_id, item_id)
        except Exception:
            pass
    for label, fn, args in [
        ("epic", delete_epic, (team_id, epic_id)),
        ("release", delete_release, (team_id, release_id)),
        ("sprint", delete_sprint, (team_id, sprint_id)),
        ("project", delete_project, (team_id, project_id)),
    ]:
        if all(args):
            try:
                fn(s, *args)
                print(f"  Deleted {label}")
            except Exception as e:
                print(f"  Could not delete {label}: {e}")

    print("\n  Done — Sprints sample complete.")


if __name__ == "__main__":
    main()
