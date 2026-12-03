"""Recalculate marketing campaign performance with Python's standard library."""
import argparse
import csv
import json
from collections import defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path


def ratio(numerator, denominator, multiplier=1):
    return float(numerator / denominator * multiplier) if denominator else None


def analyze(input_path, output_dir):
    with input_path.open(encoding='utf-8-sig', newline='') as handle:
        reader = csv.DictReader(handle)
        required = {'CampaignID', 'CampaignName', 'StartDate', 'EndDate', 'Channel',
                    'Spend', 'LeadsGenerated', 'Conversions', 'RevenueGenerated', 'Clicks', 'Impressions'}
        if required.difference(reader.fieldnames or []):
            raise ValueError('Missing required campaign columns.')
        rows = list(reader)
    if not rows:
        raise ValueError('No campaign records.')
    groups = defaultdict(list)
    ids = set()
    for line, row in enumerate(rows, start=2):
        if any(not row[field].strip() for field in required):
            raise ValueError(f'Missing value at CSV line {line}')
        if row['CampaignID'] in ids:
            raise ValueError(f'Duplicate campaign ID at CSV line {line}')
        ids.add(row['CampaignID'])
        start, end = date.fromisoformat(row['StartDate']), date.fromisoformat(row['EndDate'])
        if end < start:
            raise ValueError(f'End date precedes start at CSV line {line}')
        for field in ['Spend', 'RevenueGenerated']:
            row[field] = Decimal(row[field])
            if not row[field].is_finite() or row[field] < 0:
                raise ValueError(f'Invalid {field} at CSV line {line}')
        for field in ['LeadsGenerated', 'Conversions', 'Clicks', 'Impressions']:
            row[field] = int(row[field])
            if row[field] < 0:
                raise ValueError(f'Negative {field} at CSV line {line}')
        if row['Spend'] <= 0 or row['Conversions'] > row['LeadsGenerated']:
            raise ValueError(f'Invalid spend or lead/conversion relationship at line {line}')
        if row['Clicks'] > row['Impressions']:
            raise ValueError(f'Clicks exceed impressions at line {line}')
        row['Month'] = start.strftime('%Y-%m')
        rate = Decimal(row['Conversions']) / row['LeadsGenerated'] if row['LeadsGenerated'] else None
        row['Flagged'] = row['LeadsGenerated'] >= 3752 and rate is not None and rate <= Decimal('0.08424449')
        for dimension, segment in [('Channel', row['Channel']), ('Theme', row['CampaignName']), ('Month', row['Month'])]:
            groups[(dimension, segment)].append(row)

    def summarize(records):
        spend = sum((r['Spend'] for r in records), Decimal(0))
        revenue = sum((r['RevenueGenerated'] for r in records), Decimal(0))
        leads = sum(r['LeadsGenerated'] for r in records)
        conversions = sum(r['Conversions'] for r in records)
        clicks = sum(r['Clicks'] for r in records)
        impressions = sum(r['Impressions'] for r in records)
        event_only = all(r['Channel'] == 'Event' for r in records)
        digital_spend = sum((r['Spend'] for r in records if r['Channel'] != 'Event'), Decimal(0))
        return {'campaigns': len(records), 'spend': float(spend), 'revenue': float(revenue),
                'revenue_less_spend': float(revenue - spend), 'roi_pct': ratio(revenue - spend, spend, 100),
                'leads': leads, 'conversions': conversions, 'lead_to_sale_pct': ratio(conversions, leads, 100),
                'cpa': ratio(spend, conversions), 'clicks': clicks, 'impressions': impressions,
                'ctr_pct': None if event_only else ratio(clicks, impressions, 100),
                'cpc': None if event_only else ratio(digital_spend, clicks),
                'positive_revenue_less_spend_campaigns': sum(r['RevenueGenerated'] > r['Spend'] for r in records),
                'flagged_campaigns': sum(r['Flagged'] for r in records)}

    total = summarize(rows)
    segments = {dimension: [] for dimension in ['Channel', 'Theme', 'Month']}
    for (dimension, segment), records in sorted(groups.items()):
        segments[dimension].append({'segment': segment, **summarize(records)})
    for dimension, records in segments.items():
        if sum(r['campaigns'] for r in records) != len(rows):
            raise ValueError(f'Campaign count reconciliation failed: {dimension}')
        if abs(sum(r['spend'] for r in records) - total['spend']) > 0.00001:
            raise ValueError(f'Spend reconciliation failed: {dimension}')
        if abs(sum(r['revenue'] for r in records) - total['revenue']) > 0.00001:
            raise ValueError(f'Revenue reconciliation failed: {dimension}')

    channels = segments['Channel']
    best = sorted(channels, key=lambda c: (-c['roi_pct'], c['segment']))[0]['segment']
    scenario_channels = []
    projected_revenue = 0
    for channel in channels:
        budget = channel['spend'] * 0.9 + (total['spend'] * 0.1 if channel['segment'] == best else 0)
        projected = budget * channel['revenue'] / channel['spend']
        scenario_channels.append({'channel': channel['segment'], 'current_spend': channel['spend'],
                                  'recommended_spend': budget, 'change': budget - channel['spend'],
                                  'projected_revenue': projected})
        projected_revenue += projected
    if abs(sum(c['recommended_spend'] for c in scenario_channels) - total['spend']) > 0.00001:
        raise ValueError('Scenario budget does not reconcile.')
    summary = {**total, 'unique_campaign_ids': len(ids), 'observed_start_months': len(segments['Month']),
               'date_start_min': min(r['StartDate'] for r in rows),
               'date_start_max': max(r['StartDate'] for r in rows),
               'date_end_max': max(r['EndDate'] for r in rows),
               'flagged_social_campaigns': sum(r['Flagged'] and r['Channel'] == 'Social Media' for r in rows),
               'best_channel': best, 'projected_revenue': projected_revenue,
               'conservative_roi_pct': (projected_revenue * .9 / total['spend'] - 1) * 100,
               'projected_roi_pct': (projected_revenue / total['spend'] - 1) * 100,
               'optimistic_roi_pct': (projected_revenue * 1.1 / total['spend'] - 1) * 100,
               'reconciliation': 'passed',
               'note': 'Revenue-based ROI excludes product and operating costs. Budget scenarios assume historical channel returns persist.'}
    output_dir.mkdir(parents=True, exist_ok=True)
    for dimension, records in segments.items():
        with (output_dir / f'{dimension.lower()}-summary.csv').open('w', encoding='utf-8', newline='') as handle:
            writer = csv.DictWriter(handle, fieldnames=list(records[0]))
            writer.writeheader()
            writer.writerows(records)
    with (output_dir / 'budget-scenario.csv').open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=list(scenario_channels[0]))
        writer.writeheader()
        writer.writerows(scenario_channels)
    (output_dir / 'summary.json').write_text(json.dumps(summary, indent=2) + '\n', encoding='utf-8')
    return summary, segments, rows, scenario_channels


if __name__ == '__main__':
    base = Path(__file__).resolve().parent
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--input', type=Path, default=base / 'campaigns.csv')
    parser.add_argument('--output', type=Path, default=base / 'analysis' / 'output')
    args = parser.parse_args()
    summary, _, _, _ = analyze(args.input, args.output)
    print(json.dumps(summary, indent=2))
