"""Reproduce selected figures from the five GOV.HOUSE field guide study kits.
Python 3.10+ standard library. Read CSV files in memory, never run archive code.
"""
from collections import Counter, defaultdict
from decimal import Decimal
from itertools import combinations
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile
import argparse
import csv
import hashlib
import io
import json


def check(ok, label):
    if not ok:
        raise ValueError(label)


def records(raw, filename):
    with ZipFile(io.BytesIO(raw)) as z:
        info = z.getinfo('Research/' + filename + '.csv')
        check(info.file_size < 10_000_000, 'Unexpected file size')
        data = z.read(info).decode('utf-8-sig')
    return list(csv.DictReader(io.StringIO(data)))


def snap(raw):
    rows = [r for r in records(raw, 'SNAP-directory') if r['Included in 51-entry count'] == 'Yes']
    labels = Counter(r['First link under State Applications'] for r in rows)
    check(len(rows) == len({r['Code'] for r in rows}) == 51 and len(labels) == 4, 'Directory')
    print('US-01 | 51 entries |', dict(sorted(labels.items())))


def baskets(raw):
    rows = records(raw, 'Basket-study')
    total, categories = rows[-1], rows[:-1]
    check(total['Category'] == 'TOTAL' and len(categories) == 6, 'Basket categories')
    delta = []
    for key in 'AB':
        amounts = [Decimal(r[key + ' base USD']) for r in categories]
        changes = [v * Decimal(r['Dec 2024 to Dec 2025 CPI-U change (percent)']) / 100
                   for v, r in zip(amounts, categories)]
        check(sum(amounts) == 3000 and sum(changes) == Decimal(total[key + ' change USD']), 'Basket')
        delta.append(sum(changes))
    print(f'US-02 | A +${delta[0]:.2f} | B +${delta[1]:.2f} | gap ${delta[1]-delta[0]:.2f}')


def jobs(raw):
    rows = records(raw, 'Office-occupations')
    falling = [r for r in rows if int(r['Published numeric change 2025-35 (jobs)']) < 0]
    openings = [int(r['Projected average annual openings 2025-35']) for r in falling]
    check(len(rows) == 54 and len(falling) == 42 and min(openings) > 0, 'Occupations')
    print(f'US-03 | {len(falling)} of {len(rows)} declining | {sum(openings):,} annual openings in that group')


def prices(raw):
    rows = records(raw, 'Price-study')
    check(len(rows) == 6 and all((r['Setting'], r['Payer'], r['Plan']) ==
          ('outpatient', 'Aetna', 'Commercial') for r in rows), 'Price sample')
    for code in sorted({r['CPT'] for r in rows}):
        matched = [r for r in rows if r['CPT'] == code]
        check(len({r['Hospital'] for r in matched}) == len(matched) == 2, 'Hospital pair')
        a, b = sorted(matched, key=lambda r: r['Hospital'])
        print('US-04 |', code, '|', a['Hospital'], 'minus', b['Hospital'])
        for col in ('Discounted cash USD', 'Payer rate USD'):
            print(f'        {col}: {Decimal(a[col]) - Decimal(b[col]):+.2f}')


def counties(raw):
    rows = records(raw, 'CSI')
    summary = {r['profile']: r for r in records(raw, 'Summary') if r['scope'] == 'metro'}
    for profile in 'ABCD':
        area = defaultdict(list)
        selected = [r for r in rows if r['profile'] == profile]
        check(len(selected) == len({r['fips'] for r in selected}) == 3143, 'County coverage')
        for r in selected:
            if r['msa2023']:
                area[r['state'], r['msa2023']].append((Decimal(r['housing']), Decimal(r['spend'])))
        eligible = reversals = ties = 0
        for group in area.values():
            for a, b in combinations(group, 2):
                if a[0] == b[0]:
                    ties += 1
                    continue
                eligible += 1
                if (a[0] - b[0]) * (a[1] - b[1]) < 0:
                    reversals += 1
        check(eligible + ties == 2644 and eligible == int(summary[profile]['unequal_housing'])
              and reversals == int(summary[profile]['reversals']), 'County pairs ' + profile)
        print(f'US-05 | {profile} | {reversals}/{eligible} = {100*reversals/eligible:.2f}%')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--offline', type=Path, help='Directory holding US-01.zip through US-05.zip')
    args = parser.parse_args()
    kits = json.loads(Path(__file__).with_name('kits.json').read_text(encoding='utf-8'))
    for i, calculate in enumerate([snap, baskets, jobs, prices, counties], 1):
        kit = kits[f'US-{i:02}']
        if args.offline:
            raw = (args.offline / f'US-{i:02}.zip').read_bytes()
        else:
            with urlopen(kit['url'], timeout=30) as response:
                raw = response.read(8_000_000)
        check(hashlib.sha256(raw).hexdigest() == kit['sha256'],
              f'US-{i:02} study kit differs from the December 2026 edition. Review before using.')
        calculate(raw)
