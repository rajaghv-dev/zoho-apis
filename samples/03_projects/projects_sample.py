"""
Zoho Projects API — comprehensive sample
Scopes needed:
  ZohoProjects.portals.READ
  ZohoProjects.projects.ALL
  ZohoProjects.tasks.ALL
  ZohoProjects.tasklists.ALL
  ZohoProjects.milestones.ALL
  ZohoProjects.bugs.ALL
  ZohoProjects.timesheets.ALL
  ZohoProjects.forums.ALL
  ZohoProjects.events.ALL
  ZohoProjects.users.READ
  ZohoProjects.tags.ALL
  ZohoProjects.search.READ
"""

import os
import sys
from pathlib import Path
from datetime import date, timedelta

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from dotenv import load_dotenv
from zoho_auth import get_session

load_dotenv()

BASE = "https://projectsapi.zoho.com/restapi"


# ── Portals ───────────────────────────────────────────────────────────────────

def list_portals(s):
    r = s.get(f"{BASE}/portal/")
    r.raise_for_status()
    return r.json().get("login_workbook", [])


# ── Projects ──────────────────────────────────────────────────────────────────

def list_projects(s, portal_id, status="active"):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/", params={"status": status})
    r.raise_for_status()
    return r.json().get("projects", [])


def get_project(s, portal_id, project_id):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/")
    r.raise_for_status()
    return r.json().get("projects", [{}])[0]


def create_project(s, portal_id, name, description="", start_date=None, end_date=None):
    payload = {"name": name, "description": description}
    if start_date: payload["start_date"] = start_date
    if end_date:   payload["end_date"] = end_date
    r = s.post(f"{BASE}/portal/{portal_id}/projects/", json=payload)
    r.raise_for_status()
    return r.json().get("projects", [{}])[0]


def update_project(s, portal_id, project_id, **fields):
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/", json=fields)
    r.raise_for_status()
    return r.json().get("projects", [{}])[0]


def delete_project(s, portal_id, project_id):
    r = s.delete(f"{BASE}/portal/{portal_id}/projects/{project_id}/")
    r.raise_for_status()
    return r.json()


def list_project_users(s, portal_id, project_id):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/users/")
    r.raise_for_status()
    return r.json().get("users", [])


# ── Tasklists ─────────────────────────────────────────────────────────────────

def list_tasklists(s, portal_id, project_id):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasklists/")
    r.raise_for_status()
    return r.json().get("tasklists", [])


def create_tasklist(s, portal_id, project_id, name, flag="internal"):
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasklists/",
               json={"name": name, "flag": flag})
    r.raise_for_status()
    return r.json().get("tasklists", [{}])[0]


def delete_tasklist(s, portal_id, project_id, tasklist_id):
    r = s.delete(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasklists/{tasklist_id}/")
    r.raise_for_status()
    return r.json()


# ── Tasks ─────────────────────────────────────────────────────────────────────

def list_tasks(s, portal_id, project_id, status="open"):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/",
              params={"status": status})
    r.raise_for_status()
    return r.json().get("tasks", [])


def get_task(s, portal_id, project_id, task_id):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/{task_id}/")
    r.raise_for_status()
    return r.json().get("tasks", [{}])[0]


def create_task(s, portal_id, project_id, name, priority="Medium",
                tasklist_id=None, start_date=None, end_date=None, description=""):
    payload = {"name": name, "priority": priority, "description": description}
    if tasklist_id: payload["tasklist_id"] = tasklist_id
    if start_date:  payload["start_date"] = start_date
    if end_date:    payload["end_date"] = end_date
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/", json=payload)
    r.raise_for_status()
    return r.json().get("tasks", [{}])[0]


def update_task(s, portal_id, project_id, task_id, **fields):
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/{task_id}/",
               json=fields)
    r.raise_for_status()
    return r.json().get("tasks", [{}])[0]


def delete_task(s, portal_id, project_id, task_id):
    r = s.delete(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/{task_id}/")
    r.raise_for_status()
    return r.json()


# ── Subtasks ──────────────────────────────────────────────────────────────────

def list_subtasks(s, portal_id, project_id, task_id):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/{task_id}/subtasks/")
    r.raise_for_status()
    return r.json().get("tasks", [])


def create_subtask(s, portal_id, project_id, task_id, name, priority="Medium"):
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/{task_id}/subtasks/",
               json={"name": name, "priority": priority})
    r.raise_for_status()
    return r.json().get("tasks", [{}])[0]


# ── Task Comments ─────────────────────────────────────────────────────────────

def list_task_comments(s, portal_id, project_id, task_id):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/{task_id}/comments/")
    r.raise_for_status()
    return r.json().get("comments", [])


