# Sample 06 — Zoho WorkDrive

## Required scopes

```
WorkDrive.team.READ
WorkDrive.workspace.ALL
WorkDrive.teamfolders.ALL
WorkDrive.files.ALL
WorkDrive.folders.ALL
```

## API coverage (17 operations)

| # | Resource | Operations |
|---|----------|-----------|
| 1 | Teams | List, Get details, Current user |
| 2 | Workspaces | List, Get, Create, Rename, Delete, List users |
| 3 | Team Folders | List, Get, Create, Delete |
| 4 | Folders | Create, Rename, List contents, Move to trash, Delete |
| 5 | Files | Upload, Get info, Rename, Move, Delete |
| 6 | Share Links | Create, Get, Delete |
| 7 | Comments | List, Add, Delete |
| 8 | Search | Search files/folders |
| 9 | Activity | Get activity log |

## Run

```bash
python samples/06_workdrive/workdrive_sample.py
```
