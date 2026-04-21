"""
Zoho Analytics API v2 — comprehensive sample
Scopes needed:
  ZohoAnalytics.data.all
  ZohoAnalytics.modeling.all
  ZohoAnalytics.metadata.read
  ZohoAnalytics.share.all
"""

import os
import sys
import json
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

from dotenv import load_dotenv
from zoho_auth import get_session

load_dotenv()

BASE = "https://analyticsapi.zoho.com/restapi/v2"


def _org_header(org_id):
    return {"ZANALYTICS-ORGID": str(org_id)}


# ── Organisations ─────────────────────────────────────────────────────────────

def list_orgs(s):
    r = s.get(f"{BASE}/orgs")
    r.raise_for_status()
    return r.json().get("data", {}).get("orgs", [])


def get_subscription(s, org_id):
    r = s.get(f"{BASE}/subscription", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {})


def get_resource_usage(s, org_id):
    r = s.get(f"{BASE}/resources", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {})


# ── Workspaces ────────────────────────────────────────────────────────────────

def list_workspaces(s, org_id):
    r = s.get(f"{BASE}/workspaces", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {}).get("workspaces", [])


def get_workspace(s, org_id, ws_id):
    r = s.get(f"{BASE}/workspaces/{ws_id}", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {})


def create_workspace(s, org_id, name, description=""):
    r = s.post(f"{BASE}/workspaces",
               headers=_org_header(org_id),
               json={"CONFIG": json.dumps({"workspaceName": name,
                                            "description": description})})
    r.raise_for_status()
    return r.json().get("data", {})


def rename_workspace(s, org_id, ws_id, new_name):
    r = s.put(f"{BASE}/workspaces/{ws_id}",
              headers=_org_header(org_id),
              json={"CONFIG": json.dumps({"workspaceName": new_name})})
    r.raise_for_status()
    return r.json().get("data", {})


