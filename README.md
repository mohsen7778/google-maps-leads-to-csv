# Google Maps Scraper to CSV and Google Sheets (Python + n8n)

[![Python 3.10+](https://img.shields.io/badge/python-3.10%2B-blue?logo=python&logoColor=white)](https://www.python.org/)
[![MIT License](https://img.shields.io/badge/license-MIT-green)](LICENSE)
[![Tests](https://github.com/mohsen7778/google-maps-leads-to-csv/actions/workflows/test.yml/badge.svg)](https://github.com/mohsen7778/google-maps-leads-to-csv/actions/workflows/test.yml)
[![Apify Actor](https://img.shields.io/badge/Apify-Google%20Maps%20Scraper-00a67d)](https://apify.com/astruxlabs/google-maps-scraper)

Export fresh local business leads from Google Maps every week without merging spreadsheets, cleaning duplicate rows, or setting up a Google Maps API key.

This companion repo pairs a zero dependency Python CLI and a ready to import n8n workflow with [Astruxlabs' Google Maps Scraper on Apify](https://apify.com/astruxlabs/google-maps-scraper). Each run tracks what you already saved by Place ID and only writes businesses new to your list.

**[Try the Actor without Python](https://console.apify.com/actors/vlJSxASBVNcxQGXyY/input)** · **[Sample CSV](examples/run-2.csv)** · **[n8n Google Sheets workflow](n8n/README.md)** · **[Pricing](https://apify.com/astruxlabs/google-maps-scraper/pricing)**

![Google Maps leads deduplication workflow from search query through Apify scraper and Place ID check to CSV or Google Sheets](assets/workflow.svg)

## Sample CSV output

Here are three rows from the Austin electrician sample in [`examples/run-2.csv`](examples/run-2.csv), trimmed for readability:

| title | city | category | address | phone | rating | reviewCount | website |
| :--- | :--- | :--- | :--- | :--- | ---: | ---: | :--- |
| U.S. Electric Contractors | Austin | Electrician | 1515 E Cesar Chavez St Ste 100, Austin, TX 78702 | (512) 737-8284 | 5 | 278 | http://uselectriccontractors.com/ |
| Max electrical services | Austin | Electrician | 6503 Brushy Ridge Cove, Austin, TX 78744 | (512) 825-4371 | 4.7 | 58 | http://maxelectricalservices.com/ |
| Dunman Electric | Austin | Electrician | 3327 W Slaughter Ln, Austin, TX 78748 | (512) 280-8847 | 4.5 | 139 | https://dunmanelectric.com/ |

That preview shows 8 of the 10 Python CLI columns so the table fits comfortably on screen. Both example CSV files also contain `placeId` and `mapsUrl`. For the n8n Google Sheets columns (`email`, `status`, and `scrapedAt`), see [`n8n/README.md`](n8n/README.md#output-tables). For all 47 fields the scraper itself can return, see [Full Apify Actor dataset](#full-apify-actor-dataset-47-fields).

## Try the offline deduplication demo

Requires Python 3.10 or newer. No `pip install` and no Apify account needed.

```bash
git clone https://github.com/mohsen7778/google-maps-leads-to-csv.git
cd google-maps-leads-to-csv
python3 leads.py --demo
```

The demo splits 10 saved Austin electrician listings across two overlapping CSV files. [`examples/run-1.csv`](examples/run-1.csv) holds the first 6 rows and [`examples/run-2.csv`](examples/run-2.csv) holds the last 6, with **Bryant AC & Electric** and **Terrapin Electric** appearing in both.

Open the generated `demo.csv` and you will only see the 4 new listings:

1. U.S. Electric Contractors
2. Max electrical services
3. A-One Electric
4. Dunman Electric

Move or delete `demo.csv` before running the demo again. The script refuses to overwrite existing files.

## Export live Google Maps leads with Python

Create an Apify token in [Apify Integrations](https://console.apify.com/settings/integrations). In Bash, read it from a hidden prompt so it never lands in shell history:

```bash
read -rsp 'Apify token: ' APIFY_TOKEN; export APIFY_TOKEN; echo
python3 leads.py --live --query 'electrician' --city 'Austin, TX' --country us
```

The script writes a timestamped `new-leads-*.csv` file you can open in Excel or import into Google Sheets. Any cell starting with `=`, `+`, `-`, or `@` gets a leading apostrophe so spreadsheets treat international phone numbers and text values safely.

Prefer a no code UI? Open the [Actor in Apify Console](https://console.apify.com/actors/vlJSxASBVNcxQGXyY/input), set **Max results** to **5**, and turn on **Skip previously collected businesses**.

## Send new leads to Google Sheets with n8n

If you live in Google Sheets instead of local CSV files, use the included [weekly n8n workflow](n8n/README.md).

* Reads existing Place IDs from an **All Leads** tab before writing.
* Calls the Apify Google Maps Scraper with repeat history enabled.
* Filters out duplicates and blank Place IDs automatically.
* Tags every new row with a `status` (`Hot Leads`, `Call Only`, `No Website`, or `Other`) and outputs a **Build Run Summary** item with skip counts.
* Ships with the Monday schedule turned off so you can test manually first.

The **All Leads** sheet uses 10 columns: `placeId`, `name`, `address`, `phone`, `email`, `website`, `rating`, `reviews`, `status`, and `scrapedAt`. Full column mappings, status rules, and run summary fields are documented in [`n8n/README.md`](n8n/README.md#output-tables).

## Exported CSV columns

| Column | What it contains |
| :--- | :--- |
| `title` | Business name from Google Maps |
| `city` | City name |
| `placeId` | Unique Google Place ID used for deduplication |
| `category` | Primary business category |
| `address` | Street address |
| `phone` | Listed phone number, when available |
| `website` | Business website URL, when available |
| `rating` | Star rating |
| `reviewCount` | Total review count |
| `mapsUrl` | Direct Google Maps link using `place_id` |

## Full Apify Actor dataset (47 fields)

The Python CLI and n8n workflow keep things lightweight by saving 10 columns each. Under the hood, [Astruxlabs' Google Maps Scraper on Apify](https://apify.com/astruxlabs/google-maps-scraper) returns up to **47 fields** per business when website enrichment is enabled:

| Group | Count | Fields returned |
| :--- | ---: | :--- |
| Core business and location | 18 | `placeId`, `title`, `category`, `address`, `countryCode`, `city`, `state`, `postalCode`, `queryText`, `phone`, `phoneE164`, `website`, `rating`, `reviewCount`, `mapsUrl`, `permanentlyClosed`, `temporarilyClosed`, `scrapedAt` |
| Contact and social enrichment | 11 | `primaryEmail`, `emailSourceUrl`, `mxValid`, `whatsappUrl`, `instagramUrl`, `facebookUrl`, `linkedinUrl`, `contactFormUrl`, `contactPageUrl`, `bookingUrl`, `leadership` |
| Tech stack and tracking checks | 7 | `cmsDetected`, `marketingTools`, `hasGA4`, `hasGoogleAnalytics`, `hasGtm`, `hasGoogleAds`, `hasMetaPixel` |
| Website audit and lead scoring | 11 | `websiteFetchStatus`, `websiteStatusCode`, `websiteFinalUrl`, `websiteType`, `websiteCondition`, `websiteConditionEvidence`, `websiteBusinessMatch`, `websiteConsistency`, `websiteOpportunityScore`, `opportunityEvidence`, `requiresManualVerification` |

In the Austin electrician sample dataset, those extra checks caught details like WordPress, Wix, and Joomla installs, HubSpot tracking, Google Tag Manager tags, missing meta descriptions, HTTP only sites, and social profiles (Instagram, Facebook, LinkedIn, and booking links).

| Output target | Columns kept | Extra enrichment |
| :--- | ---: | :--- |
| Python CLI (`leads.py`) | 10 | Off by default |
| n8n Google Sheets (`weekly-leads.json`) | 10 (adds `email`, `status`, `scrapedAt`) | Off by default |
| Apify Console JSON or CSV export | Up to 47 | Toggle **enrichWebsites** and **reviewInsights** |

Run the [Actor directly in Apify Console](https://console.apify.com/actors/vlJSxASBVNcxQGXyY/input) if you want the full enriched dataset without editing the script.

## Frequently asked questions

### Do I need a Google Maps API key?

No. Searches run through the [Astruxlabs Google Maps Scraper](https://apify.com/astruxlabs/google-maps-scraper) on Apify, so you never have to configure Google Cloud billing or Places API quotas.

### How do I avoid duplicate leads next week?

Repeat the command with the same Apify account, query, city, and country. The Actor stores your search history on Apify and skips familiar Place IDs before per place billing. Wait for each run to finish before starting the next one.

### What if I already have a CSV from another tool?

Pass `--previous old.csv` to the live command (repeat the flag for multiple files). Any CSV with a `placeId` column works. Note that local checks run after the Actor returns data, so local exclusions do not lower Apify usage. Rows without a Place ID are kept for manual review.

### Can it extract emails, social profiles, tech stack, or reviews?

Yes. The Actor supports website enrichment (emails, MX check, social links, booking links, CMS, GA4, Meta Pixel, GTM, Google Ads, and website opportunity scores) plus review insights. Both options stay turned off in [`leads.py`](leads.py) to keep test runs cheap, and `FIELDS` keeps only 10 columns unless you add more. See [Full Apify Actor dataset](#full-apify-actor-dataset-47-fields) or enable enrichment in Apify Console.

### Can I collect more than 5 results per run?

Yes. The CLI intentionally caps live runs at 5 results, 30 Maps requests, and a `$0.02` Actor charge ceiling so accidental tests stay cheap. Edit the `5` and `maxTotalChargeUsd` values in [`leads.py`](leads.py), or raise **Max results** directly in Apify Console when you are ready for larger batches.

### What does a search cost?

Live searches are billed by Apify; the offline demo is free. Check [live Actor pricing](https://apify.com/astruxlabs/google-maps-scraper/pricing) before scheduling recurring runs. If an HTTP request times out, check [Apify runs](https://console.apify.com/actors/runs) before retrying, because the dataset and search history may already have updated.

### Can I schedule weekly exports automatically?

On Linux cron, pass `APIFY_TOKEN` through the job environment and replace the path below. This runs every Monday at 09:00 in the server time zone:

```cron
0 9 * * 1 cd /path/to/google-maps-leads-to-csv && python3 leads.py --live --query electrician --city 'Austin, TX'
```

### Does this find newly opened businesses?

No. It flags listings that are new to your search history, not business opening dates.

## Development

Run the offline checks anytime:

```bash
python3 -m unittest -v
```

Please leave tokens and private customer data out of bug reports.

Built and maintained by [Astruxlabs](https://apify.com/astruxlabs/google-maps-scraper). Not affiliated with Google. Follow applicable platform terms, privacy rules, and outreach laws.
