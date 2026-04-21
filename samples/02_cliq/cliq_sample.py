"""
Zoho Cliq API — comprehensive sample
Scopes needed:
  ZohoCliq.Channels.READ
  ZohoCliq.Channels.CREATE
  ZohoCliq.Teams.READ
  ZohoCliq.Teams.CREATE
  ZohoCliq.Users.READ
  ZohoCliq.Departments.READ
  ZohoCliq.Reminders.ALL
  ZohoCliq.Events.ALL
  ZohoCliq.Webhooks.CREATE
"""

import os
import sys
from pathlib import Path
from datetime import datetime, timedelta

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from dotenv import load_dotenv
from zoho_auth import get_session

load_dotenv()

BASE = "https://cliq.zoho.com/api/v2"


# ── Users ─────────────────────────────────────────────────────────────────────

def list_users(s, limit=10, offset=0):
    r = s.get(f"{BASE}/users", params={"limit": limit, "offset": offset})
    r.raise_for_status()
    return r.json().get("data", [])


def get_user(s, user_id):
    r = s.get(f"{BASE}/users/{user_id}")
    r.raise_for_status()
    return r.json()


def get_user_status(s):
    r = s.get(f"{BASE}/statuses/current")
    r.raise_for_status()
    return r.json()


def list_statuses(s):
    r = s.get(f"{BASE}/statuses")
    r.raise_for_status()
    return r.json().get("data", [])


# ── Departments ───────────────────────────────────────────────────────────────

def list_departments(s, limit=20):
    r = s.get(f"{BASE}/departments", params={"limit": limit})
    r.raise_for_status()
    return r.json().get("data", [])


def get_department(s, dept_id):
    r = s.get(f"{BASE}/departments/{dept_id}")
    r.raise_for_status()
    return r.json()


def get_department_members(s, dept_id):
    r = s.get(f"{BASE}/departments/{dept_id}/members")
    r.raise_for_status()
    return r.json().get("data", [])


def create_department(s, name, description=""):
    r = s.post(f"{BASE}/departments", json={"name": name, "description": description})
    r.raise_for_status()
    return r.json()


def delete_department(s, dept_id):
    r = s.delete(f"{BASE}/departments/{dept_id}")
    r.raise_for_status()
    return r.json()


# ── Teams ─────────────────────────────────────────────────────────────────────

def list_teams(s, limit=20):
    r = s.get(f"{BASE}/teams", params={"limit": limit})
    r.raise_for_status()
    return r.json().get("data", [])


def get_team(s, team_id):
    r = s.get(f"{BASE}/teams/{team_id}")
    r.raise_for_status()
    return r.json()


def get_team_members(s, team_id):
    r = s.get(f"{BASE}/teams/{team_id}/members")
    r.raise_for_status()
    return r.json().get("data", [])


def create_team(s, name, description=""):
    r = s.post(f"{BASE}/teams", json={"name": name, "description": description})
    r.raise_for_status()
    return r.json()


def delete_team(s, team_id):
    r = s.delete(f"{BASE}/teams/{team_id}")
    r.raise_for_status()
    return r.json()


# ── Channels ──────────────────────────────────────────────────────────────────

def list_channels(s, limit=20):
    r = s.get(f"{BASE}/channels", params={"limit": limit})
    r.raise_for_status()
    return r.json().get("data", [])


def get_channel(s, channel_id):
    r = s.get(f"{BASE}/channels/{channel_id}")
    r.raise_for_status()
    return r.json()


def get_channel_members(s, channel_id):
    r = s.get(f"{BASE}/channels/{channel_id}/members")
    r.raise_for_status()
    return r.json().get("data", [])


def create_channel(s, name, description="", private=False):
    r = s.post(f"{BASE}/channels",
               json={"name": name, "description": description, "private": private})
    r.raise_for_status()
    return r.json()


def update_channel(s, channel_id, name=None, description=None):
    payload = {}
    if name: payload["name"] = name
    if description: payload["description"] = description
    r = s.put(f"{BASE}/channels/{channel_id}", json=payload)
    r.raise_for_status()
    return r.json()


def delete_channel(s, channel_id):
    r = s.delete(f"{BASE}/channels/{channel_id}")
    r.raise_for_status()
    return r.json()


def join_channel(s, channel_id):
    r = s.post(f"{BASE}/channels/{channel_id}/join")
    r.raise_for_status()
    return r.json()


def leave_channel(s, channel_id):
    r = s.post(f"{BASE}/channels/{channel_id}/leave")
    r.raise_for_status()
    return r.json()


def archive_channel(s, channel_id):
    r = s.post(f"{BASE}/channels/{channel_id}/archive")
    r.raise_for_status()
    return r.json()


