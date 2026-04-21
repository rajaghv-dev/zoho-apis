# Sample 05 — Zoho Connect

## Required scopes

```
zohopulse.networklist.READ
zohopulse.feedList.ALL
zohopulse.blogs.ALL
zohopulse.tasks.ALL
zohopulse.events.ALL
zohopulse.grouplist.ALL
zohopulse.userDetail.READ
```

## API coverage (15 operations)

| # | Resource | Operations |
|---|----------|-----------|
| 1 | Networks | List all |
| 2 | Feeds/Posts | Create, Update, Delete, Get my feeds, Fetch by ID |
| 3 | Comments | Add comment, Reply to comment |
| 4 | Forums/Blogs | List, Create, Update |
| 5 | Tasks | Create, Update, Complete, Delete |
| 6 | Events | Create, List upcoming, Delete |
| 7 | Groups | List user groups, Create, Join, Delete |
| 8 | Boards | Create, Delete |

## Run

```bash
python samples/05_connect/connect_sample.py
```
