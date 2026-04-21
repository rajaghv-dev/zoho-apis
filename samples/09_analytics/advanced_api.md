# Zoho Analytics — Advanced API Reference

> Covers Variables, Email Schedules, Publishing/Embedding, Slideshows, AutoML, Bulk Import/Export, Groups, and more — not fully shown in the main sample.
> Base URL: `https://analyticsapi.zoho.com/restapi/v2`
> All requests require header: `ZANALYTICS-ORGID: {orgId}`

---

## Variables

Variables are named parameters you can reference in formulas and filters.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workspaces/{wsId}/variables` | List all variables |
| POST | `/workspaces/{wsId}/variables` | Create variable |
| GET | `/workspaces/{wsId}/variables/{varId}` | Get variable details |
| PUT | `/workspaces/{wsId}/variables/{varId}` | Update variable |
| DELETE | `/workspaces/{wsId}/variables/{varId}` | Delete variable |

**Create body:**
```json
{"CONFIG": "{\"variableName\": \"StartDate\", \"dataType\": \"DateTime\", \"defaultValue\": \"2024-01-01\"}"}
```

---

## Email Schedules

Automate periodic report delivery to a list of recipients.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workspaces/{wsId}/emailschedules` | List all schedules in workspace |
| POST | `/workspaces/{wsId}/views/{viewId}/emailschedules` | Create schedule for a view |
| PUT | `/workspaces/{wsId}/views/{viewId}/emailschedules/{schedId}` | Update schedule |
| DELETE | `/workspaces/{wsId}/views/{viewId}/emailschedules/{schedId}` | Delete schedule |
| POST | `/workspaces/{wsId}/views/{viewId}/emailschedules/{schedId}/trigger` | Send immediately |
| PUT | `/workspaces/{wsId}/views/{viewId}/emailschedules/{schedId}/status` | Enable/disable |

**Create body example:**
```json
{
  "CONFIG": "{\"scheduleName\": \"Weekly Sales\", \"frequency\": \"WEEKLY\", \"dayOfWeek\": \"MONDAY\", \"time\": \"09:00\", \"recipients\": [\"user@example.com\"], \"exportType\": \"PDF\"}"
}
```

---

## Publishing & Embedding

Share reports publicly, via private link, or embedded in apps.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workspaces/{wsId}/views/{viewId}/publish` | Get public share URL |
| GET | `/workspaces/{wsId}/views/{viewId}/publish/embed` | Get embed code URL |
| GET | `/workspaces/{wsId}/views/{viewId}/publish/privatelink` | Get private link URL |
| POST | `/workspaces/{wsId}/views/{viewId}/publish/privatelink` | Create private link |
| DELETE | `/workspaces/{wsId}/views/{viewId}/publish/privatelink` | Remove private link |
| POST | `/workspaces/{wsId}/views/{viewId}/publish/public` | Make view public |
| DELETE | `/workspaces/{wsId}/views/{viewId}/publish/public` | Remove public access |
| GET | `/workspaces/{wsId}/views/{viewId}/publish/config` | Get publish configuration |
| PUT | `/workspaces/{wsId}/views/{viewId}/publish/config` | Update publish configuration |

---

## Slideshows

Create auto-playing sequences of reports for presentations.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workspaces/{wsId}/slides` | List slideshows in workspace |
| POST | `/workspaces/{wsId}/slides` | Create slideshow |
| GET | `/workspaces/{wsId}/slides/{slideId}` | Get slideshow details |
| PUT | `/workspaces/{wsId}/slides/{slideId}` | Update slideshow |
| DELETE | `/workspaces/{wsId}/slides/{slideId}` | Delete slideshow |
| GET | `/workspaces/{wsId}/slides/{slideId}/publish` | Get slideshow URL |

---

## Aggregate Formulas

Workspace-level KPI metrics (summations, averages, etc.) displayed in dashboards.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workspaces/{wsId}/views/{viewId}/aggregateformulas` | List formulas for a view |
| GET | `/workspaces/{wsId}/aggregateformulas` | List all workspace formulas |
| GET | `/workspaces/{wsId}/aggregateformulas/{formulaId}/dependents` | Dependent views |
| GET | `/workspaces/{wsId}/aggregateformulas/{formulaId}/value` | Calculated value |
| POST | `/workspaces/{wsId}/views/{viewId}/aggregateformulas` | Create formula |
| PUT | `/workspaces/{wsId}/views/{viewId}/aggregateformulas/{formulaId}` | Update formula |
| DELETE | `/workspaces/{wsId}/views/{viewId}/aggregateformulas/{formulaId}` | Delete formula |
| POST | `/workspaces/{wsId}/views/{viewId}/formulas/copy` | Copy formulas to another workspace |

---

## AutoML

Train and deploy machine-learning models from your Analytics data.

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/automl/analysis` | List all AutoML analyses in org |
| GET | `/automl/workspaces/{wsId}/analysis` | Analyses in workspace |
| GET | `/automl/workspaces/{wsId}/analysis/{analysisId}` | Analysis details |
| POST | `/automl/workspaces/{wsId}/analysis` | Create AutoML analysis |
| GET | `/automl/workspaces/{wsId}/analysis/{analysisId}/models/{modelId}/deployments` | Model deployment info |

**Create body:**
```json
{
  "CONFIG": "{\"analysisName\": \"Revenue Forecast\", \"viewId\": \"<tableId>\", \"targetColumn\": \"Revenue\", \"type\": \"REGRESSION\"}"
}
```

---

## Bulk Import (asynchronous)

