"""
Zoho Flow API — comprehensive sample

Note: Zoho Flow does not expose a public management REST API for creating/editing
flows programmatically. What IS available:
  1. Incoming webhooks  — trigger any flow that has a Webhook trigger
  2. Outgoing webhooks  — Flow calls your endpoint; this sample shows how to receive one
  3. List orgs          — via the Zoho-wide orgs API

Scopes needed:
  ZohoFlow.flows.READ   (if/when available per org)
"""

import os
import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from dotenv import load_dotenv
from zoho_auth import get_session
import requests

load_dotenv()

FLOW_BASE  = "https://flow.zoho.com"
ORG_BASE   = "https://www.zohoapis.com"


# ── Organisations ─────────────────────────────────────────────────────────────

def list_orgs(s):
    """List all Zoho organisations accessible by the current user."""
    r = s.get(f"{ORG_BASE}/flow/api/v1/orgs")
    r.raise_for_status()
    return r.json().get("organizations", [])


# ── Flows (read-only, if scope granted) ──────────────────────────────────────

def list_flows(s, org_id, limit=20, offset=0):
    """List flows in an org (requires ZohoFlow.flows.READ scope)."""
    r = s.get(f"{FLOW_BASE}/{org_id}/api/v1/flows",
              params={"limit": limit, "offset": offset})
    r.raise_for_status()
    return r.json().get("flows", [])


def get_flow(s, org_id, flow_id):
    """Get details of a specific flow."""
    r = s.get(f"{FLOW_BASE}/{org_id}/api/v1/flows/{flow_id}")
    r.raise_for_status()
    return r.json().get("flow", {})


def get_flow_executions(s, org_id, flow_id, limit=10):
    """Get execution history for a flow."""
    r = s.get(f"{FLOW_BASE}/{org_id}/api/v1/flows/{flow_id}/executions",
              params={"limit": limit})
    r.raise_for_status()
    return r.json().get("executions", [])


def get_connections(s, org_id):
    """List all connections in the org."""
    r = s.get(f"{FLOW_BASE}/{org_id}/api/v1/connections")
    r.raise_for_status()
    return r.json().get("connections", [])


def enable_flow(s, org_id, flow_id):
    r = s.put(f"{FLOW_BASE}/{org_id}/api/v1/flows/{flow_id}/enable")
    r.raise_for_status()
    return r.json()


def disable_flow(s, org_id, flow_id):
    r = s.put(f"{FLOW_BASE}/{org_id}/api/v1/flows/{flow_id}/disable")
    r.raise_for_status()
    return r.json()


# ── Webhook Trigger (no auth — the URL is the secret) ────────────────────────

def trigger_webhook(webhook_url: str, payload: dict, headers: dict = None) -> dict:
    """
    POST data to a Zoho Flow webhook trigger URL.
    The URL itself is the secret — no Authorization header is needed.

    Create a flow with:
      Trigger → Webhook
      Copy the generated URL into ZOHO_FLOW_WEBHOOK_URL in .env
    """
    resp = requests.post(
        webhook_url,
        json=payload,
        headers=headers or {"Content-Type": "application/json"},
        timeout=20,
    )
    resp.raise_for_status()
    return {"status": resp.status_code, "body": resp.text[:200]}


def trigger_webhook_with_retry(webhook_url: str, payload: dict,
                               max_retries: int = 3) -> dict:
    """Trigger webhook with simple retry logic."""
    import time
    last_exc = None
    for attempt in range(1, max_retries + 1):
        try:
            return trigger_webhook(webhook_url, payload)
        except requests.RequestException as exc:
            last_exc = exc
            print(f"  Attempt {attempt} failed: {exc}")
            if attempt < max_retries:
                time.sleep(2 ** attempt)
    raise last_exc


# ── Outgoing webhook receiver helper (informational) ─────────────────────────

