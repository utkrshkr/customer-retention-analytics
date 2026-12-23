"""Descriptive sensitivity checks. Buyers can appear in several snapshots."""
import pandas as pd
from math import sqrt
from pathlib import Path
from study import boundaries, CUTOFF

out = Path(__file__).resolve().parent/'outputs'
orders = pd.read_csv(out/'orders.csv')
rows = []
for day in pd.date_range(orders.purchased.min(), CUTOFF, freq='MS'):
    start, recent, cutoff, stop = boundaries(day.date())
    if start < orders.purchased.min() or stop > orders.purchased.max():
        continue
    history = orders[orders.purchased < cutoff]
    buyers = history.groupby('buyer').agg(last=('purchased','max'), invoices=('invoice','size'), gross=('gbp','sum'))
    buyers = buyers[buyers['last'] >= start].copy()
    buyers['segment'] = (buyers.invoices > 1).map({True:'Repeat',False:'Single'})
    buyers['recency'] = (buyers['last'] >= recent).map({True:'01-30 days',False:'31-90 days'})
    future = orders[orders.purchased.between(cutoff,stop,inclusive='left')]
    buyers['inactive'] = ~buyers.index.isin(future.buyer)
    cap = buyers.gross.quantile(.99)
    for (segment,recency), group in buyers.groupby(['segment','recency']):
        past = group.loc[group.inactive,'gross']
        rows.append([cutoff,segment,recency,len(group),len(past),100*len(past)/len(group),
                     group.gross.median(),past.sum(),past.median(),cap,past.clip(upper=cap).sum(),(group.gross>cap).sum()])
result = pd.DataFrame(rows,columns='cutoff segment recency buyers inactive inactive_pct median_gbp inactive_history_gbp inactive_median_gbp p99_gbp capped_history_gbp above_p99'.split())
result.round(2).to_csv(out/'sensitivity.csv',index=False)
last = result[result.cutoff==CUTOFF.isoformat()]
assert last.inactive.sum()==pd.read_csv(out/'segments.csv').inactive.sum()
# Approximate unpooled 95% Wald intervals for differences in independent proportions.
for segment, group in last.groupby('segment'):
    recent, older = group.sort_values('recency').itertuples()
    a,b = older.inactive/older.buyers, recent.inactive/recent.buyers
    margin = 1.96*sqrt(a*(1-a)/older.buyers + b*(1-b)/recent.buyers)
    print(segment, 'older minus recent, pp:', [round(100*x,2) for x in (a-b,a-b-margin,a-b+margin)])
print(last.round(2).to_string(index=False))
for col in ['inactive','inactive_history_gbp','capped_history_gbp']:
    print(col,result.loc[result.groupby('cutoff')[col].idxmax(),['segment','recency']].value_counts())
