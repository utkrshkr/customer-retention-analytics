"""Run from any directory with Python. Data dates are as supplied."""
from datetime import timedelta
from study import CUTOFF, WINDOWS, boundaries
from pathlib import Path
from urllib.request import urlopen
from zipfile import ZipFile
from io import BytesIO
from hashlib import sha256
import sqlite3
import pandas as pd

root = Path(__file__).resolve().parent
out = root / 'outputs'
out.mkdir(exist_ok=True)
book = root / 'data' / 'Online Retail.xlsx'
book.parent.mkdir(exist_ok=True)
if not book.exists():
    print('Downloading public UCI workbook...')
    with urlopen('https://archive.ics.uci.edu/static/public/352/online+retail.zip', timeout=120) as response:
        book.write_bytes(ZipFile(BytesIO(response.read())).read(book.name))
if sha256(book.read_bytes()).hexdigest() != '43465a06f2ccf7c8b5bd2892bc7defb52f97487934fe93b16ae4c3936424676d':
    raise ValueError('Source changed. Check UCI workbook before reusing results.')
print('Reading 541,909 lines. This may take several minutes.')
d = pd.read_excel(book, dtype={'CustomerID':'Int64'})
audit = {'raw':len(d), 'missing_id':int(d.CustomerID.isna().sum())}
d = d.dropna(subset=['CustomerID']).copy()
d['InvoiceNo'] = d.InvoiceNo.astype(str)
cancel = d.InvoiceNo.str.upper().str.startswith('C')
audit['known_id_cancellations'] = int(cancel.sum())
d = d[~cancel]
audit['remaining_nonpositive'] = int(((d.Quantity<=0) | (d.UnitPrice<=0)).sum())
d = d[(d.Quantity>0) & (d.UnitPrice>0)].copy()
audit['eligible_lines'] = len(d)
assert sum(list(audit.values())[1:]) == audit['raw']
audit['exact_repeats_retained'] = int(d.duplicated().sum())
print(audit)
pd.Series(audit,name='lines').rename_axis('check_name').to_csv(out/'audit.csv')
# Preserve repeated lines because no line ID distinguishes split items from errors.
d['gross'] = d.Quantity * d.UnitPrice
orders = d.groupby(['CustomerID','InvoiceNo']).agg(day=('InvoiceDate','min'),gbp=('gross','sum')).reset_index()
orders.columns = ['buyer','invoice','purchased','gbp']
orders.purchased = orders.purchased.dt.strftime('%Y-%m-%d')
orders.gbp = orders.gbp.round(2)
assert orders.invoice.is_unique
orders.to_csv(out/'orders.csv',index=False)
# Derive all boundaries once. Reject cutoffs without complete observation.
start, recent, cutoff, stop90 = boundaries(CUTOFF)
if start < orders.purchased.min() or stop90 > orders.purchased.max():
    raise ValueError('Incomplete history or follow-up')
prior = orders[orders.purchased < cutoff]
base = prior.groupby('buyer').agg(last_day=('purchased','max'),invoices=('invoice','size'),gross_gbp=('gbp','sum'))
base = base[base.last_day >= start].copy()
base['gap_days'] = (pd.Timestamp(cutoff) - pd.to_datetime(base.last_day)).dt.days
base['segment'] = base.invoices.gt(1).map({True:'Repeat',False:'Single'})
base['recency'] = base.gap_days.le(30).map({True:'01-30 days',False:'31-90 days'})
for days in WINDOWS:
    stop = (CUTOFF + timedelta(days=days)).isoformat()
    future = orders[(orders.purchased >= cutoff) & (orders.purchased < stop)]
    base[f'back{days}'] = base.index.isin(future.buyer).astype(int)
assert (base.back30 <= base.back60).all() and (base.back60 <= base.back90).all()
base.gross_gbp = base.gross_gbp.round(2)
base.to_csv(out/'buyers.csv')
summary = base.groupby(['segment','recency']).agg(buyers=('back90','size'),returns90=('back90','sum'),gross_gbp=('gross_gbp','sum')).reset_index()
summary['inactive'] = summary.buyers-summary.returns90
summary['inactive_pct'] = (100*summary.inactive/summary.buyers).round(2)
summary.round(2).to_csv(out/'segments.csv',index=False)
print(summary.to_string(index=False))
print(f'Qualifying invoices: {len(orders):,} | Eligible buyers: {len(base):,}')
for days in WINDOWS:
    returned = int(base[f'back{days}'].sum())
    inactive = len(base) - returned
    print(f'{days} days: {returned:,} returned, {inactive:,} inactive ({inactive / len(base):.2%})')
with sqlite3.connect(':memory:') as conn:
    orders.to_sql('retail_orders',conn,index=False)
    params = pd.DataFrame([boundaries(CUTOFF)],columns=['start_day','recent_day','cutoff_day','stop_day'])
    params.to_csv(out/'settings.csv',index=False)
    params.to_sql('study_settings',conn,index=False)
    check = pd.read_sql((root/'sql'/'segments.sql').read_text(),conn)
    pd.testing.assert_frame_equal(summary[check.columns],check,check_dtype=False,rtol=0,atol=0.00001)
print('SQL totals agree with pandas.')
