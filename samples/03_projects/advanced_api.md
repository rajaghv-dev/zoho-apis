# Zoho Projects — Advanced API Reference

> Covers documents, task layouts, task dependencies, bug metadata, custom fields, and portal administration not fully shown in the main sample.
> Base URL: `https://projectsapi.zoho.com`

---

## Documents & Files

```
Scope: ZohoProjects.documents.ALL
       ZohoPC.files.ALL
```

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/restapi/portal/{pid}/projects/{projId}/documents/` | List all documents |
| GET | `/restapi/portal/{pid}/projects/{projId}/documents/{docId}/` | Get document (specific version) |
| POST | `/restapi/portal/{pid}/projects/{projId}/documents/` | Upload new document (`uploaddoc`, `folder_id`, `tags`) |
| POST | `/restapi/portal/{pid}/projects/{projId}/documents/{docId}/` | Upload new version of document |
| DELETE | `/restapi/portal/{pid}/projects/{projId}/documents/{docId}/` | Delete document |
| GET | `/restapi/portal/{pid}/projects/{projId}/folders/` | List document folders |
| POST | `/restapi/portal/{pid}/inline-attachments` | Upload inline image for rich text |

---

## Task Layouts & Custom Views

```
Scope: ZohoProjects.tasks.READ
```

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/restapi/portal/{pid}/tasklayouts` | All task layouts (portal-wide) |
| GET | `/restapi/portal/{pid}/projects/{projId}/tasklayouts` | Task layouts for a project |
| GET | `/restapi/portal/{pid}/projects/{projId}/tasks/views` | Task custom views |
| GET | `/restapi/portal/{pid}/mytasks/views` | My Tasks custom views |

---

## Task Dependencies

```
Scope: ZohoProjects.tasks.UPDATE
```

All operations use: `POST /restapi/portal/{pid}/projects/{projId}/taskdependency/`

| `toupdate` value | Effect | Extra body keys |
|-----------------|--------|-----------------|
| *(omit)* | Set dependency | `taskid`, `projId`, `predids`, `dependencytype` |
| `gapupdate` | Change lag/gap | `gapvalue`, `gaptype` |
| `dependencytypeupdate` | Change type | `dependencytype` |
| `removedependency` | Remove dependency | `predids` |

**Dependency types:** `finish_to_start` \| `start_to_start` \| `finish_to_finish` \| `start_to_finish`

---

## Bug Attachments & Metadata

```
Scope: ZohoProjects.bugs.READ
```

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/restapi/portal/{pid}/projects/{projId}/bugs/{bugId}/attachments/` | List bug attachments |
| GET | `/restapi/portal/{pid}/projects/{projId}/bugs/{bugId}/resolution/` | Bug resolution details |
| GET | `/restapi/portal/{pid}/projects/{projId}/bugs/{bugId}/activities/` | Bug activity history |
| GET | `/restapi/portal/{pid}/projects/{projId}/bugs/{bugId}/timer` | Bug time-tracking timer |

## Bug Followers

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/restapi/portal/{pid}/projects/{projId}/bugs/{bugId}/bugfollowers/` | List followers |
| POST | `/restapi/portal/{pid}/projects/{projId}/bugs/{bugId}/bugfollowers/` | Add follower |
| DELETE | `/restapi/portal/{pid}/projects/{projId}/bugs/{bugId}/bugfollowers/` | Remove follower |

## Bug ↔ Task Associations

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v3/portal/{pid}/projects/{projId}/bugs/{bugId}/tasks` | Tasks linked to bug |
| POST | `/api/v3/portal/{pid}/projects/{projId}/bugs/{bugId}/tasks` | Link tasks to bug |
| DELETE | `/api/v3/portal/{pid}/projects/{projId}/bugs/{bugId}/task/{taskId}` | Unlink task |
| POST | `/api/v3/portal/{pid}/projects/{projId}/tasks/{taskId}/bugs` | Link bugs to task |
| DELETE | `/api/v3/portal/{pid}/projects/{projId}/tasks/{taskId}/bug/{bugId}` | Unlink bug |

---

## Custom Fields

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/restapi/portal/{pid}/projects/customfields/` | Project custom fields |
| GET | `/restapi/portal/{pid}/projects/{projId}/bugs/customfields/` | Bug custom fields |
| GET | `/restapi/portal/{pid}/projects/{projId}/bugs/defaultfields/` | Default bug fields |
| GET | `/restapi/portal/{pid}/projects/{projId}/bugs/renamedfields/` | Renamed bug field labels |
| GET | `/restapi/portal/{pid}/timesheetcustomfields` | Timesheet custom fields |

