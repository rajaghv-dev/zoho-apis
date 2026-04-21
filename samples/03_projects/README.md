# Sample 03 — Zoho Projects

## Required scopes

```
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
```

## API coverage (20 operations)

| # | Resource | Operations |
|---|----------|-----------|
| 1 | Portals | List |
| 2 | Projects | List, Create, Update, Delete |
| 3 | Tasklists | List, Create, Delete |
| 4 | Tasks | List, Create, Update, Delete |
| 5 | Subtasks | List, Create |
| 6 | Task comments | List, Add, Delete |
| 7 | Time logs | Log time, List logs |
| 8 | Milestones | List, Create, Update status, Delete |
| 9 | Bugs/Issues | List, Create, Comment, Delete |
| 10 | Forums | List, Create, Comment, Delete |
| 11 | Events | List, Create, Delete |
| 12 | Tags | Create |
| 13 | Search | Search portal & project |
| 14 | Users | List portal users, List project users |

## Run

```bash
python samples/03_projects/projects_sample.py
```
