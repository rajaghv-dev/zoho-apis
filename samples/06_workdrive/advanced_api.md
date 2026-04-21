# Zoho WorkDrive — Advanced API Reference

> Covers permissions, copy/move operations, private spaces, restore, and metadata — not in the main sample.
> Base URL: `https://www.zohoapis.com/workdrive/api/v1`
> Headers: `Authorization: Zoho-oauthtoken {token}`, `Accept: application/vnd.api+json`

---

## Permissions

Fine-grained access control on any file or folder.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/permissions/{resourceId}` | List permissions for a resource |
| POST | `/permissions` | Grant permission to a user/group |
| PUT | `/permissions/{permissionId}` | Update permission (change role) |
| DELETE | `/permissions/{permissionId}` | Revoke permission |

**Permission roles:** `VIEWER` \| `COMMENTER` \| `EDITOR` \| `ORGANIZER` \| `MANAGER`

**Grant body (JSON:API):**
```json
{
  "data": {
    "type": "permissions",
    "attributes": {
      "resource_id": "<fileId>",
      "shared_with": "user@example.com",
      "role_id": "34",
      "type": "user"
    }
  }
}
```

---

## Copy Files

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| POST | `/files/copy` | `idArr` (array), `parentId` | Copy multiple files to a folder |
| POST | `/folders/{folderId}/copy` | `parentId` | Copy a folder |

---

## Restore from Trash

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/files/restore` | Restore files from trash (`idArr` body) |
| POST | `/folders/{folderId}/restore` | Restore a folder from trash |

---

## Private Spaces

Each user has a private space inaccessible to others (except admins).

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/users/{userId}/privatespace` | Get user's private space root folder ID |
| GET | `/privatespaces/{psId}/files` | List files in private space |

---

## Workspace Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workspaces/{wsId}/users` | List workspace members |
| POST | `/workspaces/{wsId}/users` | Add user to workspace |
| PUT | `/users/{userId}/role` | Update user role |
| DELETE | `/users/{userId}` | Remove user from workspace |

---

## File / Folder Metadata

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/files/{fileId}/metadata` | Custom metadata fields |
| PUT | `/files/{fileId}/metadata` | Update metadata fields |
| GET | `/folders/{folderId}/metadata` | Folder metadata |
| PATCH | `/files/{fileId}` | Partial update (metadata, description) |
| PATCH | `/folders/{folderId}` | Partial update on folder |

---

## Team Folder — Empty Trash

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/teamfolders/{tfId}/empty` | Permanently delete all trashed items in team folder |

---

## File Activities (per file)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/files/{fileId}/activities` | Activity log for a specific file |

---

## Comment Reactions

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| POST | `/comments/{commentId}/reactions` | `reactionType` | Add emoji reaction to a comment |

---

## Search — Team Folders

| Method | Endpoint | Key params | Description |
|--------|----------|-----------|-------------|
| GET | `/teamfolders/search` | `query`, `page[offset]`, `page[limit]` | Search specifically within team folders |

---

## Share Link Options

When creating share links (`POST /links`), `sharedType` can be:

| Value | Description |
|-------|-------------|
| `personal` | Only specific users you name |
| `workspacemembers` | All workspace members |
| `everyone` | Anyone with the link in the org |
| `publish` | Public internet (no login required) |

---

## Native File Creation (Zoho Office)

Create a new Zoho Writer / Sheet / Show document without uploading:

```http
POST /files
Content-Type: application/vnd.api+json

{
  "data": {
    "type": "files",
    "attributes": {
      "name": "Project Plan",
      "parent_id": "<folderId>",
      "service_type": "zw"       // zw = Writer, zohosheet = Sheets, zohoshow = Show
    }
  }
}
```

---

## Pagination

All list endpoints support:

| Param | Default | Max |
|-------|---------|-----|
| `page[offset]` | 0 | — |
| `page[limit]` | 50 | 200 |
| `sort` | varies | — |
| `filter` | — | — |

---

## Response envelope (JSON:API)

```json
{
  "data": [
    {
      "id": "abc123",
      "type": "files",
      "attributes": {
        "name": "hello.txt",
        "createdTime": "2024-01-15T10:30:00Z",
        "modifiedTime": "2024-02-01T08:00:00Z",
        "size": 1024
      }
    }
  ],
  "meta": { "total": 42 }
}
```