def add_task_comment(s, portal_id, project_id, task_id, content):
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/{task_id}/comments/",
               json={"content": content})
    r.raise_for_status()
    return r.json().get("comments", [{}])[0]


def delete_task_comment(s, portal_id, project_id, task_id, comment_id):
    r = s.delete(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/{task_id}/comments/{comment_id}/")
    r.raise_for_status()
    return r.json()


# ── Milestones ────────────────────────────────────────────────────────────────

def list_milestones(s, portal_id, project_id, status="open"):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/milestones/",
              params={"status": status})
    r.raise_for_status()
    return r.json().get("milestones", [])


def create_milestone(s, portal_id, project_id, name, end_date, flag="internal"):
    start = date.today().strftime("%m-%d-%Y")
    payload = {"name": name, "start_date": start, "end_date": end_date,
               "owner": "current", "flag": flag}
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/milestones/", json=payload)
    r.raise_for_status()
    return r.json().get("milestones", [{}])[0]


def update_milestone_status(s, portal_id, project_id, milestone_id, completed=True):
    status = 2 if completed else 1
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/milestones/{milestone_id}/status/",
               json={"status": status})
    r.raise_for_status()
    return r.json()


def delete_milestone(s, portal_id, project_id, milestone_id):
    r = s.delete(f"{BASE}/portal/{portal_id}/projects/{project_id}/milestones/{milestone_id}/")
    r.raise_for_status()
    return r.json()


# ── Bugs / Issues ─────────────────────────────────────────────────────────────

def list_bugs(s, portal_id, project_id, status="open"):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/bugs/",
              params={"statustype": status})
    r.raise_for_status()
    return r.json().get("bugs", [])


def get_bug(s, portal_id, project_id, bug_id):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/bugs/{bug_id}/")
    r.raise_for_status()
    return r.json().get("bugs", [{}])[0]


def create_bug(s, portal_id, project_id, title, description="", severity="Minor"):
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/bugs/",
               json={"title": title, "description": description, "severity": severity})
    r.raise_for_status()
    return r.json().get("bugs", [{}])[0]


def add_bug_comment(s, portal_id, project_id, bug_id, content):
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/bugs/{bug_id}/comments/",
               json={"content": content})
    r.raise_for_status()
    return r.json().get("comments", [{}])[0]


def delete_bug(s, portal_id, project_id, bug_id):
    r = s.delete(f"{BASE}/portal/{portal_id}/projects/{project_id}/bugs/{bug_id}/")
    r.raise_for_status()
    return r.json()


# ── Timesheets ────────────────────────────────────────────────────────────────

def log_time(s, portal_id, project_id, task_id, hours, log_date=None, bill_status="Billable"):
    d = log_date or date.today().strftime("%m-%d-%Y")
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/{task_id}/logs/",
               json={"date": d, "bill_status": bill_status, "hours": str(hours), "notes": "API sample"})
    r.raise_for_status()
    return r.json().get("timelogs", {})


def list_time_logs(s, portal_id, project_id, task_id):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/tasks/{task_id}/logs/")
    r.raise_for_status()
    return r.json().get("timelogs", {}).get("tasklogs", [])


# ── Forums ────────────────────────────────────────────────────────────────────

def list_forums(s, portal_id, project_id):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/forums/")
    r.raise_for_status()
    return r.json().get("forums", [])


def create_forum(s, portal_id, project_id, name, content, category_id=None):
    payload = {"name": name, "content": content, "notify_all_users": False, "disablecomments": False}
    if category_id: payload["category_id"] = category_id
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/forums/", json=payload)
    r.raise_for_status()
    return r.json().get("forums", [{}])[0]


def add_forum_comment(s, portal_id, project_id, forum_id, content):
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/forums/{forum_id}/comments/",
               json={"content": content})
    r.raise_for_status()
    return r.json().get("comments", [{}])[0]


def delete_forum(s, portal_id, project_id, forum_id):
    r = s.delete(f"{BASE}/portal/{portal_id}/projects/{project_id}/forums/{forum_id}/")
    r.raise_for_status()
    return r.json()


# ── Events ────────────────────────────────────────────────────────────────────

def list_events(s, portal_id, project_id):
    r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/events/",
              params={"status": "open"})
    r.raise_for_status()
    return r.json().get("events", [])


def create_event(s, portal_id, project_id, title, event_date):
    r = s.post(f"{BASE}/portal/{portal_id}/projects/{project_id}/events/",
               json={"title": title, "date": event_date, "hour": "10",
                     "minutes": "00", "ampm": "am", "duration_hour": "1",
                     "duration_mins": "0", "repeat": "none"})
    r.raise_for_status()
    return r.json().get("events", [{}])[0]


