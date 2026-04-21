# Sample 04 — Zoho Sprints

## Required scopes

```
ZohoSprints.teams.READ
ZohoSprints.sprints.ALL
ZohoSprints.items.ALL
ZohoSprints.epics.ALL
ZohoSprints.releases.ALL
ZohoSprints.comments.ALL
```

## API coverage (17 operations)

| # | Resource | Operations |
|---|----------|-----------|
| 1 | Teams | List, Get details, List members |
| 2 | Projects | List, Create, Update, Delete |
| 3 | Sprints | List, Get, Create, Update, Start, Complete, Delete |
| 4 | Work Items | List, Get, Create, Update, Delete |
| 5 | Backlog | List backlog, Create backlog item |
| 6 | Comments | List, Add, Delete |
| 7 | Epics | List, Create, Delete |
| 8 | Releases | List, Create, Delete |
| 9 | Reports | Burndown, Velocity |

## Run

```bash
python samples/04_sprints/sprints_sample.py
```
