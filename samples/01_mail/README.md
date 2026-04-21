# Sample 01 — Zoho Mail

## Required scopes

```
ZohoMail.accounts.READ
ZohoMail.messages.READ
ZohoMail.messages.CREATE
ZohoMail.messages.UPDATE
ZohoMail.messages.DELETE
ZohoMail.folders.READ
ZohoMail.folders.CREATE
ZohoMail.search.READ
```

## API coverage (14 operations)

| # | Operation | Endpoint |
|---|-----------|----------|
| 1 | List accounts | GET `/api/accounts` |
| 2 | Get account details | GET `/api/accounts/{id}` |
| 3 | List folders | GET `/api/accounts/{id}/folders` |
| 4 | Create folder | POST `/api/accounts/{id}/folders` |
| 5 | Rename folder | PATCH `/api/accounts/{id}/folders/{folderId}` |
| 6 | Delete folder | DELETE `/api/accounts/{id}/folders/{folderId}` |
| 7 | List messages | GET `/api/accounts/{id}/messages/view` |
| 8 | Get message content | GET `/api/accounts/{id}/messages/{msgId}/content` |
| 9 | Send email | POST `/api/accounts/{id}/messages` |
| 10 | Reply to message | POST `/api/accounts/{id}/messages/{msgId}` (action=reply) |
| 11 | Forward message | POST `/api/accounts/{id}/messages/{msgId}` (action=forward) |
| 12 | Mark read/unread/flag | PUT `/api/accounts/{id}/updatemessage` |
| 13 | Search messages | GET `/api/accounts/{id}/messages/search` |
| 14 | List/Create tags | GET/POST `/api/accounts/{id}/tags` |
| 15 | List mail filters | GET `/api/accounts/{id}/mailfilters` |
| 16 | List signatures | GET `/api/accounts/{id}/signatures` |
| 17 | Out-of-office status | GET `/api/accounts/{id}/vacation` |

## Run

```bash
python samples/01_mail/mail_sample.py
```
