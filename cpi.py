"""Reproduce the included CSV with Python 3. No packages or API key needed.
Pass --live to write a separate current snapshot and CSV. Dates are periods.
"""
import csv
from datetime import date
from decimal import Decimal
import json
from pathlib import Path
import sys
from urllib.request import urlopen
root = Path(__file__).resolve().parent
live = '--live' in sys.argv
path = root / ('inflation-live.json' if live else 'inflation-snapshot.json')
if live:
    with urlopen('https://gov.house/wp-json/gh/v1/series/inflation', timeout=20) as res:
        path.write_bytes(res.read())
obj = json.loads(path.read_text(encoding='utf-8'), parse_float=Decimal)
if obj['columns'] != ['date','All items','Core (ex. food and energy)'] or obj['unit'] != 'percent, 12-month change':
    raise ValueError('Check current column order and units before continuing.')
points = {date.fromisoformat(d):(a,b) for d,a,b in obj['points']}
assert len(points) == len(obj['points']) and all(d.day==1 for d in points)
d = min(points)
out = root / ('cpi-live.csv' if live else 'cpi.csv')
with out.open('w', encoding='utf-8', newline='') as stream:
    writer = csv.writer(stream)
    writer.writerow(['period','all_items_yoy_pct','core_yoy_pct','all_minus_core_pp','status'])
    while d <= max(points):
        a,b = points.get(d, (None,None))
        complete = a is not None and b is not None
        writer.writerow([d.isoformat(),a,b,format(a-b,'.2f') if complete else '', 'reported' if complete else 'missing'])
        d = date(d.year+(d.month==12),d.month%12+1,1)
print(out.name, obj['source']['name'], obj['page'], obj.get('notice') or '')
