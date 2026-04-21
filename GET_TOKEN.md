# How to get your Zoho OAuth tokens (step-by-step)

## Overview

Zoho uses **OAuth 2.0 with a refresh token**.  
The flow is: get an authorization code once → exchange it for an access token + refresh token → save the refresh token → the `zoho_auth` module uses it automatically forever.

---

## Step 1 — Create an OAuth client

1. Go to **<https://api-console.zoho.com/>** and sign in.
2. Click **Add Client** → choose **Server-based Application** (recommended for scripts and CLIs).
3. Fill in:
   - **Client Name** — anything you like, e.g. `zoho-api-samples`
   - **Homepage URL** — `http://localhost`
   - **Authorized Redirect URI** — `http://localhost:8000/callback`
4. Click **Create**.
5. Copy your **Client ID** and **Client Secret** — you'll need them next.

> **Self Client shortcut**: If you just want tokens for your own account quickly, choose **Self Client** instead. It lets you generate a grant token directly in the browser without a redirect flow.

---

## Step 2 — Choose your scopes

Each Zoho product has its own scope names. Here are the ones used by this repo:

```
ZohoMail.accounts.READ,ZohoMail.messages.READ,ZohoMail.messages.CREATE,
ZohoCliq.Channels.READ,ZohoCliq.Channels.CREATE,ZohoCliq.Webhooks.CREATE,
ZohoProjects.portals.READ,ZohoProjects.projects.ALL,ZohoProjects.tasks.ALL,
ZohoSprints.teams.READ,ZohoSprints.sprints.ALL,ZohoSprints.items.ALL,
ZohoConnect.feeds.CREATE,ZohoConnect.groups.READ,ZohoConnect.groups.CREATE,
WorkDrive.workspace.READ,WorkDrive.files.ALL,WorkDrive.team.READ,
ZohoFlow.flows.READ,ZohoFlow.connections.READ,
ZohoLearn.portals.READ,ZohoLearn.courses.ALL,ZohoLearn.enrollments.ALL
```

Paste the entire comma-separated list when prompted in Step 3.

---

## Step 3 — Get the authorization code

### Option A — Self Client (easiest, your account only)

1. In the API Console, open your client → **Self Client** tab.
2. Paste the scope list from Step 2 into the **Scope** field.
3. Set duration to **10 minutes**.
4. Click **Generate** → copy the **Grant Token** shown.
5. Skip to Step 4 and use this as `GRANT_CODE`.

### Option B — Authorization URL (for any user)

Build this URL (replace the placeholders) and open it in a browser:

```
https://accounts.zoho.com/oauth/v2/auth
  ?response_type=code
  &client_id=YOUR_CLIENT_ID
  &scope=ZohoMail.accounts.READ,ZohoMail.messages.READ,...
  &redirect_uri=http://localhost:8000/callback
  &access_type=offline
  &prompt=consent
```

After you approve, Zoho redirects to:

```
http://localhost:8000/callback?code=XXXXXXX&location=us&accounts-server=...
```

Copy the value of `code=` — that is your `GRANT_CODE`.

---

## Step 4 — Exchange the grant code for tokens

Run this `curl` command (or use the Python helper below):

```bash
curl -X POST "https://accounts.zoho.com/oauth/v2/token" \
  -d "grant_type=authorization_code" \
  -d "client_id=YOUR_CLIENT_ID" \
  -d "client_secret=YOUR_CLIENT_SECRET" \
  -d "redirect_uri=http://localhost:8000/callback" \
  -d "code=GRANT_CODE"
```

You will receive:

```json
{
  "access_token": "1000.xxxx",
  "refresh_token": "1000.yyyy",
  "token_type": "Bearer",
  "expires_in": 3600
}
```

> The **access token** expires in 1 hour.  
> The **refresh token** never expires unless revoked — **guard it carefully**.

### Python helper (alternative to curl)

```python
import requests

resp = requests.post("https://accounts.zoho.com/oauth/v2/token", params={
    "grant_type": "authorization_code",
    "client_id": "YOUR_CLIENT_ID",
    "client_secret": "YOUR_CLIENT_SECRET",
    "redirect_uri": "http://localhost:8000/callback",
    "code": "GRANT_CODE",
})
print(resp.json())
```

---

## Step 5 — Save the tokens securely

```bash
cp .env.example .env
```

Open `.env` and fill in:

```ini
ZOHO_CLIENT_ID=your_client_id
ZOHO_CLIENT_SECRET=your_client_secret
ZOHO_REFRESH_TOKEN=1000.yyyy...   # from Step 4
```

Then lock the file permissions so only your user can read it:

```bash
chmod 600 .env
```

---

## How tokens are stored at runtime

The `zoho_auth/oauth.py` module:

1. Reads `ZOHO_CLIENT_ID`, `ZOHO_CLIENT_SECRET`, `ZOHO_REFRESH_TOKEN` from `.env`.
2. On first call, exchanges the refresh token for an access token and caches it **in memory** (fastest).
3. Optionally persists the token to a local file specified by `ZOHO_TOKEN_FILE` (defaults to `.tokens/zoho.json`).
4. That file is written with **`chmod 600`** (owner read/write only) automatically.
5. On subsequent calls within the same process the cached token is reused until 30 seconds before it expires, then refreshed automatically.

```
.tokens/
└── zoho.json    ← chmod 600, git-ignored
```

Add `.tokens/` to your `.gitignore` to ensure these files are never committed.

---

## Security checklist

- [ ] `.env` is in `.gitignore` (never commit credentials)
- [ ] `.tokens/` is in `.gitignore`
- [ ] `.env` has `chmod 600`
- [ ] Refresh token is stored only in `.env` and `.tokens/zoho.json` (not hardcoded)
- [ ] Scopes are limited to what you actually need
- [ ] If a token is compromised: revoke it at <https://api-console.zoho.com/> → **Token Management**

---

## Revoking a token

```bash
curl -X POST "https://accounts.zoho.com/oauth/v2/token/revoke?token=YOUR_REFRESH_TOKEN"
```

After revocation, generate a new refresh token by repeating Steps 3–4.

---

## Data-centre note

If your Zoho account is **not** in the US, change `ZOHO_ACCOUNTS_DOMAIN` in `.env`:

| Region | Domain |
|--------|--------|
| US | `zoho.com` (default) |
| EU | `zoho.eu` |
| India | `zoho.in` |
| Australia | `zoho.com.au` |
| Japan | `zoho.jp` |
| Canada | `zohocloud.ca` |
