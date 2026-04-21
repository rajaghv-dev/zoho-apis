"""
Zoho Mail API — comprehensive sample
Scopes needed:
  ZohoMail.accounts.READ
  ZohoMail.messages.READ
  ZohoMail.messages.CREATE
  ZohoMail.messages.UPDATE
  ZohoMail.messages.DELETE
  ZohoMail.folders.READ
  ZohoMail.folders.CREATE
  ZohoMail.search.READ
"""

import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from dotenv import load_dotenv
from zoho_auth import get_session

load_dotenv()

BASE = "https://mail.zoho.com/api"


# ── Accounts ──────────────────────────────────────────────────────────────────

def list_accounts(s):
    r = s.get(f"{BASE}/accounts")
    r.raise_for_status()
    return r.json().get("data", [])


def get_account(s, account_id):
    r = s.get(f"{BASE}/accounts/{account_id}")
    r.raise_for_status()
    return r.json().get("data", {})


# ── Folders ───────────────────────────────────────────────────────────────────

def list_folders(s, account_id):
    r = s.get(f"{BASE}/accounts/{account_id}/folders")
    r.raise_for_status()
    return r.json().get("data", [])


def create_folder(s, account_id, folder_name, parent_folder_id="0"):
    r = s.post(f"{BASE}/accounts/{account_id}/folders",
               json={"foldername": folder_name, "parentFolderId": parent_folder_id})
    r.raise_for_status()
    return r.json().get("data", {})


def rename_folder(s, account_id, folder_id, new_name):
    r = s.patch(f"{BASE}/accounts/{account_id}/folders/{folder_id}",
                json={"foldername": new_name})
    r.raise_for_status()
    return r.json().get("data", {})


def delete_folder(s, account_id, folder_id):
    r = s.delete(f"{BASE}/accounts/{account_id}/folders/{folder_id}")
    r.raise_for_status()
    return r.json()


# ── Messages ─────────────────────────────────────────────────────────────────

def list_messages(s, account_id, folder_id=None, limit=10, start=0):
    params = {"limit": limit, "start": start}
    if folder_id:
        params["folderId"] = folder_id
    r = s.get(f"{BASE}/accounts/{account_id}/messages/view", params=params)
    r.raise_for_status()
    return r.json().get("data", [])


def get_message(s, account_id, message_id):
    r = s.get(f"{BASE}/accounts/{account_id}/messages/{message_id}/content")
    r.raise_for_status()
    return r.json().get("data", {})


def send_email(s, account_id, to_addr, subject, body, mail_format="plaintext", cc="", bcc=""):
    payload = {
        "toAddress": to_addr,
        "ccAddress": cc,
        "bccAddress": bcc,
        "subject": subject,
        "content": body,
        "mailFormat": mail_format,
    }
    r = s.post(f"{BASE}/accounts/{account_id}/messages", json=payload)
    r.raise_for_status()
    return r.json()


def reply_to_message(s, account_id, message_id, body):
    payload = {"content": body, "mailFormat": "plaintext", "action": "reply"}
    r = s.post(f"{BASE}/accounts/{account_id}/messages/{message_id}", json=payload)
    r.raise_for_status()
    return r.json()


def forward_message(s, account_id, message_id, to_addr):
    payload = {"toAddress": to_addr, "action": "forward"}
    r = s.post(f"{BASE}/accounts/{account_id}/messages/{message_id}", json=payload)
    r.raise_for_status()
    return r.json()


def move_message(s, account_id, message_id, dest_folder_id):
    r = s.put(f"{BASE}/accounts/{account_id}/messages/{message_id}/move",
              json={"toFolderId": dest_folder_id})
    r.raise_for_status()
    return r.json()


def mark_message(s, account_id, message_id, flag="read"):
    """flag: read | unread | flagged | unflagged"""
    r = s.put(f"{BASE}/accounts/{account_id}/updatemessage",
              json={"messageId": message_id, "mode": flag})
    r.raise_for_status()
    return r.json()


def trash_message(s, account_id, message_id):
    r = s.delete(f"{BASE}/accounts/{account_id}/messages/{message_id}")
    r.raise_for_status()
    return r.json()


# ── Search ────────────────────────────────────────────────────────────────────

def search_messages(s, account_id, search_term, limit=5):
    r = s.get(f"{BASE}/accounts/{account_id}/messages/search",
              params={"searchKey": search_term, "limit": limit, "start": 0})
    r.raise_for_status()
    return r.json().get("data", [])


# ── Tags / Labels ─────────────────────────────────────────────────────────────

def list_tags(s, account_id):
    r = s.get(f"{BASE}/accounts/{account_id}/tags")
    r.raise_for_status()
    return r.json().get("data", [])


def create_tag(s, account_id, tag_name, color="#3498db"):
    r = s.post(f"{BASE}/accounts/{account_id}/tags",
               json={"tagName": tag_name, "bgColor": color})
    r.raise_for_status()
    return r.json().get("data", {})


# ── Filters ───────────────────────────────────────────────────────────────────

def list_filters(s, account_id):
    r = s.get(f"{BASE}/accounts/{account_id}/mailfilters")
    r.raise_for_status()
    return r.json().get("data", {}).get("filterList", [])


