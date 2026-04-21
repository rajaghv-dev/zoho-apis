# Zoho Sprints — Advanced API Reference

> Additional endpoints for boards, reports, custom statuses, and item relationships not in the main sample.
> Base URL: `https://sprints.zoho.com/apiv3`

---

## Boards

Kanban-style boards for sprint work items.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` (team root) | Lists teams — also returns board configuration |
| GET | `/{teamId}/boards/` | List all boards in a team |
| GET | `/{teamId}/boards/{boardId}/` | Get board columns and swimlanes |
| POST | `/{teamId}/boards/` | Create a new board |
| PUT | `/{teamId}/boards/{boardId}/` | Update board layout |
| DELETE | `/{teamId}/boards/{boardId}/` | Delete board |

---

## Item Status Management

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/{teamId}/projects/{projectId}/status/` | List custom item statuses for a project |
| POST | `/{teamId}/projects/{projectId}/status/` | Create custom status |
| PUT | `/{teamId}/projects/{projectId}/status/{statusId}/` | Update status (name, colour, type) |
| DELETE | `/{teamId}/projects/{projectId}/status/{statusId}/` | Delete status |

**Status types:** `open` \| `in_progress` \| `on_hold` \| `closed`

---

## Item Priorities

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/{teamId}/priority/` | List available priorities |

---

## Item Types

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/{teamId}/itemtype/` | List available item types (Story, Task, Bug, etc.) |
| POST | `/{teamId}/itemtype/` | Create custom item type |
| DELETE | `/{teamId}/itemtype/{typeId}/` | Delete custom item type |

---

## Epic ↔ Work Item Association

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| POST | `/{teamId}/epic/{epicId}/item/` | `itemId` | Add work item to epic |
| DELETE | `/{teamId}/epic/{epicId}/item/{itemId}/` | — | Remove item from epic |
| GET | `/{teamId}/epic/{epicId}/item/` | — | List items in epic |

---

## Release ↔ Work Item Association

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| POST | `/{teamId}/release/{releaseId}/item/` | `itemId` | Add item to release |
| DELETE | `/{teamId}/release/{releaseId}/item/{itemId}/` | — | Remove from release |
| GET | `/{teamId}/release/{releaseId}/item/` | — | List items in release |

---

## Reports

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/{teamId}/sprints/{sprintId}/report/burndown/` | Sprint burndown chart data |
| GET | `/{teamId}/report/velocity/` | Velocity report (`projectId` param) |
| GET | `/{teamId}/report/cumulative/` | Cumulative flow diagram data |
| GET | `/{teamId}/sprints/{sprintId}/report/summary/` | Sprint summary statistics |

---

## Team Settings & Roles

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/{teamId}/roles/` | List user roles in team |
| POST | `/{teamId}/roles/` | Create custom role |
| GET | `/{teamId}/settings/` | Get team settings (date format, timezone, etc.) |

---

## Notifications

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/{teamId}/notifications/` | List recent notifications |
| PUT | `/{teamId}/notifications/{notifId}/` | Mark notification as read |

---

## Tags

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/{teamId}/tags/` | List all tags |
| POST | `/{teamId}/tags/` | Create tag |
| PUT | `/{teamId}/tags/{tagId}/` | Update tag |
| DELETE | `/{teamId}/tags/{tagId}/` | Delete tag |
| POST | `/{teamId}/sprints/{sprintId}/item/{itemId}/tag/` | Add tag to item |
| DELETE | `/{teamId}/sprints/{sprintId}/item/{itemId}/tag/{tagId}/` | Remove tag from item |

---

## Item Attachments

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/{teamId}/sprints/{sprintId}/item/{itemId}/attachment/` | List item attachments |
| POST | `/{teamId}/sprints/{sprintId}/item/{itemId}/attachment/` | Upload attachment (multipart) |
| DELETE | `/{teamId}/sprints/{sprintId}/item/{itemId}/attachment/{attachId}/` | Delete attachment |

---

## Item Time Logs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/{teamId}/sprints/{sprintId}/item/{itemId}/log/` | List time logs |
| POST | `/{teamId}/sprints/{sprintId}/item/{itemId}/log/` | Add time log (hours, description) |
| DELETE | `/{teamId}/sprints/{sprintId}/item/{itemId}/log/{logId}/` | Delete log |
