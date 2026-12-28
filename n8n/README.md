# Weekly Google Maps leads to Google Sheets with n8n

Back to the [main Python CLI and overview](../README.md).

This n8n workflow runs a weekly local business search using [Astruxlabs' Google Maps Scraper on Apify](https://apify.com/astruxlabs/google-maps-scraper), compares every result against the Place IDs already in your Google Sheet, and only appends new rows.

## Import the workflow

[Download `weekly-leads.json`](https://raw.githubusercontent.com/mohsen7778/google-maps-leads-to-csv/main/n8n/weekly-leads.json), open n8n, and pick **Import from File**. Leave the workflow inactive until you finish setup.

## Setup steps

1. **Create the sheet header.** Add a tab named **All Leads** to a Google Sheet and paste this tab separated row into `A1`:

```text
placeId	name	address	phone	email	website	rating	reviews	status	scrapedAt
```

2. **Connect Google Sheets.** Open **Read All Leads** and **Save All Leads**, pick the same Google Sheets OAuth2 credential, and paste your spreadsheet URL. Run the read node once by itself to verify permissions before spending any Apify credits.
3. **Connect Apify.** Pick the same Apify Bearer Auth credential on all four HTTP nodes. Runs use the paid [Google Maps Scraper](https://apify.com/astruxlabs/google-maps-scraper) (see [pricing](https://apify.com/astruxlabs/google-maps-scraper/pricing)) with a `$0.02` charge ceiling per run.
4. **Set your search.** In **Workflow Configuration**, update the US city and search query. Start with 1 to 5 results. Website enrichment stays off by default so email cells remain blank unless you turn it on.
5. **Test once manually.** Run the workflow, compare **Build Run Summary** with your sheet, and confirm the new rows look right before activating the schedule. The default trigger is Monday at 09:00 Asia/Kolkata; adjust the time zone in n8n if needed.

## Output tables

### All Leads Google Sheet columns

The **Save All Leads** node writes these 10 columns to the **All Leads** tab, matching existing rows on `placeId`:

| Sheet column | Source field in Apify output | Notes |
| :--- | :--- | :--- |
| `placeId` | `placeId` | Unique key used to skip duplicates |
| `name` | `title` | Business name |
| `address` | `address` | Street address |
| `phone` | `phone` or `phoneE164` | Falls back to `phoneE164` when `phone` is blank |
| `email` | `primaryEmail` or first item in `emails` | Blank unless `includeEnrichment` is `true` |
| `website` | `website` | Business website URL |
| `rating` | `rating` | Star rating, blank when missing |
| `reviews` | `reviewCount` | Total review count, blank when missing |
| `status` | Computed | Lead bucket assigned by **Deduplicate & Score Leads** |
| `scrapedAt` | `scrapedAt` | Timestamp from the scraper run |

### Lead status scoring

**Deduplicate & Score Leads** sets `status` using these rules in order:

| Status | Rule |
| :--- | :--- |
| `No Website` | No website, and has phone or email |
| `Hot Leads` | Has website, email, and phone |
| `Call Only` | Has website and phone, no email |
| `Other` | All other rows (such as website only, or no phone and email) |

### Build Run Summary output

After filtering, **Build Run Summary** outputs one JSON summary item with these fields:

| Field | What it counts |
| :--- | :--- |
| `totalScraped` | Non empty items returned by the Apify run |
| `totalNew` | Total rows selected to write (sum of `newLeadsByStatus`) |
| `sameRunDuplicatesSkipped` | Repeated Place IDs inside the same run |
| `sheetDuplicatesSkipped` | Place IDs already present in **All Leads** |
| `missingPlaceIdSkipped` | Items dropped because `placeId` was empty |
| `newLeadsByStatus` | Breakdown by `Hot Leads`, `Call Only`, `No Website`, and `Other` |

## Good to know

* **Two layers of deduplication.** The Actor skips businesses in its search history before per place billing. The workflow also checks your sheet and drops duplicate or blank Place IDs before appending. Sheet checks run after collection, so they protect your spreadsheet rather than lowering credits spent.
* **New to your list, not newly opened.** A fresh row means the business was missing from your history and sheet, not that it opened recently.
* **Avoid overlapping runs.** Let one search finish before starting the next.
* **Recovery after Sheets errors.** If Google Sheets fails after scraping, pull the dataset directly from [Apify runs](https://console.apify.com/actors/runs) instead of rerunning, because search history may already have moved forward. **Build Run Summary** counts rows prepared for writing, not confirmed saves.

Tested with an isolated n8n 1.123.112 import/export and offline deduplication checks. Live OAuth credentials and real spreadsheet writes are not covered by those checks.