# ── Signatures ────────────────────────────────────────────────────────────────

def list_signatures(s, account_id):
    r = s.get(f"{BASE}/accounts/{account_id}/signatures")
    r.raise_for_status()
    return r.json().get("data", [])


# ── Settings ──────────────────────────────────────────────────────────────────

def get_settings(s, account_id):
    r = s.get(f"{BASE}/accounts/{account_id}/accountdetails")
    r.raise_for_status()
    return r.json().get("data", {})


# ── Out-of-Office ────────────────────────────────────────────────────────────

def get_out_of_office(s, account_id):
    r = s.get(f"{BASE}/accounts/{account_id}/vacation")
    r.raise_for_status()
    return r.json().get("data", {})


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    s = get_session()

    # 1. List accounts
    print("\n── 1. Mail accounts ────────────────────────────────────────────")
    accounts = list_accounts(s)
    if not accounts:
        print("  No accounts — check scopes."); return
    for a in accounts:
        print(f"  [{a['accountId']}] {a['emailAddress']}")

    acct_id = os.getenv("ZOHO_MAIL_ACCOUNT_ID") or accounts[0]["accountId"]
    my_email = accounts[0]["emailAddress"]
    print(f"\n  Using: {acct_id}")

    # 2. Account details
    print("\n── 2. Account details ──────────────────────────────────────────")
    details = get_settings(s, acct_id)
    print(f"  Display name : {details.get('displayName')}")
    print(f"  Email        : {details.get('emailAddress')}")
    print(f"  Account type : {details.get('accountType')}")

    # 3. List folders
    print("\n── 3. Folders ──────────────────────────────────────────────────")
    folders = list_folders(s, acct_id)
    for f in folders[:6]:
        print(f"  [{f.get('folderId'):>15}] {f.get('folderName'):30s}  {f.get('unreadCount',0)} unread")
    inbox_folder = next((f for f in folders if "inbox" in f.get("folderName","").lower()), folders[0])

    # 4. Create folder
    print("\n── 4. Create folder ────────────────────────────────────────────")
    new_folder = create_folder(s, acct_id, "API Samples")
    new_folder_id = new_folder.get("folderId")
    print(f"  Created: '{new_folder.get('folderName')}'  ID: {new_folder_id}")

    # 5. Rename folder
    print("\n── 5. Rename folder ────────────────────────────────────────────")
    renamed = rename_folder(s, acct_id, new_folder_id, "API Samples (renamed)")
    print(f"  Renamed to: {renamed.get('folderName')}")

    # 6. List inbox messages
    print("\n── 6. Inbox messages (last 5) ──────────────────────────────────")
    msgs = list_messages(s, acct_id, inbox_folder.get("folderId"), limit=5)
    if not msgs:
        print("  Inbox empty.")
    for m in msgs:
        print(f"  [{m.get('sentDateInGMT','?')[:10]}] {m.get('subject','(no subject)')[:50]}  from: {m.get('sender','?')}")

    # 7. Send email
    print("\n── 7. Send email ───────────────────────────────────────────────")
    result = send_email(s, acct_id, my_email,
                        subject="Zoho Mail API test",
                        body="Hello from the comprehensive Zoho Mail sample!")
    print(f"  Status: {result.get('status', {}).get('description', result)}")

    # 8. Search
    print("\n── 8. Search ───────────────────────────────────────────────────")
    results = search_messages(s, acct_id, "Zoho Mail API test", limit=3)
    print(f"  Found {len(results)} matching messages")
    for r in results:
        print(f"  {r.get('subject','?')[:60]}")

    # 9. List tags
    print("\n── 9. Tags ─────────────────────────────────────────────────────")
    tags = list_tags(s, acct_id)
    print(f"  Existing tags: {len(tags)}")

    # 10. Create tag
    print("\n── 10. Create tag ──────────────────────────────────────────────")
    tag = create_tag(s, acct_id, "api-sample")
    print(f"  Created tag: {tag.get('tagName')}  ID: {tag.get('tagId')}")

    # 11. List filters
    print("\n── 11. Mail filters ────────────────────────────────────────────")
    filters = list_filters(s, acct_id)
    print(f"  {len(filters)} filter(s) configured")

    # 12. List signatures
    print("\n── 12. Signatures ──────────────────────────────────────────────")
    sigs = list_signatures(s, acct_id)
    for sig in sigs:
        print(f"  {sig.get('signatureName'):30s}  default: {sig.get('isDefault')}")

    # 13. Out-of-office status
    print("\n── 13. Out-of-office ───────────────────────────────────────────")
    ooo = get_out_of_office(s, acct_id)
    print(f"  Enabled: {ooo.get('vacationEnabled')}  Subject: {ooo.get('vacationSubject')}")

    # 14. Delete temp folder
    print("\n── 14. Delete temp folder ──────────────────────────────────────")
    del_result = delete_folder(s, acct_id, new_folder_id)
    print(f"  Result: {del_result.get('status', {}).get('description', del_result)}")

    print("\n  Done — Mail sample complete.")


if __name__ == "__main__":
    main()