OUTGOING_WEBHOOK_SAMPLE_PAYLOAD = {
    "description": """
When Zoho Flow calls YOUR endpoint (outgoing webhook / action), it sends JSON.
To receive it in Python, use a simple Flask/FastAPI handler like:

    from flask import Flask, request, jsonify
    app = Flask(__name__)

    @app.route('/zoho-flow-webhook', methods=['POST'])
    def receive():
        data = request.json
        print(data)
        return jsonify({"status": "ok"}), 200

Flow sends a POST with Content-Type: application/json.
Validate the payload signature if you configured a secret token in Flow.
    """.strip()
}


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    s = get_session()

    # 1. List organisations
    print("\n── 1. Organisations ────────────────────────────────────────────")
    try:
        orgs = list_orgs(s)
        for org in orgs:
            print(f"  [{org.get('id')}] {org.get('name')}")
        org_id = os.getenv("ZOHO_FLOW_ORG_ID") or (orgs[0]["id"] if orgs else None)
    except Exception as e:
        print(f"  {e}")
        org_id = os.getenv("ZOHO_FLOW_ORG_ID")

    print(f"\n  Using org: {org_id}")

    # 2. List flows
    if org_id:
        print("\n── 2. Flows ────────────────────────────────────────────────────")
        try:
            flows = list_flows(s, org_id)
            for f in flows:
                status = "enabled" if f.get("enabled") else "disabled"
                print(f"  [{status:8s}] {f.get('name','?'):40s}  ID: {f.get('id')}")
        except Exception as e:
            print(f"  {e} (ZohoFlow.flows.READ scope may not be granted)")

    # 3. Connections
    if org_id:
        print("\n── 3. Connections ──────────────────────────────────────────────")
        try:
            conns = get_connections(s, org_id)
            for c in conns[:5]:
                print(f"  [{c.get('status','?')}] {c.get('name','?')}  App: {c.get('appName','?')}")
        except Exception as e:
            print(f"  {e}")

    # 4. Flow details
    if org_id:
        print("\n── 4. Flow details & execution history ─────────────────────────")
        try:
            flows = list_flows(s, org_id)
            if flows:
                fid = flows[0]["id"]
                detail = get_flow(s, org_id, fid)
                print(f"  Name: {detail.get('name')}  Trigger: {detail.get('trigger',{}).get('type')}")
                execs = get_flow_executions(s, org_id, fid, limit=3)
                for ex in execs:
                    print(f"    Execution [{ex.get('status')}] at {ex.get('startTime')}")
        except Exception as e:
            print(f"  {e}")

    # 5. Trigger incoming webhook
    webhook_url = os.getenv("ZOHO_FLOW_WEBHOOK_URL")
    if not webhook_url:
        print("\n── 5. Webhook trigger — SKIPPED ────────────────────────────────")
        print("  Set ZOHO_FLOW_WEBHOOK_URL in .env to enable.")
        print("  Create a flow with Trigger=Webhook and copy the URL.")
    else:
        print("\n── 5. Trigger webhook flow ─────────────────────────────────────")
        result = trigger_webhook_with_retry(
            webhook_url,
            payload={
                "event":      "api_tutorial_test",
                "source":     "zoho-apis-repo",
                "product":    "Zoho Flow",
                "timestamp":  __import__("time").time(),
                "data": {
                    "project": "API Tutorial",
                    "status":  "running",
                    "step":    "flow_webhook_trigger",
                }
            }
        )
        print(f"  HTTP {result['status']}  Body: {result['body'][:120]}")

        # 6. Second trigger with different payload
        print("\n── 6. Trigger webhook — batch event ────────────────────────────")
        result2 = trigger_webhook(
            webhook_url,
            payload={
                "event": "batch_import_complete",
                "records_processed": 42,
                "success": True,
            }
        )
        print(f"  HTTP {result2['status']}  Body: {result2['body'][:120]}")

    # 7. Outgoing webhook info
    print("\n── 7. Outgoing webhook receiver (informational) ────────────────")
    print(OUTGOING_WEBHOOK_SAMPLE_PAYLOAD["description"])

    # 8. Enable / disable flow (demo — skips unless flow IDs are found)
    if org_id:
        print("\n── 8. Enable / disable flow (demo, no-op if no flows) ──────────")
        try:
            flows = list_flows(s, org_id)
            if flows:
                fid = flows[0]["id"]
                was_enabled = flows[0].get("enabled", True)
                if was_enabled:
                    disable_flow(s, org_id, fid)
                    print(f"  Disabled flow {fid}; re-enabling...")
                    enable_flow(s, org_id, fid)
                    print(f"  Re-enabled flow {fid}")
                else:
                    print("  First flow is already disabled; skipping toggle.")
            else:
                print("  No flows to toggle.")
        except Exception as e:
            print(f"  {e}")

    print("\n  Done — Flow sample complete.")


if __name__ == "__main__":
    main()
