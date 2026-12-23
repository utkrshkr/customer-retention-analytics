"""Generate a standalone browser report from the buyer table."""
from pathlib import Path
import pandas as pd
from study import CUTOFF, WINDOWS

root = Path(__file__).resolve().parent
df = pd.read_csv(root/'outputs/buyers.csv')
html = """<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Retail | Repurchase</title><style>
*{box-sizing:border-box}body{font:16px/1.5 system-ui;background:#f3f5f4;color:#143642;max-width:1100px;margin:auto;padding:3%}
header,section,.controls{display:flex;gap:12px;flex-wrap:wrap;align-items:center;justify-content:space-between}
header{font-size:13px;letter-spacing:2px;font-weight:700}h1{font: bold clamp(27px,4vw,42px)/1.12 Georgia;margin:22px 0 12px}
button{padding:8px 16px;border-radius:22px;border:1px solid #12665f;color:#15544f;background:white;font:inherit;cursor:pointer}
button[aria-pressed=true]{background:#12665f;color:white}section div{background:#fff;flex:1;min-width:130px;padding:14px;border-radius:10px}
strong{font-size:27px;display:block}article{background:white;border-radius:12px;padding:18px;margin:16px 0}
.row{display:grid;grid-template-columns:1.4fr 1.25fr 1fr 1fr;gap:16px;align-items:center;padding:12px;border-bottom:1px solid #dee6e6}
.top{font-weight:650;font-size:14px}.lead{background:#e1f1ed}.peak{color:#983d12;font-weight:bold}
.track{height:7px;background:#e2e8e7;border-radius:5px;margin-top:6px}.track i{background:#15796d;display:block;height:100%;border-radius:5px}
.peak i{background:#bb5524}small{display:block;font-size:14px}footer{font-size:14px;color:#425766}
@media(max-width:660px){.row{grid-template-columns:1fr 1fr;gap:10px}.top{display:none}article{padding:6px}.cell:before{content:attr(data-label);display:block;font-size:12px;color:#425766}}
</style><header>RETAIL / REPURCHASE <span>"""
html += CUTOFF.strftime('%d %b %Y').upper() + '</span></header><p>Buyers active in the prior 90 days. Select a follow-up window.</p><div class="controls"><div>'
for n in WINDOWS:
    html += f'<button aria-pressed="{str(n==90).lower()}" onclick="show({n},this)">{n} days</button> '
html += '</div></div>'
for n in WINDOWS:
    key = f'back{n}'
    lost = df[df[key]==0]
    m = df.groupby(['segment','recency']).size().to_frame('total')
    m['count'] = lost.groupby(['segment','recency']).size().reindex(m.index,fill_value=0)
    m['gross'] = lost.groupby(['segment','recency']).gross_gbp.sum().reindex(m.index,fill_value=0)
    m['rate'] = m['count']/m.total
    lead = m['count'].idxmax()
    peak = m.rate.idxmax()
    def label(pair):
        return ('Repeat' if pair[0]=='Repeat' else 'Single-invoice')+' buyers last seen '+pair[1].replace('01-','1–').replace('-','–')+' earlier'
    html += f"""<main id="d{n}" {'' if n==90 else 'hidden'}>
    <h1>{label(lead)} account for the most inactive buyers</h1>
    <p>{int(m.loc[lead,'count'])} of {len(lost):,} inactive buyers were in this group. {label(peak)} had the highest rate ({m.loc[peak,'rate']:.2%}).</p>
    <section><div>Eligible<strong>{len(df):,}</strong></div><div>Returned<strong>{len(df)-len(lost):,}</strong></div>
    <div>Inactive<strong>{len(lost):,}</strong></div><div>Inactive share<strong>{len(lost)/len(df):.2%}</strong></div></section>
    <article><div class="row top"><span>Prior invoices / gap</span><span>Inactivity rate</span><span>Inactive / eligible</span><span>Prior gross¹</span></div>"""
    for pair,r in m.sort_values('count',ascending=False).iterrows():
        html += f"""<div class="row {'lead' if pair==lead else ''}"><div><b>{pair[0]}</b><small>{pair[1]} earlier</small></div>
        <div data-label="Inactivity" class="cell {'peak' if pair==peak else ''}">{r.rate:.2%}<div class="track"><i style="width:{r.rate:.4%}"></i></div></div>
        <div class="cell" data-label="Inactive / eligible">{r['count']:.0f} / {r.total:.0f}</div>
        <div class="cell" data-label="Prior gross">£{r.gross:,.0f}</div></div>"""
    html += """</article></main>"""
html += """<footer>¹ Total observed gross purchases before the cutoff by buyers later inactive. This is historical spend, not lost revenue.
<p>Single = one invoice in observed history. Repeat = two or more. Gap = days from last purchase to cutoff.
Green row = largest inactive count. Orange = highest rate. Customers can return after the selected window.</p>
Source · D. Chen, UCI Online Retail, CC BY 4.0 · Filtered and aggregated.</footer>
<script>function show(n,b){document.querySelectorAll('main').forEach(a=>a.hidden=a.id!=='d'+n);document.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b))}</script></html>"""
(root/'dashboard.html').write_text(html,encoding='utf8')