# ── Messages ─────────────────────────────────────────────────────────────────

def send_channel_message(s, channel_unique_name, text):
    r = s.post(f"{BASE}/channels/{channel_unique_name}/message", json={"text": text})
    r.raise_for_status()
    return r.json()


def send_channel_card(s, channel_unique_name, title, body_text, buttons=None):
    """Send a rich interactive card to a channel."""
    slide = {"type": "text", "title": title, "data": [{"text": body_text}]}
    payload = {"text": title, "slides": [slide]}
    if buttons:
        payload["buttons"] = buttons
    r = s.post(f"{BASE}/channels/{channel_unique_name}/message", json=payload)
    r.raise_for_status()
    return r.json()


def send_user_message(s, user_id, text):
    r = s.post(f"{BASE}/users/{user_id}/messages", json={"text": text})
    r.raise_for_status()
    return r.json()


def get_message(s, message_id):
    r = s.get(f"{BASE}/messages/{message_id}")
    r.raise_for_status()
    return r.json()


def add_reaction(s, message_id, emoji):
    r = s.post(f"{BASE}/messages/{message_id}/reactions", json={"reaction": emoji})
    r.raise_for_status()
    return r.json()


def delete_reaction(s, message_id, emoji):
    r = s.delete(f"{BASE}/messages/{message_id}/reactions/{emoji}")
    r.raise_for_status()
    return r.json()


def reply_in_thread(s, message_id, text):
    r = s.post(f"{BASE}/messages/{message_id}/threads", json={"text": text})
    r.raise_for_status()
    return r.json()


# ── Reminders ────────────────────────────────────────────────────────────────

def list_reminders(s, status="active", limit=10):
    r = s.get(f"{BASE}/reminders", params={"status": status, "limit": limit})
    r.raise_for_status()
    return r.json().get("data", [])


def create_reminder(s, title, description="", due_date=None, priority="NORMAL"):
    payload = {"title": title, "description": description, "priority": priority}
    if due_date:
        payload["dueDate"] = due_date  # epoch ms
    r = s.post(f"{BASE}/reminders", json=payload)
    r.raise_for_status()
    return r.json()


def complete_reminder(s, reminder_id):
    r = s.post(f"{BASE}/reminders/{reminder_id}/complete")
    r.raise_for_status()
    return r.json()


def delete_reminder(s, reminder_id):
    r = s.delete(f"{BASE}/reminders/{reminder_id}")
    r.raise_for_status()
    return r.json()


# ── Events (Calendar) ────────────────────────────────────────────────────────

def list_events(s, limit=10):
    r = s.get(f"{BASE}/events", params={"limit": limit})
    r.raise_for_status()
    return r.json().get("data", [])


def create_event(s, title, start_time_ms, end_time_ms, description="", attendees=None):
    payload = {
        "title": title,
        "startTime": start_time_ms,
        "endTime": end_time_ms,
        "description": description,
    }
    if attendees:
        payload["attendees"] = attendees
    r = s.post(f"{BASE}/events", json=payload)
    r.raise_for_status()
    return r.json()


def delete_event(s, event_id):
    r = s.delete(f"{BASE}/events/{event_id}")
    r.raise_for_status()
    return r.json()


# ── Call history ─────────────────────────────────────────────────────────────

