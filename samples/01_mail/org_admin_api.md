# Zoho Mail — Organisation Admin API Reference

> These endpoints are for **org admins** only and require partner/admin scopes.
> Base URL: `https://mail.zoho.com/api`

## Required scopes

```
ZohoMail.organization.accounts.ALL
ZohoMail.organization.subscriptions.ALL
ZohoMail.partner.organization.READ
```

---

## Organisation

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/organization` | Get org info (name, user count, group count) |
| GET | `/api/organization/{zoid}` | Get specific org details |
| GET | `/api/organization/{zoid}/storage` | List plan details, add-ons, storage summary |
| GET | `/api/organization/{zoid}/storage/{zuid}` | Individual user storage allocation |
| PUT | `/api/organization/{zoid}/storage/{zuid}` | Update user storage allocation |

### Allowed IPs

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/organization/{zoid}/allowedIps` | List allowed IP ranges |
| POST | `/api/organization/{zoid}/allowedIps` | Add allowed IP range |
| DELETE | `/api/organization/{zoid}/allowedIps` | Delete allowed IP range |

---

## Org Users

| Method | Endpoint | Key parameters | Description |
|--------|----------|----------------|-------------|
| GET | `/api/organization/{zoid}/accounts` | `limit`, `start`, `type` | List all users |
| POST | `/api/organization/{zoid}/accounts` | `emailAddress`, `displayName`, `password` | Create user |
| PUT | `/api/organization/{zoid}/accounts/{userid}` | `displayName`, `role`, `status` | Update user |
| DELETE | `/api/organization/{zoid}/accounts/{userid}` | — | Delete user |
| POST | `/api/organization/{zoid}/accounts/{userid}/changepassword` | `password` | Reset password |

---

## Groups / Distribution Lists

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/organization/{zoid}/groups` | List all groups |
| POST | `/api/organization/{zoid}/groups` | Create group |
| PUT | `/api/organization/{zoid}/groups/{groupId}` | Update group |
| DELETE | `/api/organization/{zoid}/groups/{groupId}` | Delete group |
| POST | `/api/organization/{zoid}/groups/{groupId}/members` | Add member |
| DELETE | `/api/organization/{zoid}/groups/{groupId}/members/{memberId}` | Remove member |

---

## Email Aliases

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/accounts/{id}/emailaddress` | List email aliases for account |
| POST | `/api/accounts/{id}/emailaddress` | Add alias |
| DELETE | `/api/accounts/{id}/emailaddress/{aliasId}` | Remove alias |

---

## Contacts

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/accounts/{id}/contacts` | List contacts |
| POST | `/api/accounts/{id}/contacts` | Create contact |
| PUT | `/api/accounts/{id}/contacts/{contactId}` | Update contact |
| DELETE | `/api/accounts/{id}/contacts/{contactId}` | Delete contact |
| GET | `/api/accounts/{id}/contacts/{contactId}` | Get contact details |

---

## Calendar (via Mail API)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/accounts/{id}/calendars` | List calendars |
| POST | `/api/accounts/{id}/calendars` | Create calendar |
| GET | `/api/accounts/{id}/calendars/{calId}/events` | List events |
| POST | `/api/accounts/{id}/calendars/{calId}/events` | Create event |
| PUT | `/api/accounts/{id}/calendars/{calId}/events/{evId}` | Update event |
| DELETE | `/api/accounts/{id}/calendars/{calId}/events/{evId}` | Delete event |

---

## Tasks & Notes (Mail integrated)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/accounts/{id}/tasks` | List tasks |
| POST | `/api/accounts/{id}/tasks` | Create task |
| PUT | `/api/accounts/{id}/tasks/{taskId}` | Update task |
| DELETE | `/api/accounts/{id}/tasks/{taskId}` | Delete task |
| GET | `/api/accounts/{id}/notes` | List notes |
| POST | `/api/accounts/{id}/notes` | Create note |
| DELETE | `/api/accounts/{id}/notes/{noteId}` | Delete note |

---

## Attachments

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/accounts/{id}/messages/{msgId}/attachments` | List message attachments |
| GET | `/api/accounts/{id}/messages/{msgId}/attachments/{attId}` | Download attachment |

---

## Spam & Rules

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/accounts/{id}/spamcontrol` | Get spam control settings |
| PUT | `/api/accounts/{id}/spamcontrol` | Update spam settings |
| GET | `/api/accounts/{id}/mailfilters` | List mail filter rules |
| POST | `/api/accounts/{id}/mailfilters` | Create mail filter rule |
| DELETE | `/api/accounts/{id}/mailfilters/{filterId}` | Delete filter rule |
