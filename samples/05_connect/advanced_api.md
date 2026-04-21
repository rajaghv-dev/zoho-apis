# Zoho Connect — Advanced API Reference

> Covers user activity, poll management, admin operations, and additional stream features not in the main sample.
> Base URL: `https://connect.zoho.com/pulse/api`

---

## User Activity

| Method | Endpoint | Key params | Description |
|--------|----------|-----------|-------------|
| GET | `/userActivities` | `scopeID`, `userId`, `modifiedTime` | Posts, questions, polls, events by a user |

**Response includes:** activities array with type, streamId, title, timestamps, viewCount, likeCount, commentCount

---

## Poll Management

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| POST | `/votedMembers` | `scopeID`, `streamId`, `optionId` | Get users who voted for a poll option |

**Create a poll via `addStream`** (include in the post payload):
```json
{
  "scopeID": "12345",
  "streamContent": "Which product feature do you want next?",
  "streamTitle": "Team Poll",
  "pollOptions": [
    {"optionName": "Dark mode"},
    {"optionName": "Offline access"},
    {"optionName": "API webhooks"}
  ],
  "pollSingleSelect": true,
  "pollEndTime": 1735689600000
}
```

---

## Group Administration

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| DELETE | `/removeUserFromGroup` | `scopeID`, `partitionId`, `userId` | Remove a specific user from a group |

---

## Latest Group Feeds

| Method | Endpoint | Key params | Description |
|--------|----------|-----------|-------------|
| GET | `/latestPartitionStreams` | `scopeID`, `partitionId`, `lastViewedTime` | Feeds from a specific group |
| GET | `/latestPartitionComments` | `scopeID`, `partitionId`, `lastViewedTime` | New comments in a group |
| GET | `/userStreams` | `scopeID`, `userId`, `modifiedTime`, `limit` | A specific user's posts |

---

## Feed (Stream) Features

### File Attachments (up to 10 per post)

Include `fileIds` in `addStream` or `addComment` after uploading files separately:
```json
{
  "scopeID": "12345",
  "streamContent": "Check out these files",
  "fileIds": ["fileId1", "fileId2"]
}
```

### Link Preview

Include in `addStream` for rich link unfurling:
```json
{
  "linkURL": "https://example.com",
  "linkTitle": "Example Domain",
  "linkDesc": "A sample description",
  "linkImage": "https://example.com/og-image.png"
}
```

### @Mentions in posts/comments

Use HTML-style mention tags in `streamContent`:
```
Hey @[userid:UserFullName], can you review this?
```

---

## Events — Additional Operations

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| POST | `/addEventInvitees` | `scopeID`, `streamId`, `invitedMembers`, `invitedGroups` | Add invitees after event is created |
| PUT | `/updateEvent` | `scopeID`, `streamId`, all event fields | Edit an existing event |
| POST | `/addEventReminder` | `scopeID`, `streamId`, `intervalDay`, `intervalMinute` | Add reminder to event |
| DELETE | `/deleteEventReminder` | `scopeID`, `streamId` | Remove event reminder |

---

## Forum — Update

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| PUT | `/updateBlog` | `scopeID`, `blogId`, `title`, `content` | Edit a forum post |

---

## Boards — Add Member

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| POST | `/addMembersToBoard` | `scopeID`, `boardId`, `memberIds` | Add members to a board |

---

## Network Administration

| Method | Endpoint | Key body | Description |
|--------|----------|----------|-------------|
| POST | `/deleteUserFromNetwork` | `scopeID`, `userId` or `emailId` | Remove user from external network |

---

## Scope Reference

| Scope | Covers |
|-------|--------|
| `zohopulse.networklist.READ` | List networks |
| `zohopulse.feedList.READ` | Read posts |
| `zohopulse.feedList.CREATE` | Create posts |
| `zohopulse.feedList.UPDATE` | Edit posts |
| `zohopulse.feedList.DELETE` | Delete posts |
| `zohopulse.blogs.READ` | Read forums |
| `zohopulse.blogs.CREATE` | Create forum posts |
| `zohopulse.blogs.UPDATE` | Edit forum posts |
| `zohopulse.tasks.CREATE` | Create tasks |
| `zohopulse.tasks.UPDATE` | Update tasks |
| `zohopulse.tasks.DELETE` | Delete tasks |
| `zohopulse.events.CREATE` | Create events |
| `zohopulse.events.UPDATE` | Update events |
| `zohopulse.events.DELETE` | Delete events |
| `zohopulse.grouplist.READ` | Read groups |
| `zohopulse.grouplist.CREATE` | Create groups |
| `zohopulse.grouplist.DELETE` | Delete groups |
| `zohopulse.userDetail.READ` | Read user info |
| `zohopulse.networkAdmin.DELETE` | Admin: remove users |
