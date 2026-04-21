# Zoho APIs — Sample & Tutorial Repository

A hands-on reference repo that shows how to authenticate with Zoho OAuth 2.0 and call the APIs for **9 Zoho products**, plus a **pipeline** that chains them together to automate a real-world workflow.

---

## Products covered

| # | Product | What the sample demonstrates |
|---|---------|------------------------------|
| 1 | **Mail** | List accounts, send an email, fetch inbox |
| 2 | **Cliq** | Send a channel message, post a bot message |
| 3 | **Projects** | List portals, create a project, add a task |
| 4 | **Sprints** | List teams, create a sprint, add a work item |
| 5 | **Connect** | Post to a network stream, create a group post |
| 6 | **WorkDrive** | List workspaces, create a folder, upload a file |
| 7 | **Flow** | Trigger a webhook-based flow, list connections |
| 8 | **Learn** | List courses, create a module, enroll a user |
| 9 | **Analytics** | List workspaces, create a table, import rows, read a report |

## Pipeline

`pipeline/project_onboarding.py` wires all nine products together to automate **new-project onboarding**:

1. Create the project in Zoho Projects  
2. Set up the first sprint in Zoho Sprints  
3. Create a WorkDrive folder for project docs  
4. Post an announcement to Zoho Connect  
5. Notify the team channel in Zoho Cliq  
6. Send a welcome email via Zoho Mail  
7. Trigger a Zoho Flow automation  
8. Publish an onboarding module in Zoho Learn  
9. Push project metrics to a Zoho Analytics workspace  

---

## Quick start

### 1. Clone & activate the virtual environment

```bash
git clone <repo-url>
cd zoho-apis
source .zoho-apis/bin/activate   # already present in this repo
pip install -r requirements.txt
```

### 2. Register a Zoho OAuth client

1. Go to <https://api-console.zoho.com/>
2. Create a **Server-based Application** (for scripts) or **Self Client** (for quick testing)
3. Add all required scopes (listed in each sample's README and in `.env.example`)
4. Copy **Client ID**, **Client Secret**, and the generated **Refresh Token**

### 3. Configure environment variables

```bash
cp .env.example .env
# Edit .env with your credentials
```

### 4. Run a sample

```bash
python samples/01_mail/mail_sample.py
python samples/02_cliq/cliq_sample.py
# etc.
```

### 5. Run the full pipeline

```bash
python pipeline/project_onboarding.py
```

---

## Repository layout

```
zoho-apis/
├── .env.example              # All required env vars
├── requirements.txt
├── zoho_auth/
│   ├── __init__.py
│   └── oauth.py              # Shared token refresh & session helper
├── samples/
│   ├── 01_mail/
│   ├── 02_cliq/
│   ├── 03_projects/
│   ├── 04_sprints/
│   ├── 05_connect/
│   ├── 06_workdrive/
│   ├── 07_flow/
│   └── 08_learn/
│   ├── 09_analytics/
└── pipeline/
    └── project_onboarding.py
```

---

## OAuth 2.0 overview

All Zoho APIs use the same OAuth 2.0 token endpoint:

```
POST https://accounts.zoho.com/oauth/v2/token
```

The shared `zoho_auth` module handles token refresh automatically — every sample calls `get_session()` which returns a `requests.Session` with a valid Bearer token already set.

---

## Notes

- **Data centre**: The default token URL targets `zoho.com` (US). Change to `zoho.eu`, `zoho.in`, `zoho.com.au`, or `zoho.jp` in `.env` if your account is in a different region.
- **Rate limits**: Zoho enforces per-product rate limits; the samples add small delays where relevant.
- **Scopes**: Each sample README lists the exact scopes you need to add to your OAuth client.
