# Sample 09 — Zoho Analytics

## Required scopes

```
ZohoAnalytics.data.all
ZohoAnalytics.modeling.all
ZohoAnalytics.metadata.read
ZohoAnalytics.share.all
```

## API coverage (20 operations)

| # | Resource | Operations |
|---|----------|-----------|
| 1 | Organisations | List, Get subscription, Get resource usage |
| 2 | Workspaces | List, Get, Create, Rename, Delete |
| 3 | Workspace features | List views, List folders, Create folder, Get admins, Sharing info |
| 4 | Tables/Views | Create table, Get details, Get metadata, Rename, Delete |
| 5 | Columns | Add, Rename, Hide, Show, Delete |
| 6 | Custom formulas | Add formula, List formulas |
| 7 | Rows/Data | Add row, Import bulk data, Update rows, Delete rows |
| 8 | Data export | Sync export to JSON/CSV/XLS |
| 9 | Query tables (SQL) | Create, Update |
| 10 | Sharing | Share views with users |
| 11 | Users | List org users, List workspace admins, List org admins |
| 12 | Dashboards | List dashboards |

## Run

```bash
python samples/09_analytics/analytics_sample.py
```
