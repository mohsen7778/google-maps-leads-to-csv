# Google Maps leads to CSV: skip businesses you already saved

Run the same local business search each week without merging spreadsheets. This Python CLI uses [Astruxlabs’ Google Maps Scraper on Apify](https://apify.com/astruxlabs/google-maps-scraper) to export listings new to your search history. It does **not** identify opening dates.

**[Try the Actor without Python](https://console.apify.com/actors/vlJSxASBVNcxQGXyY/input)** · [Sample CSV](examples/run-2.csv) · [Check live pricing](https://apify.com/astruxlabs/google-maps-scraper/pricing)

In Console, set **Max results** to **5** and enable **Skip previously collected businesses** before starting. Live searches are billed by Apify. The offline example needs no account.

## Send new Google Maps leads to Google Sheets with n8n

Prefer a spreadsheet? [Import the weekly n8n workflow](n8n/README.md) to check existing Place IDs before adding rows. The schedule starts disabled.

## Try the CSV comparison locally

Use Python 3.10 or newer. No pip install required.

```bash
git clone https://github.com/mohsen7778/google-maps-leads-to-csv.git
cd google-maps-leads-to-csv
python3 leads.py --demo
```

The examples split one saved New York dentist dataset into two overlapping files. They're not two independent searches. [The first file](examples/run-1.csv) ends with Ideal Smiles Dental. [The second](examples/run-2.csv) starts with that same Place ID. Open `demo.csv` and you'll see only **Smile Crafters - Far Rockaway** and **Island Family Dental**. Move the output before repeating the demo; the CLI won't overwrite files.

## Export Google Maps results with Python

Set `APIFY_TOKEN` using your [Apify account](https://console.apify.com/settings/integrations). In Bash, enter it at the hidden prompt rather than putting it in your command history:

```bash
read -rsp 'Apify token: ' APIFY_TOKEN; export APIFY_TOKEN; echo
python3 leads.py --live --query 'dentist' --city 'New York, NY' --country us
```

Open `new-leads-*.csv` in Excel or import it into Google Sheets. Each row has a name, city, Place ID, category, address, phone, website, rating, review count and Maps link where available. A leading apostrophe protects spreadsheet cells such as international phone numbers. Website enrichment and review extraction are off.

### How do I avoid duplicate leads next week?

Repeat the command with the same account, query, location and country. The Actor keeps search history on Apify from the first run. It skips familiar businesses before per-place billing. Let each run finish before starting another. A campaign can return no new rows without having covered the entire city.

### What if I already have a CSV from another tool?

Append `--previous old.csv` to the live command. Repeat the flag for multiple files. The file needs a `placeId` column. The CLI checks these IDs locally **after** the Actor runs, so local exclusions do not reduce charges. Rows without a Place ID are kept for manual review.

### What does a search cost?

The client requests up to five results, 30 Maps requests and a $0.02 Actor charge ceiling per live run. On Apify’s Free plan, 1,000 saved places cost $1 in place events at $0.001 each, plus start events at $0.00005 per GB (minimum one). Check current rates before scheduling. If a request times out, check [Apify runs](https://console.apify.com/actors/runs) for the dataset before retrying. The Actor may have saved results and updated history already.

### Can I schedule weekly exports?

For Linux cron, provide `APIFY_TOKEN` securely in the job environment and replace the directory below. This runs Mondays at 09:00 in the scheduler's time zone. Each execution can incur charges.

```cron
0 9 * * 1 cd /path/to/google-maps-leads-to-csv && python3 leads.py --live --query dentist --city 'New York, NY'
```

Run `python3 -m unittest` for offline checks. Report problems without including tokens or customer data.

Published by the Actor developer, Astruxlabs. Not affiliated with Google. Follow applicable terms, privacy rules and outreach laws.
