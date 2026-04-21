"""
Zoho WorkDrive API — comprehensive sample
Scopes needed:
  WorkDrive.team.READ
  WorkDrive.workspace.ALL
  WorkDrive.teamfolders.ALL
  WorkDrive.files.ALL
  WorkDrive.folders.ALL
"""

import os
import sys
import io
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from dotenv import load_dotenv
from zoho_auth import get_access_token
import requests

load_dotenv()

BASE = "https://www.zohoapis.com/workdrive/api/v1"


def _session():
    token = get_access_token()
    s = requests.Session()
    s.headers.update({
        "Authorization": f"Zoho-oauthtoken {token}",
        "Accept": "application/vnd.api+json",
    })
    return s


# ── Teams ─────────────────────────────────────────────────────────────────────

def list_teams(s):
    r = s.get(f"{BASE}/users/me/teams")
    r.raise_for_status()
    return r.json().get("data", [])


def get_team(s, team_id):
    r = s.get(f"{BASE}/teams/{team_id}")
    r.raise_for_status()
    return r.json().get("data", {})


def get_team_current_user(s, team_id):
    r = s.get(f"{BASE}/teams/{team_id}/currentUser")
    r.raise_for_status()
    return r.json().get("data", {})


# ── Workspaces ────────────────────────────────────────────────────────────────

def list_workspaces(s, team_id):
    r = s.get(f"{BASE}/teams/{team_id}/workspaces")
    r.raise_for_status()
    return r.json().get("data", [])


def get_workspace(s, ws_id):
    r = s.get(f"{BASE}/workspaces/{ws_id}")
    r.raise_for_status()
    return r.json().get("data", {})


def create_workspace(s, team_id, name, description=""):
    s.headers["Content-Type"] = "application/vnd.api+json"
    r = s.post(f"{BASE}/workspaces",
               json={"data": {"attributes": {"name": name, "description": description,
                                              "team_id": team_id}, "type": "workspaces"}})
    r.raise_for_status()
    return r.json().get("data", {})


def rename_workspace(s, ws_id, new_name):
    s.headers["Content-Type"] = "application/vnd.api+json"
    r = s.put(f"{BASE}/workspaces/{ws_id}",
              json={"data": {"attributes": {"name": new_name}, "type": "workspaces"}})
    r.raise_for_status()
    return r.json().get("data", {})


def delete_workspace(s, ws_id):
    r = s.delete(f"{BASE}/workspaces/{ws_id}")
    r.raise_for_status()
    return r.json()


def list_workspace_users(s, ws_id):
    r = s.get(f"{BASE}/workspaces/{ws_id}/users")
    r.raise_for_status()
    return r.json().get("data", [])


# ── Team Folders ──────────────────────────────────────────────────────────────

def list_teamfolders(s, limit=20):
    r = s.get(f"{BASE}/teamfolders",
              params={"page[offset]": 0, "page[limit]": limit})
    r.raise_for_status()
    return r.json().get("data", [])


def get_teamfolder(s, tf_id):
    r = s.get(f"{BASE}/teamfolders/{tf_id}")
    r.raise_for_status()
    return r.json().get("data", {})


def create_teamfolder(s, name, parent_id, description=""):
    s.headers["Content-Type"] = "application/vnd.api+json"
    r = s.post(f"{BASE}/teamfolders",
               json={"data": {"attributes": {"name": name, "parent_id": parent_id,
                                              "description": description},
                              "type": "files"}})
    r.raise_for_status()
    return r.json().get("data", {})


def delete_teamfolder(s, tf_id):
    r = s.delete(f"{BASE}/teamfolders/{tf_id}")
    r.raise_for_status()
    return r.json()


# ── Folders ───────────────────────────────────────────────────────────────────

def get_folder(s, folder_id):
    r = s.get(f"{BASE}/folders/{folder_id}")
    r.raise_for_status()
    return r.json().get("data", {})


def create_folder(s, parent_id, name):
    s.headers["Content-Type"] = "application/vnd.api+json"
    r = s.post(f"{BASE}/files",
               json={"data": {"attributes": {"name": name, "parent_id": parent_id},
                              "type": "files"}})
    r.raise_for_status()
    return r.json().get("data", {})


def rename_folder(s, folder_id, new_name):
    s.headers["Content-Type"] = "application/vnd.api+json"
    r = s.put(f"{BASE}/folders/{folder_id}",
              json={"data": {"attributes": {"name": new_name}, "type": "files"}})
    r.raise_for_status()
    return r.json().get("data", {})


def list_folder_contents(s, folder_id, limit=20):
    r = s.get(f"{BASE}/files/{folder_id}/files",
              params={"page[offset]": 0, "page[limit]": limit})
    r.raise_for_status()
    return r.json().get("data", [])


