"""
Zoho Connect API — comprehensive sample
Scopes needed:
  zohopulse.networklist.READ
  zohopulse.feedList.ALL
  zohopulse.blogs.ALL
  zohopulse.tasks.ALL
  zohopulse.events.ALL
  zohopulse.grouplist.ALL
  zohopulse.userDetail.READ
"""

import os
import sys
from pathlib import Path
from datetime import datetime, timedelta

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from dotenv import load_dotenv
from zoho_auth import get_session

load_dotenv()

BASE = "https://connect.zoho.com/pulse/api"


# ── Networks ──────────────────────────────────────────────────────────────────

def list_networks(s):
    r = s.get(f"{BASE}/allScopes")
    r.raise_for_status()
    return r.json().get("scopes", [])


# ── Feeds / Streams ───────────────────────────────────────────────────────────

def create_post(s, scope_id, content, title="", partition_id=None):
    payload = {"scopeID": scope_id, "streamContent": content}
    if title:        payload["streamTitle"] = title
    if partition_id: payload["partitionID"] = partition_id
    r = s.post(f"{BASE}/v2/addStream", json=payload)
    r.raise_for_status()
    return r.json()


def get_my_feeds(s, scope_id, last_viewed_time=0, limit=5):
    r = s.get(f"{BASE}/getLatestStreams",
              params={"scopeID": scope_id, "lastViewedTime": last_viewed_time,
                      "streamLimit": limit})
    r.raise_for_status()
    return r.json().get("streams", [])


def get_feeds_by_id(s, scope_id, stream_ids):
    ids = ",".join(stream_ids) if isinstance(stream_ids, list) else stream_ids
    r = s.get(f"{BASE}/streams",
              params={"scopeID": scope_id, "streamIds": ids})
    r.raise_for_status()
    return r.json().get("streams", [])


def update_post(s, scope_id, stream_id, content):
    r = s.put(f"{BASE}/updateStream",
              json={"scopeID": scope_id, "streamId": stream_id, "streamContent": content})
    r.raise_for_status()
    return r.json()


def delete_post(s, scope_id, stream_id):
    r = s.delete(f"{BASE}/deleteStream",
                 json={"scopeID": scope_id, "streamId": stream_id})
    r.raise_for_status()
    return r.json()


# ── Comments ─────────────────────────────────────────────────────────────────

def add_comment(s, scope_id, stream_id, content, parent_comment_id=None):
    payload = {"scopeID": scope_id, "streamId": stream_id, "commentContent": content}
    if parent_comment_id:
        payload["parentCommentId"] = parent_comment_id
    r = s.post(f"{BASE}/v2/addComment", json=payload)
    r.raise_for_status()
    return r.json()


def get_latest_comments(s, scope_id, partition_id, last_viewed_time=0):
    r = s.get(f"{BASE}/latestPartitionComments",
              params={"scopeID": scope_id, "partitionId": partition_id,
                      "lastViewedTime": last_viewed_time})
    r.raise_for_status()
    return r.json().get("comments", [])


# ── Forums / Blogs ────────────────────────────────────────────────────────────

def get_forums(s, scope_id, limit=5, page_index=0):
    r = s.get(f"{BASE}/recentBlogs",
              params={"scopeID": scope_id, "pageIndex": page_index, "limit": limit})
    r.raise_for_status()
    return r.json().get("blogs", [])


def create_forum_post(s, scope_id, title, content, disable_comments=False, is_published=True):
    r = s.post(f"{BASE}/addBlog",
               json={"scopeID": scope_id, "title": title, "content": content,
                     "disableComments": disable_comments, "isPublished": is_published})
    r.raise_for_status()
    return r.json()


def update_forum_post(s, scope_id, blog_id, title, content):
    r = s.put(f"{BASE}/updateBlog",
              json={"scopeID": scope_id, "blogId": blog_id,
                    "title": title, "content": content, "disableComments": False})
    r.raise_for_status()
    return r.json()


# ── Tasks ─────────────────────────────────────────────────────────────────────

def create_task(s, scope_id, title, description="", priority="2",
                due_year=None, due_month=None, due_day=None):
    payload = {"scopeID": scope_id, "title": title,
               "desc": description, "priority": priority}
    if due_year:  payload["eyear"] = due_year
    if due_month: payload["emonth"] = due_month
    if due_day:   payload["edate"] = due_day
    r = s.post(f"{BASE}/addTask", json=payload)
    r.raise_for_status()
    return r.json()


def update_task(s, scope_id, task_id, title, status="open", priority="2"):
    r = s.post(f"{BASE}/updateTask",
               json={"scopeID": scope_id, "taskId": task_id,
                     "title": title, "status": status, "priority": priority})
    r.raise_for_status()
    return r.json()


