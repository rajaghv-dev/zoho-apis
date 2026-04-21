# Sample 08 — Zoho Learn

## Required scopes

```
ZohoLearn.course.ALL
ZohoLearn.lesson.ALL
ZohoLearn.attachment.ALL
ZohoLearn.discussion.READ
ZohoLearn.questionbank.ALL
ZohoLearn.customportal.ALL
ZohoLearn.customportaluser.ALL
ZohoLearn.network.READ
ZohoLearn.hubMember.CREATE
```

## API coverage (16 operations)

| # | Resource | Operations |
|---|----------|-----------|
| 1 | Hubs/Portals | List all hubs |
| 2 | Courses | List, Get details, Enroll, Complete, Get status report |
| 3 | Course ratings | Get average rating & individual feedback |
| 4 | Course resources | List attached files |
| 5 | Course members | Get members, Add members, Change role |
| 6 | Lessons | Create (TEXT/QUIZ/VIDEO/etc.), Complete |
| 7 | Lesson discussions | Get discussion threads |
| 8 | Question banks | Create, Get, List |
| 9 | Custom portals | List, Enable |
| 10 | Custom portal users | Invite, Get pending invites, Activate |

## Run

```bash
python samples/08_learn/learn_sample.py
```