def move_to_trash(s, folder_id):
    s.headers["Content-Type"] = "application/vnd.api+json"
    r = s.post(f"{BASE}/folders/{folder_id}/move-to-trash")
    r.raise_for_status()
    return r.json()


def delete_folder(s, folder_id):
    r = s.delete(f"{BASE}/folders/{folder_id}")
    r.raise_for_status()
    return r.json()


# ── Files ─────────────────────────────────────────────────────────────────────

def get_file(s, file_id):
    r = s.get(f"{BASE}/files/{file_id}")
    r.raise_for_status()
    return r.json().get("data", {})


def upload_file(s, parent_id, filename, content: bytes, mime="text/plain"):
    s.headers.pop("Content-Type", None)
    files = {"content": (filename, io.BytesIO(content), mime)}
    data  = {"parent_id": parent_id, "filename": filename, "override-name-exist": "true"}
    r = s.post(f"{BASE}/upload", files=files, data=data)
    r.raise_for_status()
    return r.json().get("data", [{}])[0]


def rename_file(s, file_id, new_name):
    s.headers["Content-Type"] = "application/vnd.api+json"
    r = s.put(f"{BASE}/files/{file_id}",
              json={"data": {"attributes": {"name": new_name}, "type": "files"}})
    r.raise_for_status()
    return r.json().get("data", {})


def move_file(s, file_id, dest_parent_id):
    s.headers["Content-Type"] = "application/vnd.api+json"
    r = s.put(f"{BASE}/files/move",
              json={"data": {"attributes": {"idArr": [file_id],
                                            "parentId": dest_parent_id},
                             "type": "files"}})
    r.raise_for_status()
    return r.json()


def delete_file(s, file_id):
    r = s.delete(f"{BASE}/files", params={"idArr": file_id})
    r.raise_for_status()
    return r.json()


# ── Share Links ───────────────────────────────────────────────────────────────

def create_share_link(s, resource_id, share_type="everyone", allow_download=True):
    s.headers["Content-Type"] = "application/vnd.api+json"
    r = s.post(f"{BASE}/links",
               json={"data": {"attributes": {"resource_id": resource_id,
                                              "sharedType": share_type,
                                              "allow_download": allow_download},
                              "type": "links"}})
    r.raise_for_status()
    return r.json().get("data", {})


def get_share_links(s, resource_id):
    r = s.get(f"{BASE}/links/{resource_id}")
    r.raise_for_status()
    return r.json().get("data", [])


def delete_share_link(s, link_id):
    r = s.delete(f"{BASE}/links/{link_id}")
    r.raise_for_status()
    return r.json()


# ── File Comments ─────────────────────────────────────────────────────────────

def list_file_comments(s, file_id):
    r = s.get(f"{BASE}/files/{file_id}/comments")
    r.raise_for_status()
    return r.json().get("data", [])


def add_file_comment(s, file_id, content):
    s.headers["Content-Type"] = "application/vnd.api+json"
    r = s.post(f"{BASE}/files/{file_id}/comments",
               json={"data": {"attributes": {"content": content}, "type": "comments"}})
    r.raise_for_status()
    return r.json().get("data", {})


def delete_file_comment(s, comment_id):
    r = s.delete(f"{BASE}/comments/{comment_id}")
    r.raise_for_status()
    return r.json()


# ── Search ────────────────────────────────────────────────────────────────────

def search(s, query, resource_type="file", limit=10):
    r = s.get(f"{BASE}/search",
              params={"query": query, "type": resource_type,
                      "page[offset]": 0, "page[limit]": limit})
    r.raise_for_status()
    return r.json().get("data", [])


# ── Activity ─────────────────────────────────────────────────────────────────

