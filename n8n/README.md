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

## Good to know

* **Two layers of deduplication.** The Actor skips businesses in its search history before per place billing. The workflow also checks your sheet and drops duplicate or blank Place IDs before appending. Sheet checks run after collection, so they protect your spreadsheet rather than lowering credits spent.
* **New to your list, not newly opened.** A fresh row means the business was missing from your history and sheet, not that it opened recently.
* **Avoid overlapping runs.** Let one search finish before starting the next.
* **Recovery after Sheets errors.** If Google Sheets fails after scraping, pull the dataset directly from [Apify runs](https://console.apify.com/actors/runs) instead of rerunning, because search history may already have moved forward. **Build Run Summary** counts rows prepared for writing, not confirmed saves.

Tested with an isolated n8n 1.123.112 import/export and offline deduplication checks. Live OAuth credentials and real spreadsheet writes are not covered by those checks.
