# Zoho Cliq — Advanced API Reference

> Covers roles/profiles, designations, remote work, Cliq database, scheduled messages, and maintenance APIs not included in the main sample.
> Base URL: `https://cliq.zoho.com/api/v2`

---

## Profiles / Roles

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/profiles` | List all roles/profiles |
| GET | `/profiles/{profileId}` | Get profile details |
| POST | `/profiles` | Create profile |
| PUT | `/profiles/{profileId}` | Update profile |
| DELETE | `/profiles/{profileId}` | Delete profile |
| GET | `/profiles/{profileId}/permissions` | Get profile permissions |
| PUT | `/profiles/{profileId}/permissions` | Update permissions |
| GET | `/profiles/{profileId}/users` | Users in this profile |
| POST | `/profiles/{profileId}/users` | Assign users to profile |
| DELETE | `/profiles/{profileId}/users` | Remove users from profile |

---

## Designations

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/designations` | List all designations |
| GET | `/designations/{id}` | Get designation details |
| POST | `/designations` | Create designation |
| PUT | `/designations/{id}` | Update designation |
| DELETE | `/designations/{id}` | Delete designation |
| GET | `/designations/{id}/members` | Members with this designation |
| POST | `/designations/{id}/members` | Assign members |
| DELETE | `/designations/{id}/members` | Remove members |

---

## Remote Work / Check-in

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| GET | `/remotework/status` | — | Current check-in/out status |
| POST | `/remotework/checkin` | `checkinTime`, `location` | Check in |
| POST | `/remotework/checkout` | `checkoutTime` | Check out |

---

## Custom User Fields

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/userfields` | List all custom user fields |
| GET | `/userfields/{fieldId}` | Get field details |
| POST | `/userfields` | Create custom field |
| PUT | `/userfields/{fieldId}` | Update field |
| DELETE | `/userfields/{fieldId}` | Delete field |

---

## Scheduled Messages

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| POST | `/scheduledmessages` | `recipient_id`, `recipient_type`, `text`, `scheduledTime` | Schedule a future message |

---

## Cliq Database (custom records)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/databases/{dbId}/records` | List records (supports `filter`, `sort`, `offset`, `limit`) |
| GET | `/databases/{dbId}/records/{recId}` | Get single record |
| POST | `/databases/{dbId}/records` | Create record |
| PUT | `/databases/{dbId}/records/{recId}` | Update record |
| DELETE | `/databases/{dbId}/records/{recId}` | Delete record |

---

## Files (sharing in chats/channels)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/chats/{chatId}/files` | List files shared in a chat |
| POST | `/channels/{channelId}/files` | Upload file to a channel |
| POST | `/chats/{chatId}/files` | Upload file to a chat/DM |
| POST | `/users/{userId}/files` | Send file to a user |

---

## Widget Tickers

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/widgets/tickers` | Add or update a widget ticker |
| DELETE | `/widgets/tickers/{tickerId}` | Remove a ticker |

---

## Custom Domain

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/customdomain` | Get custom domain configuration |
| POST | `/customdomain` | Add custom domain |
| PUT | `/customdomain/verify` | Verify domain ownership |
| DELETE | `/customdomain` | Remove custom domain |

---

## Maintenance / Data Export (Admin)

> Requires admin token; used for data export/compliance.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/maintenanceapi/v2/chats` | Export chat metadata |
| GET | `/maintenanceapi/v2/channels` | Export channel metadata |
| GET | `/maintenanceapi/v2/chats/{chatId}/members` | Export chat members |
| GET | `/maintenanceapi/v2/chats/{chatId}/messages` | Export messages (`from_date`, `to_date`) |

---

## Chats (DM & Group Chats)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/chats` | List all DMs and group chats |
| GET | `/chats/{chatId}/members` | List members |
| POST | `/chats/{chatId}/mute` | Mute chat |
| POST | `/chats/{chatId}/unmute` | Unmute chat |
| GET | `/chats/{chatId}/pinned` | List pinned messages |
| POST | `/chats/{chatId}/pin` | Pin a message |
| DELETE | `/chats/{chatId}/pin` | Unpin |
| POST | `/chats/{chatId}/leave` | Leave group chat |
| GET | `/chats/{chatId}/messages` | List messages in chat |
