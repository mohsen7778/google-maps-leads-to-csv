import argparse
import csv
import json
import os
from datetime import datetime, timezone
from pathlib import Path
from urllib.request import Request, urlopen


FIELDS = 'title city placeId category address phone website rating reviewCount mapsUrl'.split()
API = 'https://api.apify.com/v2/acts/astruxlabs~google-maps-scraper/run-sync-get-dataset-items'


def payload(query, city, country, limit):
    return dict(searchStringsArray=[query], locationQuery=city, countryCode=country,
                maxResults=limit, maxRequests=30, skipPreviouslyCollected=True,
                reviewInsights=False, enrichWebsites=False, outputMode='flat')


def read(path):
    with path.open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        if 'placeId' not in (reader.fieldnames or []):
            raise ValueError(f'{path}: missing placeId column')
        return list(reader)


def demo():
    folder = Path(__file__).parent / 'examples'
    return delta(read(folder / 'run-2.csv'), {r['placeId'] for r in read(folder / 'run-1.csv')})


def cell(value):
    if isinstance(value, str) and value.lstrip().startswith(('=', '+', '-', '@')):
        return "'" + value
    return value


def delta(rows, seen):
    for row in rows:
        key = row.get('placeId')
        if not key or key not in seen:
            if key:
                seen.add(key)
            yield row


def main():
    parser = argparse.ArgumentParser(description='Export new Google Maps leads to CSV')
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--demo', action='store_true', help='offline CSV example')
    mode.add_argument('--live', action='store_true', help='start a billable Apify run')
    parser.add_argument('--query')
    parser.add_argument('--city')
    parser.add_argument('--country', default='us')
    parser.add_argument('--previous', type=Path, action='append', default=[])
    args = parser.parse_args()
    if args.demo:
        rows = list(demo())
        path = Path('demo.csv')
    else:
        token = os.getenv('APIFY_TOKEN')
        if not (token and args.query and args.city):
            parser.error('Set APIFY_TOKEN and supply --query and --city.')
        seen = {row['placeId'] for file in args.previous for row in read(file)}
        body = payload(args.query, args.city, args.country.lower(), 5)
        req = Request(API + '?maxTotalChargeUsd=0.02', json.dumps(body).encode(),
                      {'Authorization': 'Bearer ' + token, 'Content-Type': 'application/json'})
        with urlopen(req, timeout=310) as response:
            batch = json.load(response)
        if not isinstance(batch, list):
            raise ValueError('Expected an Apify dataset')
        rows = list(delta(batch, seen))
        stamp = datetime.now(timezone.utc).strftime('%Y-%m-%d-%H%M%S-%f')
        path = Path(f'new-leads-{stamp}.csv')
    with path.open('x', encoding='utf-8-sig', newline='') as f:
        writer = csv.DictWriter(f, FIELDS)
        writer.writeheader()
        for row in rows:
            writer.writerow({key: cell(row.get(key)) for key in FIELDS})
    print(f'{len(rows)} new listings written to {path}')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, OSError) as error:
        raise SystemExit(f'{error}. For live runs check Apify Console before retrying.')
