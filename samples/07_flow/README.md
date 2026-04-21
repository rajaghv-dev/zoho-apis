# Sample 07 — Zoho Flow

## Note on Flow's API surface

Zoho Flow does **not** expose a public management API for creating or editing flows programmatically. What IS available:

| Feature | Description |
|---------|-------------|
| **Incoming webhooks** | Trigger any flow that has a Webhook trigger by POSTing to its secret URL |
| **Outgoing webhooks** | Flow calls your endpoint — the sample explains how to receive those |
| **Read flows/connections** | List existing flows and connections if scope is granted |
| **Enable/disable flows** | Toggle flow state via API |

## Required scopes

```
ZohoFlow.flows.READ
ZohoFlow.connections.READ
```

## Environment variables

| Variable | Description |
|----------|-------------|
| `ZOHO_FLOW_ORG_ID` | Your Zoho org ID |
| `ZOHO_FLOW_WEBHOOK_URL` | Full webhook URL from a Flow trigger (no auth needed) |

## API coverage (8 operations)

| # | Operation | Notes |
|---|-----------|-------|
| 1 | List organisations | Zoho-wide orgs API |
| 2 | List flows | Requires ZohoFlow.flows.READ |
| 3 | Get flow details | Returns trigger type, config |
| 4 | Get flow executions | History of runs |
| 5 | List connections | App connections in the org |
| 6 | Enable/disable flow | Toggle a flow on or off |
| 7 | Trigger webhook (with retry) | POST to a Webhook-trigger URL |
| 8 | Trigger webhook — batch event | Second example payload |

## Run

```bash
python samples/07_flow/flow_sample.py
```
