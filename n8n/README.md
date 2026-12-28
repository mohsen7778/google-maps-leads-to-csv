# Weekly Google Maps leads to Google Sheets with n8n

[Download the workflow JSON](https://raw.githubusercontent.com/mohsen7778/google-maps-leads-to-csv/main/n8n/weekly-leads.json) and choose **Import from File** in n8n. Leave it inactive until setup is complete.

1. Create a Google Sheet with a tab named **All Leads**. Paste this tab-separated line into A1:

```text
placeId	name	address	phone	email	website	rating	reviews	status	scrapedAt
```

2. In **Read All Leads** and **Save All Leads**, select the same Google Sheets OAuth2 credential and paste the spreadsheet URL. Execute the read node separately to check access before spending credits.
3. Select the same Apify Bearer Auth credential in all four HTTP nodes. This uses our [Google Maps Scraper](https://apify.com/astruxlabs/google-maps-scraper/pricing). Manual and scheduled runs are billable. The request sets a $0.02 charge ceiling per run.
4. In **Workflow Configuration**, edit the US city and query. Start with one to five results. Website enrichment is off, so expect blank email cells. Keep it off unless you want additional contact charges.
5. Run manually, compare **Build Run Summary** with the actual sheet and check the saved rows. Publish only when ready. The default schedule is Monday at 09:00 Asia/Kolkata. Do not overlap searches.

The Actor skips listings in its search history. The workflow also checks the sheet and removes repeated or missing Place IDs before writing. Sheet checks happen after billing. A new row means new to your list, not recently opened.

If Sheets fails after collection, recover the original dataset from Apify before starting again. Search history can advance even when the sheet write fails. The summary counts rows selected for writing, not confirmed saves.

Tested with an isolated n8n 1.123.112 import/export and offline deduplication checks. Live credentials and spreadsheet writes are not included in those tests.