---

## Portal Administration

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v3/portal/{pid}/settings/modules` | All modules in portal |
| GET | `/api/v3/portal/{pid}/settings/modules/{moduleApiName}` | Single module details |
| GET | `/api/v3/portal/{pid}/module/{moduleId}/fields` | Module field definitions |
| POST | `/api/v3/portal/{pid}/portal_export` | Schedule portal data backup |
| GET | `/api/v3/portal/{pid}/portal_export/{exportId}/status` | Check backup status |
| GET | `/api/v3/portal/{pid}/portal_export/history` | Backup history |
| GET | `/api/v3/portal/{pid}/bin` | Trashed records |
| POST | `/api/v3/portal/{pid}/trash` | Move items to trash |
| POST | `/api/v3/portal/{pid}/bin/restore` | Restore from trash |
| DELETE | `/api/v3/portal/{pid}/empty-bin` | Permanently empty bin |

---

## Timesheet Approvals

```
Scope: ZohoProjects.timesheets.ALL
```

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/restapi/portal/{pid}/projects/{projId}/tasks/{taskId}/logs/{logId}/approval` | Approve/reject task time log |
| POST | `/restapi/portal/{pid}/projects/{projId}/bugs/{bugId}/logs/{logId}/approval` | Approve/reject bug time log |
| POST | `/restapi/portal/{pid}/projects/{projId}/logs/{logId}/approval` | Approve general activity log |
| GET | `/restapi/portal/{pid}/logs` | Get current user's time logs |

---

## Task Status History

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v3/portal/{pid}/taskstatushistory` | Portal-wide task status changes |
| GET | `/api/v3/portal/{pid}/projects/{projId}/taskstatushistory` | Project task status changes |

---

## Forum Categories

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/restapi/portal/{pid}/projects/{projId}/categories/` | List categories |
| POST | `/restapi/portal/{pid}/projects/{projId}/categories/` | Create category |
| DELETE | `/restapi/portal/{pid}/projects/{projId}/categories/{catId}/` | Delete category |

## Forum Best Answers

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/restapi/portal/{pid}/projects/{projId}/forums/{forumId}/comments/{commentId}/markbestanswer` | Mark best answer |
| DELETE | `/restapi/portal/{pid}/projects/{projId}/forums/{forumId}/comments/{commentId}/markbestanswer` | Unmark best answer |

---

## Tags — Search & Associate

| Method | Endpoint | Description |
|--------|----------|-------------|
| PATCH | `/api/v3/portal/{pid}/tags/{tagId}` | Update tag name/colour |
| DELETE | `/api/v3/portal/{pid}/tags/{tagId}` | Delete tag |
| POST | `/api/v3/portal/{pid}/projects/{projId}/tags/associate` | Attach tag to entity |
| POST | `/api/v3/portal/{pid}/projects/{projId}/tags/dissociate` | Remove tag from entity |
| GET | `/api/v3/portal/{pid}/globaltags/search` | Search entities by tag |

---

## User Management (admin)

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/restapi/portal/{pid}/users/` | Add user to portal |
| PATCH | `/restapi/portal/{pid}/users/{userId}` | Update user role/profile |
| DELETE | `/restapi/portal/{pid}/users/{userId}/` | Remove user from portal |
| GET | `/restapi/portal/{pid}/users/availcount/` | Remaining user seats |
| POST | `/restapi/portal/{pid}/users/activate` | Activate user |

---

## Tasklist Templates

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/v3/portal/{pid}/templates/tasklists` | List tasklist templates |
