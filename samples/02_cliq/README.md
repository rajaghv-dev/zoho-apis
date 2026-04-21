# Sample 02 — Zoho Cliq

## Required scopes

```
ZohoCliq.Channels.READ
ZohoCliq.Channels.CREATE
ZohoCliq.Teams.READ
ZohoCliq.Teams.CREATE
ZohoCliq.Users.READ
ZohoCliq.Departments.READ
ZohoCliq.Reminders.ALL
ZohoCliq.Events.ALL
ZohoCliq.Webhooks.CREATE
```

## API coverage (19 operations)

| # | Operation | Endpoint |
|---|-----------|----------|
| 1 | Current user status | GET `/api/v2/statuses/current` |
| 2 | List available statuses | GET `/api/v2/statuses` |
| 3 | List users | GET `/api/v2/users` |
| 4 | List departments | GET `/api/v2/departments` |
| 5 | Create department | POST `/api/v2/departments` |
| 6 | Get department members | GET `/api/v2/departments/{id}/members` |
| 7 | List teams | GET `/api/v2/teams` |
| 8 | Create team | POST `/api/v2/teams` |
| 9 | Get team members | GET `/api/v2/teams/{id}/members` |
| 10 | List channels | GET `/api/v2/channels` |
| 11 | Create channel | POST `/api/v2/channels` |
| 12 | Update channel | PUT `/api/v2/channels/{id}` |
| 13 | Join/leave/archive channel | POST `/api/v2/channels/{id}/join\|leave\|archive` |
| 14 | Send text message | POST `/api/v2/channels/{name}/message` |
| 15 | Send rich card message | POST `/api/v2/channels/{name}/message` (with slides/buttons) |
| 16 | Send DM to user | POST `/api/v2/users/{id}/messages` |
| 17 | Add/remove reaction | POST/DELETE `/api/v2/messages/{id}/reactions` |
| 18 | Reply in thread | POST `/api/v2/messages/{id}/threads` |
| 19 | Create/complete/delete reminder | POST/GET/DELETE `/api/v2/reminders` |
| 20 | Create/list/delete calendar event | POST/GET/DELETE `/api/v2/events` |
| 21 | Call history | GET `/api/v2/calls/history` |

## Run

```bash
python samples/02_cliq/cliq_sample.py
```