For large datasets; returns a job ID you poll for completion.

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/bulk/workspaces/{wsId}/data` | Create async import job (new table) |
| POST | `/bulk/workspaces/{wsId}/views/{viewId}/data` | Create async import job (existing table) |
| POST | `/bulk/workspaces/{wsId}/data/batch` | Batch import (new table, send in chunks) |
| POST | `/bulk/workspaces/{wsId}/views/{viewId}/data/batch` | Batch import (existing table) |
| GET | `/bulk/workspaces/{wsId}/importjobs/{jobId}` | Poll import job status |

---

## Bulk Export (asynchronous)

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/bulk/workspaces/{wsId}/data` | Create async export from SQL query |
| GET | `/bulk/workspaces/{wsId}/views/{viewId}/data` | Create async export from view |
| GET | `/bulk/workspaces/{wsId}/exportjobs/{jobId}` | Poll export job status |
| GET | `/bulk/workspaces/{wsId}/exportjobs/{jobId}/data` | Download exported file |

---

## Datasource Management

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workspaces/{wsId}/views/{viewId}/datasources` | List datasources for view |
| PUT | `/workspaces/{wsId}/datasource/{datasourceId}` | Update connection settings |
| POST | `/workspaces/{wsId}/datasource/{datasourceId}/sync` | Manually sync datasource |
| POST | `/workspaces/{wsId}/views/{viewId}/sync` | Refetch data for a view |

---

## Auto-Analysis

Let Analytics auto-generate reports from a table.

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/workspaces/{wsId}/views/{viewId}/autoanalyse` | Auto-generate reports for a table |
| POST | `/workspaces/{wsId}/views/{viewId}/columns/{colId}/autoanalyse` | Auto-generate for a column |
| POST | `/workspaces/{wsId}/views/{viewId}/similarviews` | Create reports modelled on another table |

---

## View & Workspace Operations

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/workspaces/{wsId}/views/{viewId}/saveas` | Duplicate a view |
| POST | `/workspaces/{src}/views/copy` | Copy views between workspaces |
| PUT | `/workspaces/{wsId}/views/movetofolder` | Move views into a folder |
| GET | `/recentviews` | Recently accessed views (all workspaces) |
| GET | `/workspaces/{wsId}/trash` | Views in trash |
| POST | `/workspaces/{wsId}/trash/{viewId}` | Restore from trash |
| DELETE | `/workspaces/{wsId}/trash/{viewId}` | Permanently delete |
| POST | `/workspaces/{wsId}` | Copy workspace (with `ZANALYTICS-DEST-ORGID` header) |
| POST | `/workspaces/{wsId}/favorite` | Mark workspace as favourite |
| DELETE | `/workspaces/{wsId}/favorite` | Remove from favourites |
| POST | `/workspaces/{wsId}/default` | Set as default workspace |
| GET | `/workspaces/{wsId}/template/data` | Export workspace as ZIP template |
| POST | `/workspaces/{wsId}/wlaccess` | Enable white-label access |

---

## User & Group Management

### Org-level

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/users` | List all org users |
| POST | `/users` | Add users |
| DELETE | `/users` | Remove users |
| PUT | `/users/active` | Activate users |
| PUT | `/users/inactive` | Deactivate users |
| PUT | `/users/role` | Change user role |

### Workspace-level

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workspaces/{wsId}/users` | List workspace users |
| POST | `/workspaces/{wsId}/users` | Add users |
| DELETE | `/workspaces/{wsId}/users` | Remove users |
| PUT | `/workspaces/{wsId}/users/status` | Update user status |
| PUT | `/workspaces/{wsId}/users/role` | Change workspace role |
| POST | `/workspaces/{wsId}/admins` | Add workspace admins |
| DELETE | `/workspaces/{wsId}/admins` | Remove workspace admins |

### Groups

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workspaces/{wsId}/groups` | List groups |
| POST | `/workspaces/{wsId}/groups` | Create group |
| GET | `/workspaces/{wsId}/groups/{groupId}` | Get group |
| PUT | `/workspaces/{wsId}/groups/{groupId}` | Rename group |
| DELETE | `/workspaces/{wsId}/groups/{groupId}` | Delete group |
| POST | `/workspaces/{wsId}/groups/{groupId}/members` | Add members |
| DELETE | `/workspaces/{wsId}/groups/{groupId}/members` | Remove members |

---

## Sharing

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/workspaces/{wsId}/share` | Get all sharing details for workspace |
| POST | `/workspaces/{wsId}/views/share` | Share views with users |
| PUT | `/workspaces/{wsId}/views/share` | Update sharing permissions |
| DELETE | `/workspaces/{wsId}/views/share` | Revoke sharing |

---

## Lookup Relationships

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/workspaces/{wsId}/views/{viewId}/columns/{colId}/lookup` | Create lookup (join) |
| DELETE | `/workspaces/{wsId}/views/{viewId}/columns/{colId}/lookup` | Remove lookup |

---

## Dashboards

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/dashboards` | All accessible dashboards |
| GET | `/dashboards/owned` | Owned dashboards |
| GET | `/dashboards/shared` | Shared dashboards |

---

## Metadata & Column Dependents

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/metadetails` | Workspace or view metadata |
| GET | `/workspaces/{wsId}/views/{viewId}/dependents` | Views dependent on this view |
| GET | `/workspaces/{wsId}/views/{viewId}/importdetails` | Last import details |
| GET | `/workspaces/{wsId}/views/{viewId}/columns/{colId}/dependents` | Column dependents |

---

## Subscription & Resources

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/subscription` | Plan details and limits |
| GET | `/resources` | Current usage (rows, workspaces, etc.) |