def delete_workspace(s, org_id, ws_id):
    r = s.delete(f"{BASE}/workspaces/{ws_id}", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json()


def get_workspace_views(s, org_id, ws_id):
    r = s.get(f"{BASE}/workspaces/{ws_id}/views", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {}).get("views", [])


def list_workspace_folders(s, org_id, ws_id):
    r = s.get(f"{BASE}/workspaces/{ws_id}/folders", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {}).get("folders", [])


def create_folder(s, org_id, ws_id, folder_name):
    r = s.post(f"{BASE}/workspaces/{ws_id}/folders",
               headers=_org_header(org_id),
               json={"CONFIG": json.dumps({"folderName": folder_name})})
    r.raise_for_status()
    return r.json().get("data", {})


# ── Views / Tables ────────────────────────────────────────────────────────────

def get_view(s, org_id, view_id):
    r = s.get(f"{BASE}/views/{view_id}", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {})


def get_view_metadata(s, org_id, ws_id, view_id):
    r = s.get(f"{BASE}/workspaces/{ws_id}/views/{view_id}/metadata",
              headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {})


def create_table(s, org_id, ws_id, table_name, columns):
    """
    columns: list of dicts with keys columnName, dataType
    dataType options: PlainText | DecimalNumber | DateTime | Currency | Percentage | Boolean
    """
    r = s.post(f"{BASE}/workspaces/{ws_id}/tables",
               headers=_org_header(org_id),
               json={"CONFIG": json.dumps({"viewName": table_name, "columns": columns})})
    r.raise_for_status()
    return r.json().get("data", {})


def rename_view(s, org_id, ws_id, view_id, new_name):
    r = s.put(f"{BASE}/workspaces/{ws_id}/views/{view_id}",
              headers=_org_header(org_id),
              json={"CONFIG": json.dumps({"viewName": new_name})})
    r.raise_for_status()
    return r.json().get("data", {})


def delete_view(s, org_id, ws_id, view_id):
    r = s.delete(f"{BASE}/workspaces/{ws_id}/views/{view_id}",
                 headers=_org_header(org_id))
    r.raise_for_status()
    return r.json()


# ── Columns ───────────────────────────────────────────────────────────────────

def add_column(s, org_id, ws_id, view_id, column_name, data_type="PlainText"):
    r = s.post(f"{BASE}/workspaces/{ws_id}/views/{view_id}/columns",
               headers=_org_header(org_id),
               json={"CONFIG": json.dumps({"columnName": column_name,
                                            "dataType": data_type})})
    r.raise_for_status()
    return r.json().get("data", {})


def rename_column(s, org_id, ws_id, view_id, col_id, new_name):
    r = s.put(f"{BASE}/workspaces/{ws_id}/views/{view_id}/columns/{col_id}",
              headers=_org_header(org_id),
              json={"CONFIG": json.dumps({"columnName": new_name})})
    r.raise_for_status()
    return r.json().get("data", {})


def hide_columns(s, org_id, ws_id, view_id, col_ids):
    r = s.put(f"{BASE}/workspaces/{ws_id}/views/{view_id}/columns/hide",
              headers=_org_header(org_id),
              json={"CONFIG": json.dumps({"columnIds": col_ids})})
    r.raise_for_status()
    return r.json()


def show_columns(s, org_id, ws_id, view_id, col_ids):
    r = s.put(f"{BASE}/workspaces/{ws_id}/views/{view_id}/columns/show",
              headers=_org_header(org_id),
              json={"CONFIG": json.dumps({"columnIds": col_ids})})
    r.raise_for_status()
    return r.json()


def delete_column(s, org_id, ws_id, view_id, col_id):
    r = s.delete(f"{BASE}/workspaces/{ws_id}/views/{view_id}/columns/{col_id}",
                 headers=_org_header(org_id))
    r.raise_for_status()
    return r.json()


# ── Custom Formulas ───────────────────────────────────────────────────────────

def get_custom_formulas(s, org_id, ws_id, view_id):
    r = s.get(f"{BASE}/workspaces/{ws_id}/views/{view_id}/customformulas",
              headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {}).get("formulaCols", [])


def add_custom_formula(s, org_id, ws_id, view_id, formula_name, expression):
    r = s.post(f"{BASE}/workspaces/{ws_id}/views/{view_id}/customformulas",
               headers=_org_header(org_id),
               json={"CONFIG": json.dumps({"formulaName": formula_name,
                                            "expression": expression})})
    r.raise_for_status()
    return r.json().get("data", {})


# ── Rows / Data ───────────────────────────────────────────────────────────────

def add_row(s, org_id, ws_id, view_id, row_data: dict):
    r = s.post(f"{BASE}/workspaces/{ws_id}/views/{view_id}/rows",
               headers=_org_header(org_id),
               json={"CONFIG": json.dumps(row_data)})
    r.raise_for_status()
    return r.json().get("data", {})


def update_rows(s, org_id, ws_id, view_id, criteria: str, update_data: dict):
    r = s.put(f"{BASE}/workspaces/{ws_id}/views/{view_id}/rows",
              headers=_org_header(org_id),
              json={"CONFIG": json.dumps({"criteria": criteria,
                                           "updateInfo": update_data})})
    r.raise_for_status()
    return r.json()


def delete_rows(s, org_id, ws_id, view_id, criteria: str):
    r = s.delete(f"{BASE}/workspaces/{ws_id}/views/{view_id}/rows",
                 headers=_org_header(org_id),
                 json={"CONFIG": json.dumps({"criteria": criteria})})
    r.raise_for_status()
    return r.json()


# ── Data Import (sync) ────────────────────────────────────────────────────────

def import_data(s, org_id, ws_id, view_id, json_data: dict, import_type="append"):
    """
    import_type: append | truncateadd | updateadd
    json_data: {"columns": ["col1","col2"], "rows": [[v1,v2], ...]}
    """
    r = s.post(f"{BASE}/workspaces/{ws_id}/views/{view_id}/data",
               headers=_org_header(org_id),
               json={"CONFIG": json.dumps({"importType": import_type}),
                     "DATA": json.dumps(json_data)})
    r.raise_for_status()
    return r.json().get("data", {})


# ── Data Export (sync) ────────────────────────────────────────────────────────

def export_data(s, org_id, ws_id, view_id, response_format="json",
                max_rows=100, criteria=None):
    params = {"CONFIG": json.dumps({"responseFormat": response_format,
                                     "maxRows": max_rows})}
    if criteria:
        params["CONFIG"] = json.dumps({"responseFormat": response_format,
                                        "maxRows": max_rows, "criteria": criteria})
    r = s.get(f"{BASE}/workspaces/{ws_id}/views/{view_id}/data",
              headers=_org_header(org_id),
              params=params)
    r.raise_for_status()
    return r.json().get("data", {})


# ── Query Table (SQL) ─────────────────────────────────────────────────────────

def create_query_table(s, org_id, ws_id, table_name, sql_query):
    r = s.post(f"{BASE}/workspaces/{ws_id}/querytables",
               headers=_org_header(org_id),
               json={"CONFIG": json.dumps({"viewName": table_name,
                                            "sqlQuery": sql_query})})
    r.raise_for_status()
    return r.json().get("data", {})


def update_query_table(s, org_id, ws_id, table_id, new_sql):
    r = s.put(f"{BASE}/workspaces/{ws_id}/querytables/{table_id}",
              headers=_org_header(org_id),
              json={"CONFIG": json.dumps({"sqlQuery": new_sql})})
    r.raise_for_status()
    return r.json().get("data", {})


# ── Sharing ───────────────────────────────────────────────────────────────────

def get_workspace_sharing(s, org_id, ws_id):
    r = s.get(f"{BASE}/workspaces/{ws_id}/share", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {})


def share_views(s, org_id, ws_id, view_ids, share_with, permissions):
    """
    share_with: list of email addresses
    permissions: dict, e.g. {"read": True, "export": True}
    """
    r = s.post(f"{BASE}/workspaces/{ws_id}/views/share",
               headers=_org_header(org_id),
               json={"CONFIG": json.dumps({"viewIds": view_ids,
                                            "shareWith": share_with,
                                            "permissions": permissions})})
    r.raise_for_status()
    return r.json()


# ── Workspace Admins ──────────────────────────────────────────────────────────

def get_workspace_admins(s, org_id, ws_id):
    r = s.get(f"{BASE}/workspaces/{ws_id}/admins", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {}).get("admins", [])


def get_org_admins(s, org_id):
    r = s.get(f"{BASE}/orgadmins", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {}).get("admins", [])


# ── Organisation Users ────────────────────────────────────────────────────────

def get_org_users(s, org_id):
    r = s.get(f"{BASE}/users", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {}).get("users", [])


# ── Dashboards ────────────────────────────────────────────────────────────────

def list_dashboards(s, org_id):
    r = s.get(f"{BASE}/dashboards", headers=_org_header(org_id))
    r.raise_for_status()
    return r.json().get("data", {}).get("dashboards", [])


# ── Main ──────────────────────────────────────────────────────────────────────

def main():
    s = get_session()

    # 1. Organisations
    print("\n── 1. Organisations ────────────────────────────────────────────")
    orgs = list_orgs(s)
    if not orgs:
        print("  No orgs found."); return
    for o in orgs:
        print(f"  [{o.get('orgId')}] {o.get('orgName')}")
    org_id = os.getenv("ZOHO_ANALYTICS_ORG_ID") or orgs[0]["orgId"]
    print(f"\n  Using org: {org_id}")

    # 2. Subscription
    print("\n── 2. Subscription ─────────────────────────────────────────────")
    try:
        sub = get_subscription(s, org_id)
        print(f"  Plan: {sub.get('planName','?')}  Rows: {sub.get('totalRows','?')}")
    except Exception as e:
        print(f"  {e}")

    # 3. Resource usage
    print("\n── 3. Resource usage ───────────────────────────────────────────")
    try:
        res = get_resource_usage(s, org_id)
        print(f"  Used rows: {res.get('usedRows','?')}  Workspaces: {res.get('workspaceCount','?')}")
    except Exception as e:
        print(f"  {e}")

    # 4. List workspaces
    print("\n── 4. Workspaces ───────────────────────────────────────────────")
    workspaces = list_workspaces(s, org_id)
    for ws in workspaces[:4]:
        print(f"  [{ws.get('workspaceId')}] {ws.get('workspaceName')}")
    ws_id = os.getenv("ZOHO_ANALYTICS_WORKSPACE_ID") or (workspaces[0]["workspaceId"] if workspaces else None)
    if not ws_id:
        print("  No workspace — creating one.")

    # 5. Create workspace
    print("\n── 5. Create workspace ─────────────────────────────────────────")
    new_ws = create_workspace(s, org_id, "API Tutorial Workspace")
    new_ws_id = new_ws.get("workspaceId")
    print(f"  Created: {new_ws.get('workspaceName')}  ID: {new_ws_id}")
    work_ws_id = new_ws_id or ws_id

    # 6. Create folder in workspace
    print("\n── 6. Create folder ────────────────────────────────────────────")
    try:
        folder = create_folder(s, org_id, work_ws_id, "Sample Reports")
        print(f"  Folder: {folder.get('folderName')}  ID: {folder.get('folderId')}")
    except Exception as e:
        print(f"  {e}")

    # 7. Create table
    print("\n── 7. Create table ─────────────────────────────────────────────")
    columns = [
        {"columnName": "Product",    "dataType": "PlainText"},
        {"columnName": "Revenue",    "dataType": "DecimalNumber"},
        {"columnName": "Units",      "dataType": "DecimalNumber"},
        {"columnName": "Region",     "dataType": "PlainText"},
        {"columnName": "Month",      "dataType": "PlainText"},
        {"columnName": "IsOnline",   "dataType": "Boolean"},
    ]
    table = create_table(s, org_id, work_ws_id, "Sales Data", columns)
    view_id = table.get("viewId")
    print(f"  Table ID: {view_id}")

    # 8. Add a column
    if view_id:
        print("\n── 8. Add column ───────────────────────────────────────────────")
        try:
            added_col = add_column(s, org_id, work_ws_id, view_id, "Quarter", "PlainText")
            col_id = added_col.get("columnId")
            print(f"  Added column 'Quarter'  ID: {col_id}")
        except Exception as e:
            print(f"  {e}")
            col_id = None

    # 9. Import data
    if view_id:
        print("\n── 9. Import data ──────────────────────────────────────────────")
        from datetime import date
        today = str(date.today())
        import_payload = {
            "columns": ["Product", "Revenue", "Units", "Region", "Month", "IsOnline"],
            "rows": [
                ["Alpha",  12500.0, 250, "North", "January",  True],
                ["Beta",    9800.0, 196, "South", "January",  False],
                ["Alpha",  14200.0, 284, "East",  "February", True],
                ["Gamma",   7650.0, 153, "West",  "February", True],
                ["Beta",   11300.0, 226, "North", "March",    False],
                ["Delta",   5400.0, 108, "South", "March",    True],
            ]
        }
        result = import_data(s, org_id, work_ws_id, view_id, import_payload)
        print(f"  Import result: {result}")

    # 10. Export data
    if view_id:
        print("\n── 10. Export data ─────────────────────────────────────────────")
        try:
            export = export_data(s, org_id, work_ws_id, view_id,
                                  response_format="json", max_rows=10)
            cols = export.get("columns", [])
            rows = export.get("rows", [])
            print(f"  Columns: {[c.get('columnName') for c in cols]}")
            print(f"  Rows returned: {len(rows)}")
            for row in rows[:3]:
                print(f"  {row}")
        except Exception as e:
            print(f"  {e}")

    # 11. Add row
    if view_id:
        print("\n── 11. Add single row ──────────────────────────────────────────")
        try:
            row = add_row(s, org_id, work_ws_id, view_id,
                          {"Product": "Epsilon", "Revenue": 9999.99,
                           "Units": 200, "Region": "Global",
                           "Month": "April", "IsOnline": True})
            print(f"  Row added: {row}")
        except Exception as e:
            print(f"  {e}")

    # 12. Update rows
    if view_id:
        print("\n── 12. Update rows ─────────────────────────────────────────────")
        try:
            update_rows(s, org_id, work_ws_id, view_id,
                        criteria='"Product" = \'Epsilon\'',
                        update_data={"Revenue": 10500.00})
            print("  Updated Epsilon row revenue.")
        except Exception as e:
            print(f"  {e}")

    # 13. Create query table
    if view_id:
        print("\n── 13. Create query table (SQL) ────────────────────────────────")
        try:
            sql = f'SELECT "Region", SUM("Revenue") as "Total" FROM "Sales Data" GROUP BY "Region"'
            qt = create_query_table(s, org_id, work_ws_id, "Revenue by Region", sql)
            qt_id = qt.get("viewId")
            print(f"  Query table ID: {qt_id}")
        except Exception as e:
            print(f"  {e}")

    # 14. Custom formula
    if view_id:
        print("\n── 14. Custom formula ──────────────────────────────────────────")
        try:
            formula = add_custom_formula(s, org_id, work_ws_id, view_id,
                                          "Revenue per Unit",
                                          '"Revenue" / "Units"')
            print(f"  Formula: {formula.get('formulaName')}  ID: {formula.get('formulaId')}")
        except Exception as e:
            print(f"  {e}")

    # 15. View metadata
    if view_id:
        print("\n── 15. View metadata ───────────────────────────────────────────")
        try:
            meta = get_view_metadata(s, org_id, work_ws_id, view_id)
            print(f"  Metadata keys: {list(meta.keys())}")
        except Exception as e:
            print(f"  {e}")

    # 16. Org admins
    print("\n── 16. Org admins ──────────────────────────────────────────────")
    try:
        admins = get_org_admins(s, org_id)
        for a in admins[:3]:
            print(f"  {a.get('name','?'):30s}  {a.get('emailId','')}")
    except Exception as e:
        print(f"  {e}")

    # 17. Workspace admins
    print("\n── 17. Workspace admins ────────────────────────────────────────")
    try:
        ws_admins = get_workspace_admins(s, org_id, work_ws_id)
        print(f"  {len(ws_admins)} admin(s)")
    except Exception as e:
        print(f"  {e}")

    # 18. Org users
    print("\n── 18. Org users ───────────────────────────────────────────────")
    try:
        users = get_org_users(s, org_id)
        print(f"  {len(users)} user(s)")
        for u in users[:3]:
            print(f"  {u.get('name','?'):30s}  {u.get('email','')}  role: {u.get('role','?')}")
    except Exception as e:
        print(f"  {e}")

    # 19. Dashboards
    print("\n── 19. Dashboards ──────────────────────────────────────────────")
    try:
        dashboards = list_dashboards(s, org_id)
        print(f"  {len(dashboards)} dashboard(s)")
        for d in dashboards[:3]:
            print(f"  {d.get('viewName','?')}")
    except Exception as e:
        print(f"  {e}")

    # 20. Workspace sharing info
    print("\n── 20. Workspace sharing ───────────────────────────────────────")
    try:
        sharing = get_workspace_sharing(s, org_id, work_ws_id)
        print(f"  Sharing data keys: {list(sharing.keys())}")
    except Exception as e:
        print(f"  {e}")

    # Cleanup
    print("\n── Cleanup ─────────────────────────────────────────────────────")
    if view_id:
        try:
            delete_view(s, org_id, work_ws_id, view_id)
            print(f"  Deleted table {view_id}")
        except Exception as e:
            print(f"  {e}")
    if new_ws_id:
        try:
            delete_workspace(s, org_id, new_ws_id)
            print(f"  Deleted workspace {new_ws_id}")
        except Exception as e:
            print(f"  {e}")

    print("\n  Done — Analytics sample complete.")


if __name__ == "__main__":
    main()