def complete_task(s, scope_id, task_id):
    r = s.get(f"{BASE}/completeTask",
              params={"scopeID": scope_id, "taskId": task_id})
    r.raise_for_status()
    return r.json()


def delete_task(s, scope_id, task_id):
    r = s.delete(f"{BASE}/deleteTask",
                 json={"scopeID": scope_id, "taskId": task_id})
    r.raise_for_status()
    return r.json()


# ── Events ────────────────────────────────────────────────────────────────────

def create_event(s, scope_id, title, start_dt: datetime, end_dt: datetime,
                 description="", location=""):
    r = s.post(f"{BASE}/addEvent",
               json={
                   "scopeID": scope_id,
                   "title": title,
                   "desc": description,
                   "location": location,
                   "startYear":  start_dt.year,
                   "startMonth": start_dt.month,
                   "startDate":  start_dt.day,
                   "startHour":  start_dt.hour,
                   "startMin":   start_dt.minute,
                   "endYear":    end_dt.year,
                   "endMonth":   end_dt.month,
                   "endDate":    end_dt.day,
                   "endHour":    end_dt.hour,
                   "endMin":     end_dt.minute,
                   "allDay":     False,
               })
    r.raise_for_status()
    return r.json()


def get_upcoming_events(s, scope_id, limit=5):
    r = s.get(f"{BASE}/upcomingEvents",
              params={"scopeID": scope_id, "limit": limit})
    r.raise_for_status()
    return r.json().get("events", [])


def delete_event(s, scope_id, stream_id):
    r = s.delete(f"{BASE}/deleteEvent",
                 json={"scopeID": scope_id, "streamId": stream_id})
    r.raise_for_status()
    return r.json()


# ── Groups ────────────────────────────────────────────────────────────────────

def get_user_groups(s, scope_id):
    r = s.get(f"{BASE}/userGroups",
              params={"scopeID": scope_id, "isRecentSort": True})
    r.raise_for_status()
    return r.json().get("userGroups", {}).get("groups", [])


def create_group(s, scope_id, name, description="", private=False):
    r = s.post(f"{BASE}/addGroup",
               json={"scopeID": scope_id, "name": name,
                     "desc": description, "isPrivate": private})
    r.raise_for_status()
    return r.json()


def join_group(s, scope_id, partition_id):
    r = s.post(f"{BASE}/joinGroup",
               json={"scopeID": scope_id, "partitionId": partition_id})
    r.raise_for_status()
    return r.json()


def delete_group(s, scope_id, partition_id):
    r = s.delete(f"{BASE}/deletePartition",
                 json={"scopeID": scope_id, "partitionId": partition_id})
    r.raise_for_status()
    return r.json()


# ── Boards ────────────────────────────────────────────────────────────────────

def create_board(s, scope_id, name, description=""):
    r = s.post(f"{BASE}/addBoard",
               json={"scopeID": scope_id, "name": name, "desc": description})
    r.raise_for_status()
    return r.json()


def delete_board(s, scope_id, board_id):
    r = s.delete(f"{BASE}/deleteBoard",
                 json={"scopeID": scope_id, "boardId": board_id})
    r.raise_for_status()
    return r.json()


# ── User activity ─────────────────────────────────────────────────────────────