def delete_event(s, portal_id, project_id, event_id):
    r = s.delete(f"{BASE}/portal/{portal_id}/projects/{project_id}/events/{event_id}/")
    r.raise_for_status()
    return r.json()


# ── Tags ──────────────────────────────────────────────────────────────────────

def list_tags(s, portal_id):
    r = s.get(f"https://projectsapi.zoho.com/api/v3/portal/{portal_id}/tags")
    r.raise_for_status()
    return r.json().get("tags", [])


def create_tag(s, portal_id, name, color_class="blue"):
    r = s.post(f"https://projectsapi.zoho.com/api/v3/portal/{portal_id}/tags",
               json={"tags": [{"name": name, "color_class": color_class}]})
    r.raise_for_status()
    return r.json().get("tags", [{}])[0]


# ── Search ────────────────────────────────────────────────────────────────────

def search(s, portal_id, term, project_id=None):
    if project_id:
        r = s.get(f"{BASE}/portal/{portal_id}/projects/{project_id}/search",
                  params={"search_term": term, "range": 20})
    else:
        r = s.get(f"{BASE}/portal/{portal_id}/search",
                  params={"search_term": term, "range": 20})
    r.raise_for_status()
    return r.json()


# ── Portal users ──────────────────────────────────────────────────────────────