def get_activities(s, limit=10):
    r = s.get(f"{BASE}/activities",
              params={"page[offset]": 0, "page[limit]": limit})
    r.raise_for_status()
    return r.json().get("data", [])


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    s = _session()

    # 1. List teams
    print("\n── 1. Teams ────────────────────────────────────────────────────")
    teams = list_teams(s)
    if not teams:
        print("  No teams."); return
    for t in teams:
        a = t.get("attributes", {})
        print(f"  [{t.get('id')}] {a.get('name')}")
    team_id = os.getenv("ZOHO_WORKDRIVE_TEAM_ID") or teams[0]["id"]

    # 2. Team details
    print("\n── 2. Team details ─────────────────────────────────────────────")
    team = get_team(s, team_id)
    ta = team.get("attributes", {})
    print(f"  Name: {ta.get('name')}  Plan: {ta.get('plan_name','?')}")

    # 3. List workspaces
    print("\n── 3. Workspaces ───────────────────────────────────────────────")
    workspaces = list_workspaces(s, team_id)
    for ws in workspaces[:4]:
        a = ws.get("attributes", {})
        print(f"  [{ws.get('id')}] {a.get('name')}")
    ws_parent_id = workspaces[0]["id"] if workspaces else None

    # 4. Create workspace
    print("\n── 4. Create workspace ─────────────────────────────────────────")
    new_ws = create_workspace(s, team_id, "API Tutorial Workspace")
    ws_id  = new_ws.get("id")
    print(f"  Created: {new_ws.get('attributes',{}).get('name')}  ID: {ws_id}")

    # 5. Rename workspace
    print("\n── 5. Rename workspace ─────────────────────────────────────────")
    renamed_ws = rename_workspace(s, ws_id, "API Tutorial Workspace (renamed)")
    print(f"  Renamed to: {renamed_ws.get('attributes',{}).get('name')}")

    # Use first existing workspace as parent for folders
    parent_id = ws_parent_id or ws_id

    # 6. List team folders
    print("\n── 6. Team folders ─────────────────────────────────────────────")
    tfolders = list_teamfolders(s)
    print(f"  {len(tfolders)} team folder(s)")

    # 7. Create folder
    print("\n── 7. Create folder ────────────────────────────────────────────")
    folder = create_folder(s, parent_id, "API Tutorial Samples")
    folder_id = folder.get("id")
    print(f"  Created folder: {folder.get('attributes',{}).get('name')}  ID: {folder_id}")

    # 8. Create sub-folder
    print("\n── 8. Create sub-folder ────────────────────────────────────────")
    sub = create_folder(s, folder_id, "Code Samples")
    sub_id = sub.get("id")
    print(f"  Sub-folder: {sub.get('attributes',{}).get('name')}  ID: {sub_id}")

    # 9. Upload file
    print("\n── 9. Upload file ──────────────────────────────────────────────")
    content = b"# Zoho WorkDrive API Sample\n\nUploaded by the comprehensive tutorial repo.\n"
    uploaded = upload_file(s, folder_id, "README.txt", content)
    file_id = uploaded.get("id")
    print(f"  Uploaded: {uploaded.get('attributes',{}).get('name')}  ID: {file_id}")

    # 10. Rename file
    if file_id:
        print("\n── 10. Rename file ─────────────────────────────────────────────")
        renamed_file = rename_file(s, file_id, "README-v2.txt")
        print(f"  Renamed to: {renamed_file.get('attributes',{}).get('name')}")

    # 11. List folder contents
    print("\n── 11. Folder contents ─────────────────────────────────────────")
    contents = list_folder_contents(s, folder_id)
    for item in contents:
        a = item.get("attributes", {})
        print(f"  [{item.get('type')}] {a.get('name')}  ID: {item.get('id')}")

    # 12. Create share link
    if file_id:
        print("\n── 12. Create share link ───────────────────────────────────────")
        try:
            link = create_share_link(s, file_id, share_type="everyone", allow_download=True)
            link_id = link.get("id")
            print(f"  Link ID: {link_id}  URL: {link.get('attributes',{}).get('url','N/A')}")
        except Exception as e:
            print(f"  {e}")

    # 13. Add file comment
    if file_id:
        print("\n── 13. File comment ────────────────────────────────────────────")
        try:
            fc = add_file_comment(s, file_id, "This file was uploaded by the API sample.")
            comment_id = fc.get("id")
            print(f"  Comment ID: {comment_id}")

            # 14. List comments
            comments = list_file_comments(s, file_id)
            print(f"  {len(comments)} comment(s) on file")
        except Exception as e:
            print(f"  {e}")

    # 15. Search
    print("\n── 15. Search ──────────────────────────────────────────────────")
    try:
        results = search(s, "README")
        print(f"  Found {len(results)} result(s) for 'README'")
        for item in results[:3]:
            print(f"  {item.get('attributes',{}).get('name')}")
    except Exception as e:
        print(f"  {e}")

    # 16. Activity log
    print("\n── 16. Activity log ────────────────────────────────────────────")
    try:
        activities = get_activities(s, limit=5)
        print(f"  {len(activities)} activity event(s)")
    except Exception as e:
        print(f"  {e}")

    # 17. Workspace users
    print("\n── 17. Workspace users ─────────────────────────────────────────")
    try:
        ws_users = list_workspace_users(s, ws_id)
        print(f"  {len(ws_users)} user(s)")
    except Exception as e:
        print(f"  {e}")

    # Cleanup
    print("\n── Cleanup ─────────────────────────────────────────────────────")
    if folder_id:
        try:
            move_to_trash(s, folder_id)
            delete_folder(s, folder_id)
            print("  Deleted tutorial folder.")
        except Exception as e:
            print(f"  {e}")
    if ws_id:
        try:
            delete_workspace(s, ws_id)
            print(f"  Deleted tutorial workspace.")
        except Exception as e:
            print(f"  {e}")

    print("\n  Done — WorkDrive sample complete.")


if __name__ == "__main__":
    main()
