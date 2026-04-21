# Zoho Learn — Advanced API Reference

> Covers custom portal management, assignment attachments, and admin-level operations not in the main sample.
> Base URL: `https://learn.zoho.com/learn/api/v1`

---

## Authentication

All requests require:
```
Authorization: Zoho-oauthtoken {access_token}
Content-Type: application/json
```

Token lifecycle:
- Access token: **1 hour** (3,600,000 ms)
- Refresh token: valid for **20 uses**, then a new one must be generated

---

## Courses — Additional Operations

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/portal/{portalUrl}/course` | List courses (`pageIndex`, `limit`, `sortBy`, `isAsc`, `categoryIds`, `tagIds`, `createdByIds`) |
| GET | `/portal/{portalUrl}/course?course.url={url}` | Get full course object by URL |
| POST | `/portal/{portalUrl}/course/{courseId}/enroll` | Self-enroll in a course |
| POST | `/portal/{portalUrl}/course/{courseId}/complete` | Mark course as completed |
| POST | `/portal/{portalUrl}/course/{courseId}/member` | Add members (`userIds[]`, `role`) |
| PUT | `/portal/{portalUrl}/course/{courseId}/member/{userId}` | Change member role |
| GET | `/portal/{portalUrl}/course/{courseId}/member` | List enrolled members with progress |
| GET | `/portal/{portalUrl}/course/{courseId}/status` | Progress report (`isMemberView`, `filterBy`, `zuids`) |
| GET | `/portal/{portalUrl}/course/{courseId}/rating` | Rating summary + individual feedback |
| GET | `/portal/{portalUrl}/course/{courseId}/file` | List attached resources/files |

**Error codes:**
| Code | Meaning |
|------|---------|
| 106 | Course/access expired |
| 111 | Already completed |
| 9001 | Access denied |

---

## Lessons — All Types

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/portal/{portalUrl}/course/{courseId}/lesson` | Create lesson (type: `TEXT`, `DOCUMENT`, `VIDEO`, `IMAGE`, `BLOCK`, `QUIZ`, `CHAPTER`, `ASSIGNMENT`) |
| POST | `/portal/{portalUrl}/course/{courseId}/lesson/{lessonId}/complete` | Mark lesson complete |
| GET | `/portal/{portalUrl}/course//lesson/` | Get lesson by URL params (`course.url`, `lesson.url`) |
| GET | `/portal/{portalUrl}/course/{courseId}/lesson/{lessonId}/discussion` | Get lesson discussion threads |

**Lesson completion errors:**
| Code | Meaning |
|------|---------|
| 112 | Drip content not yet available |
| 113 | Prerequisite lesson not completed |
| 9001 | Access denied |

---

## Quiz / Assignment — Learner Attachments

| Method | Endpoint | Key params | Description |
|--------|----------|-----------|-------------|
| POST | `/portal/{portalUrl}/course/{courseId}/learner-answer/{answerId}/file` | `previewFile`, `attachmentType` (0=upload, 1=image) | Upload answer attachment |

---

## Question Banks

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/portal/{portalUrl}/question-bank` | Create question bank (`name`, `description`, `isPublic`, `url`) |
| GET | `/portal/{portalUrl}/question-bank?questionbank.url={url}` | Get question bank by URL |
| GET | `/portal/{portalUrl}/question-bank` | List all question banks |

**Question bank response includes:** `questionCount`, `categories` (topic tree), `createdTime`, admin flags

---

## Custom Portals

Custom portals let you create white-labelled, external-facing learning portals.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/portal/{portalUrl}/customportal` | List custom portals |
| POST | `/portal/{portalUrl}/customportal/{cpId}/enable` | Enable a custom portal |
| PUT | `/portal/{portalUrl}/customportal/{cpId}/manual/{manualId}` | Add/remove users from a Manual in custom portal |

### Custom Portal Users

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/portal/{portalUrl}/invite` | Invite up to 100 users by email (`userlist[]`, `customPortalId`) |
| GET | `/portal/{portalUrl}/customportal/{cpId}/invites` | Get pending invitations |
| POST | `/portal/{portalUrl}/customportal/{cpId}/invite/{userId}/resend` | Resend invite email |
| POST | `/portal/{portalUrl}/customportal/{cpId}/user/{userId}/activate` | Activate a custom portal user |
| POST | `/portal/{portalUrl}/customportal/{cpId}/user/{userId}/resetmfa` | Reset MFA for a user |

**Invite body:**
```json
{
  "customPortalId": "cpId",
  "userlist": [
    { "emailId": "user@example.com", "fname": "Jane", "lname": "Doe" }
  ],
  "mailContent": "Welcome to our learning portal!"
}
```

---

## Enrollment — Add Users from Manual to Custom Portal

```http
PUT /portal/{portalUrl}/customportal/{cpId}/manual/{manualId}
{
  "enrollmentType": "PRIVATE",
  "isPublic": false,
  "addedZuids": ["uid1", "uid2"],
  "removedZuids": ["uid3"]
}
```

---

## Scope Reference

| Scope | Covers |
|-------|--------|
| `ZohoLearn.course.READ` | View courses |
| `ZohoLearn.course.CREATE` | Create courses |
| `ZohoLearn.course.UPDATE` | Enroll, complete, manage members |
| `ZohoLearn.course.DELETE` | Delete courses |
| `ZohoLearn.lesson.READ` | View lessons |
| `ZohoLearn.lesson.CREATE` | Create lessons |
| `ZohoLearn.lesson.UPDATE` | Complete lessons |
| `ZohoLearn.attachment.READ` | View attachments |
| `ZohoLearn.attachment.CREATE` | Upload attachments |
| `ZohoLearn.discussion.READ` | View discussions |
| `ZohoLearn.questionbank.READ` | View question banks |
| `ZohoLearn.questionbank.CREATE` | Create question banks |
| `ZohoLearn.customportal.READ` | View custom portals |
| `ZohoLearn.customportal.UPDATE` | Manage custom portals |
| `ZohoLearn.customportaluser.READ` | View portal users |
| `ZohoLearn.customportaluser.UPDATE` | Manage portal users |
| `ZohoLearn.customportaluser.CREATE` | Invite portal users |
| `ZohoLearn.network.READ` | List hubs |
| `ZohoLearn.hubMember.CREATE` | Add hub members |