def get_user_activity(s, scope_id, user_id):
    r = s.get(f"{BASE}/userActivities",
              params={"scopeID": scope_id, "userId": user_id})
    r.raise_for_status()
    return r.json().get("userActivities", {})


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    s = get_session()

    # 1. List networks
    print("\n── 1. Networks ─────────────────────────────────────────────────")
    networks = list_networks(s)
    if not networks:
        print("  No networks."); return
    for n in networks:
        print(f"  [{n.get('id')}] {n.get('name')}")
    scope_id = os.getenv("ZOHO_CONNECT_NETWORK_ID") or networks[0]["id"]
    print(f"\n  Using scope: {scope_id}")

    # 2. Create post
    print("\n── 2. Create post ──────────────────────────────────────────────")
    post = create_post(s, scope_id, "Hello from the comprehensive Zoho Connect sample! #api")
    post_stream_id = post.get("streamId") or post.get("feedId")
    print(f"  Post ID: {post_stream_id}")

    # 3. Update post
    if post_stream_id:
        print("\n── 3. Update post ──────────────────────────────────────────────")
        updated = update_post(s, scope_id, post_stream_id,
                              "Updated: Hello from the comprehensive Zoho Connect sample! #api #updated")
        print(f"  Updated post ID: {updated.get('streamId') or updated.get('feedId')}")

    # 4. Fetch my feeds
    print("\n── 4. My feeds ─────────────────────────────────────────────────")
    feeds = get_my_feeds(s, scope_id, limit=5)
    for f in feeds[:3]:
        content = f.get("streamContent", "")[:80]
        print(f"  [{f.get('streamId')}] {content}")

    # 5. Add comment
    if post_stream_id:
        print("\n── 5. Add comment ──────────────────────────────────────────────")
        comment = add_comment(s, scope_id, post_stream_id, "Great post, thanks!")
        comment_id = comment.get("commentId")
        print(f"  Comment ID: {comment_id}")

        # Reply to comment
        if comment_id:
            reply = add_comment(s, scope_id, post_stream_id,
                                "Agreed!", parent_comment_id=comment_id)
            print(f"  Reply ID: {reply.get('commentId')}")

    # 6. Get forums
    print("\n── 6. Forums ───────────────────────────────────────────────────")
    forums = get_forums(s, scope_id)
    print(f"  {len(forums)} forum post(s)")
    for f in forums[:2]:
        print(f"  [{f.get('blogId')}] {f.get('title','')[:60]}")

    # 7. Create forum post
    print("\n── 7. Create forum post ────────────────────────────────────────")
    blog = create_forum_post(s, scope_id,
                             title="API Integration Guide",
                             content="This post describes how to use Zoho Connect API effectively.")
    blog_id = blog.get("blogId")
    print(f"  Blog ID: {blog_id}  Title: {blog.get('title','')[:60]}")

    # 8. Update forum post
    if blog_id:
        print("\n── 8. Update forum post ────────────────────────────────────────")
        update_forum_post(s, scope_id, blog_id,
                          "API Integration Guide (v2)",
                          "Updated content with new examples.")
        print(f"  Updated blog {blog_id}")

    # 9. Create task
    print("\n── 9. Create task ──────────────────────────────────────────────")
    tomorrow = datetime.now() + timedelta(days=1)
    task = create_task(s, scope_id, "Review Connect API samples",
                       description="Go through all code samples",
                       priority="1",
                       due_year=tomorrow.year,
                       due_month=tomorrow.month,
                       due_day=tomorrow.day)
    task_id = task.get("taskId") or task.get("streamId")
    print(f"  Task ID: {task_id}")

    # 10. Update task
    if task_id:
        print("\n── 10. Update task ─────────────────────────────────────────────")
        update_task(s, scope_id, task_id, "Review Connect API samples — in progress",
                    status="open", priority="1")
        print("  Task updated.")

    # 11. Upcoming events
    print("\n── 11. Upcoming events ─────────────────────────────────────────")
    events = get_upcoming_events(s, scope_id)
    print(f"  {len(events)} upcoming event(s)")
    for e in events[:2]:
        print(f"  {e.get('title','')}")

    # 12. Create event
    print("\n── 12. Create event ────────────────────────────────────────────")
    start = datetime.now() + timedelta(days=1)
    end   = start + timedelta(hours=1)
    event = create_event(s, scope_id, "API Review Meeting", start, end,
                         description="Reviewing all Zoho API samples",
                         location="Online")
    event_stream_id = event.get("streamId") or event.get("feedId")
    print(f"  Event stream ID: {event_stream_id}")

    # 13. Groups
    print("\n── 13. User groups ─────────────────────────────────────────────")
    groups = get_user_groups(s, scope_id)
    for g in groups[:3]:
        print(f"  [{g.get('id')}] {g.get('name','')}")

    # 14. Create group
    print("\n── 14. Create group ────────────────────────────────────────────")
    group = create_group(s, scope_id, "API Developers", description="API integration team")
    group_partition_id = group.get("partitionId") or group.get("id")
    print(f"  Group ID: {group_partition_id}")

    # 15. Create board
    print("\n── 15. Create board ────────────────────────────────────────────")
    board = create_board(s, scope_id, "API Project Board", description="Kanban for API project")
    board_id = board.get("boardId") or board.get("id")
    print(f"  Board ID: {board_id}")

    # Cleanup
    print("\n── Cleanup ─────────────────────────────────────────────────────")
    for label, fn, args in [
        ("task", delete_task, (scope_id, task_id)),
        ("event", delete_event, (scope_id, event_stream_id)),
        ("board", delete_board, (scope_id, board_id)),
        ("group", delete_group, (scope_id, group_partition_id)),
        ("post", delete_post, (scope_id, post_stream_id)),
    ]:
        if all(str(a) for a in args if a):
            try:
                fn(s, *args)
                print(f"  Deleted {label}")
            except Exception as e:
                print(f"  Could not delete {label}: {e}")

    print("\n  Done — Connect sample complete.")


if __name__ == "__main__":
    main()