def get_call_history(s, limit=5):
    r = s.get(f"{BASE}/calls/history", params={"limit": limit})
    r.raise_for_status()
    return r.json().get("data", [])


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    s = get_session()
    channel = os.getenv("ZOHO_CLIQ_CHANNEL_UNIQUE_NAME", "general")

    # 1. Current user status
    print("\n── 1. Current user status ──────────────────────────────────────")
    try:
        status = get_user_status(s)
        print(f"  Status: {status.get('status_text', 'N/A')}")
    except Exception as e:
        print(f"  {e}")

    # 2. Available statuses
    print("\n── 2. Available statuses ───────────────────────────────────────")
    statuses = list_statuses(s)
    for st in statuses[:5]:
        print(f"  [{st.get('id')}] {st.get('status_text')}")

    # 3. List users
    print("\n── 3. Users (first 5) ──────────────────────────────────────────")
    users = list_users(s, limit=5)
    for u in users:
        print(f"  {u.get('name'):30s}  {u.get('email','')}")

    # 4. List departments
    print("\n── 4. Departments ──────────────────────────────────────────────")
    depts = list_departments(s)
    for d in depts[:5]:
        print(f"  [{d.get('id')}] {d.get('name')}")

    # 5. Create department
    print("\n── 5. Create department ────────────────────────────────────────")
    dept = create_department(s, "API Samples Dept", "Created by tutorial")
    dept_id = dept.get("id")
    print(f"  Created: {dept.get('name')}  ID: {dept_id}")

    # 6. List teams
    print("\n── 6. Teams ────────────────────────────────────────────────────")
    teams = list_teams(s)
    for t in teams[:5]:
        print(f"  [{t.get('id')}] {t.get('name')}")

    # 7. Create team
    print("\n── 7. Create team ──────────────────────────────────────────────")
    team = create_team(s, "API Tutorial Team", "Created by tutorial")
    team_id = team.get("id")
    print(f"  Created: {team.get('name')}  ID: {team_id}")

    # 8. List channels
    print("\n── 8. Channels ─────────────────────────────────────────────────")
    channels = list_channels(s)
    for c in channels[:5]:
        print(f"  {c.get('unique_name',''):30s}  {c.get('name','')}")

    # 9. Create channel
    print("\n── 9. Create channel ───────────────────────────────────────────")
    ch = create_channel(s, "api-tutorial-ch", description="Tutorial channel", private=False)
    ch_id = ch.get("id")
    ch_name = ch.get("unique_name", "api-tutorial-ch")
    print(f"  Created: {ch.get('name')}  unique_name: {ch_name}")

    # 10. Send text message
    print(f"\n── 10. Send text message to #{channel} ─────────────────────────")
    msg = send_channel_message(s, channel, "Hello from the comprehensive Zoho Cliq sample!")
    print(f"  Message ID: {msg.get('id')}")

    # 11. Send rich card
    print(f"\n── 11. Send card message to #{channel} ──────────────────────────")
    card = send_channel_card(
        s, channel,
        title="API Tutorial — Status",
        body_text="All 9 Zoho product samples are running successfully.",
        buttons=[{"label": "View Docs", "action": {"type": "open_url", "data": {"web": "https://cliq.zoho.com"}}}]
    )
    print(f"  Card message: {card}")

    # 12. Create reminder
    print("\n── 12. Create reminder ─────────────────────────────────────────")
    import time
    due_ms = int((datetime.now() + timedelta(hours=1)).timestamp() * 1000)
    reminder = create_reminder(s, "Review API samples", due_date=due_ms, priority="HIGH")
    reminder_id = reminder.get("id")
    print(f"  Created: {reminder.get('title')}  ID: {reminder_id}")

    # 13. List reminders
    print("\n── 13. List reminders ──────────────────────────────────────────")
    reminders = list_reminders(s)
    for r in reminders[:4]:
        print(f"  [{r.get('status')}] {r.get('title')}")

    # 14. Complete reminder
    if reminder_id:
        print("\n── 14. Complete reminder ───────────────────────────────────────")
        try:
            complete_reminder(s, reminder_id)
            print(f"  Completed reminder {reminder_id}")
        except Exception as e:
            print(f"  {e}")

    # 15. Create event
    print("\n── 15. Create calendar event ───────────────────────────────────")
    now_ms = int(datetime.now().timestamp() * 1000)
    later_ms = int((datetime.now() + timedelta(hours=1)).timestamp() * 1000)
    event = create_event(s, "API Tutorial Review", now_ms, later_ms,
                         description="Reviewing Zoho API samples")
    event_id = event.get("id")
    print(f"  Created event: {event.get('title')}  ID: {event_id}")

    # 16. List events
    print("\n── 16. Calendar events ─────────────────────────────────────────")
    events = list_events(s, limit=5)
    for ev in events:
        print(f"  {ev.get('title','')} — {ev.get('startTime','')}")

    # 17. Call history
    print("\n── 17. Call history ────────────────────────────────────────────")
    try:
        calls = get_call_history(s)
        print(f"  {len(calls)} call(s) in history")
    except Exception as e:
        print(f"  {e}")

    # 18. Update channel
    print("\n── 18. Update channel ──────────────────────────────────────────")
    if ch_id:
        try:
            update_channel(s, ch_id, description="Updated description")
            print("  Channel description updated.")
        except Exception as e:
            print(f"  {e}")

    # 19. Cleanup: delete created channel, team, department
    print("\n── 19. Cleanup ─────────────────────────────────────────────────")
    for label, fn, eid in [
        ("event", delete_event, event_id),
        ("channel", delete_channel, ch_id),
        ("team", delete_team, team_id),
        ("department", delete_department, dept_id),
    ]:
        if eid:
            try:
                fn(s, eid)
                print(f"  Deleted {label} {eid}")
            except Exception as e:
                print(f"  Could not delete {label}: {e}")

    print("\n  Done — Cliq sample complete.")


if __name__ == "__main__":
    main()