def list_portal_users(s, portal_id):
    r = s.get(f"{BASE}/portal/{portal_id}/users/", params={"user_type": "active"})
    r.raise_for_status()
    return r.json().get("users", [])


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    s = get_session()

    # 1. Portals
    print("\n── 1. Portals ──────────────────────────────────────────────────")
    portals = list_portals(s)
    if not portals:
        print("  No portals."); return
    for p in portals:
        print(f"  [{p.get('id')}] {p.get('name')}")
    pid = os.getenv("ZOHO_PROJECTS_PORTAL_ID") or portals[0]["id"]
    print(f"\n  Using portal: {pid}")

    # 2. List projects
    print("\n── 2. Projects ─────────────────────────────────────────────────")
    projects = list_projects(s, pid)
    for p in projects[:3]:
        print(f"  [{p.get('id_string')}] {p.get('name')}  status: {p.get('status',{}).get('name')}")

    # 3. Create project
    print("\n── 3. Create project ───────────────────────────────────────────")
    today = date.today()
    proj = create_project(s, pid, "API Tutorial Project",
                          description="Comprehensive API sample.",
                          start_date=today.strftime("%m-%d-%Y"),
                          end_date=(today + timedelta(days=30)).strftime("%m-%d-%Y"))
    proj_id = proj.get("id_string") or str(proj.get("id", ""))
    print(f"  Created: {proj.get('name')}  ID: {proj_id}")

    # 4. Create tasklist
    print("\n── 4. Create tasklist ──────────────────────────────────────────")
    tl = create_tasklist(s, pid, proj_id, "Sprint 1 Backlog")
    tl_id = tl.get("id_string") or str(tl.get("id", ""))
    print(f"  Tasklist: {tl.get('name')}  ID: {tl_id}")

    # 5. Create tasks
    print("\n── 5. Create tasks ─────────────────────────────────────────────")
    task_ids = []
    for name, priority in [("Set up repo", "High"), ("Write tests", "Medium"), ("Deploy", "Low")]:
        t = create_task(s, pid, proj_id, name, priority=priority, tasklist_id=tl_id,
                        start_date=today.strftime("%m-%d-%Y"),
                        end_date=(today + timedelta(days=7)).strftime("%m-%d-%Y"))
        tid = t.get("id_string") or str(t.get("id", ""))
        task_ids.append(tid)
        print(f"  [{priority:6s}] {t.get('name')}  ID: {tid}")

    task_id = task_ids[0] if task_ids else None

    # 6. Subtask
    if task_id:
        print("\n── 6. Create subtask ───────────────────────────────────────────")
        sub = create_subtask(s, pid, proj_id, task_id, "Review PR", priority="High")
        print(f"  Subtask: {sub.get('name')}  ID: {sub.get('id_string') or sub.get('id')}")

    # 7. Task comment
    if task_id:
        print("\n── 7. Add task comment ─────────────────────────────────────────")
        comment = add_task_comment(s, pid, proj_id, task_id, "Starting work on this task.")
        comment_id = comment.get("id")
        print(f"  Comment ID: {comment_id}  Content: {comment.get('content','')[:60]}")

    # 8. List task comments
    if task_id:
        print("\n── 8. Task comments ────────────────────────────────────────────")
        comments = list_task_comments(s, pid, proj_id, task_id)
        print(f"  {len(comments)} comment(s)")

    # 9. Log time
    if task_id:
        print("\n── 9. Log time ─────────────────────────────────────────────────")
        log = log_time(s, pid, proj_id, task_id, hours=2, bill_status="Billable")
        print(f"  Logged 2h: {log}")

    # 10. Milestones
    print("\n── 10. Create milestone ────────────────────────────────────────")
    ms = create_milestone(s, pid, proj_id, "v1.0 Release",
                          (today + timedelta(days=14)).strftime("%m-%d-%Y"))
    ms_id = ms.get("id_string") or str(ms.get("id", ""))
    print(f"  Milestone: {ms.get('name')}  ID: {ms_id}")

    print("\n── 11. List milestones ─────────────────────────────────────────")
    milestones = list_milestones(s, pid, proj_id)
    for m in milestones:
        print(f"  {m.get('name'):40s}  due: {m.get('end_date')}")

    # 11. Bugs
    print("\n── 12. Create bug ──────────────────────────────────────────────")
    bug = create_bug(s, pid, proj_id, "API response truncated", "Happens under load.", severity="Major")
    bug_id = bug.get("id_string") or str(bug.get("id", ""))
    print(f"  Bug: {bug.get('title')}  ID: {bug_id}")

    print("\n── 13. Add bug comment ─────────────────────────────────────────")
    if bug_id:
        bc = add_bug_comment(s, pid, proj_id, bug_id, "Investigating root cause.")
        print(f"  Comment ID: {bc.get('id')}")

    print("\n── 14. List bugs ───────────────────────────────────────────────")
    bugs = list_bugs(s, pid, proj_id)
    for b in bugs[:3]:
        print(f"  [{b.get('severity',{}).get('type','?')}] {b.get('title','')}")

    # 12. Forum
    print("\n── 15. Create forum post ───────────────────────────────────────")
    forum = create_forum(s, pid, proj_id, "API kickoff discussion",
                         "All team members please review the API integration tasks.")
    forum_id = forum.get("id")
    print(f"  Forum: {forum.get('name')}  ID: {forum_id}")

    if forum_id:
        fc = add_forum_comment(s, pid, proj_id, forum_id, "Looks good, let's proceed!")
        print(f"  Forum comment ID: {fc.get('id')}")

    # 13. Event
    print("\n── 16. Create event ────────────────────────────────────────────")
    ev = create_event(s, pid, proj_id, "Project kickoff",
                      (today + timedelta(days=1)).strftime("%m-%d-%Y"))
    ev_id = ev.get("id")
    print(f"  Event: {ev.get('title')}  ID: {ev_id}")

    # 14. Tags
    print("\n── 17. Create tag ──────────────────────────────────────────────")
    try:
        tag = create_tag(s, pid, "api-sample")
        print(f"  Tag: {tag.get('name')}  ID: {tag.get('id')}")
    except Exception as e:
        print(f"  {e}")

    # 15. Search
    print("\n── 18. Search portal ───────────────────────────────────────────")
    try:
        results = search(s, pid, "API", project_id=proj_id)
        print(f"  Results: {results}")
    except Exception as e:
        print(f"  {e}")

    # 16. Portal users
    print("\n── 19. Portal users ────────────────────────────────────────────")
    users = list_portal_users(s, pid)
    for u in users[:4]:
        print(f"  {u.get('name',''):30s}  role: {u.get('role','?')}")

    # 17. Project users
    print("\n── 20. Project users ───────────────────────────────────────────")
    pusers = list_project_users(s, pid, proj_id)
    print(f"  {len(pusers)} user(s) in project")

    # Cleanup
    print("\n── Cleanup ─────────────────────────────────────────────────────")
    for label, fn, eid in [
        ("event", delete_event, (pid, proj_id, ev_id)),
        ("forum", delete_forum, (pid, proj_id, forum_id)),
        ("bug", delete_bug, (pid, proj_id, bug_id)),
        ("milestone", delete_milestone, (pid, proj_id, ms_id)),
    ]:
        if all(eid):
            try:
                fn(s, *eid)
                print(f"  Deleted {label}")
            except Exception as e:
                print(f"  Could not delete {label}: {e}")

    print("\n  Deleting test tasks and project...")
    for tid in task_ids:
        try:
            delete_task(s, pid, proj_id, tid)
        except Exception:
            pass
    try:
        delete_project(s, pid, proj_id)
        print(f"  Project {proj_id} deleted.")
    except Exception as e:
        print(f"  {e}")

    print("\n  Done — Projects sample complete.")


if __name__ == "__main__":
    main()
