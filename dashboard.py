from pathlib import Path
import pandas as pd
root = Path(__file__).resolve().parent
df = pd.read_csv(root/'outputs/buyers.csv')
html = """<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Retail | Return visits</title><style>
body{margin:5% auto;padding:0 5%;max-width:880px;background:#f4f5ef;color:#163b39;font:16px/1.5 system-ui}
h1{font: bold clamp(31px,5vw,54px)/1.12 Georgia;margin:12px 0}small{letter-spacing:2px;font-weight:700}
button{font:inherit;padding:7px 14px;border-radius:25px;border:1px solid #245751;background:transparent;cursor:pointer;color:inherit}
button[aria-pressed=true]{background:#174842;color:white}
article{background:white;padding:4%;margin:22px 0;border-radius:16px}strong{font-size:32px;display:block}
section{display:flex;flex-wrap:wrap;gap:6%;padding-bottom:20px}p{color:#466460}
.row{padding:12px 0;border-top:1px solid #ddd}i{display:block;background:#14796c;height:10px;border-radius:5px}
.track{background:#e9eee7;margin:9px 0;border-radius:5px}b{color:#913b19}
</style><small>RETAIL ANALYTICS &nbsp; / &nbsp; 01 SEP 2011</small><h1>Who stopped buying?</h1>
<p>Buyers active in the prior 90 days. Choose how long to wait for another purchase.</p>"""
for n in (30,60,90):
    html += f'<button aria-pressed="{str(n==90).lower()}" onclick="show({n},this)">{n} days</button> '
for n in (30,60,90):
    k = f'back{n}'
    lost = len(df)-df[k].sum()
    html += f"""<article id="d{n}" {'' if n==90 else 'hidden'}><section>
    <div>Eligible<strong>{len(df):,}</strong></div><div>No purchase<strong>{lost:,}</strong></div>
    <div>Inactive share<strong>{lost/len(df):.2%}</strong></div></section>
    <small>INACTIVITY RATE BY GROUP</small>"""
    for (s,r),g in df.groupby(['segment','recency']):
        count = len(g)-g[k].sum()
        rate = count/len(g)
        html += f'<div class="row">{s} · {r} since purchase<div class="track"><i style="width:{rate:.4%}"></i></div><b>{rate:.2%}</b> &nbsp; {count} of {len(g)} buyers inactive</div>'
    html += '</article>'
html += """<p>Single = one observed invoice before September. Repeat = two or more. Inactivity describes the selected window only.</p>
<p>Source · D. Chen, UCI Online Retail, CC BY 4.0 · Filtered and aggregated. See README for exclusions.</p>
<script>function show(n,b){document.querySelectorAll('article').forEach(a=>a.hidden=a.id!=='d'+n);document.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b))}</script>"""
(root/'dashboard.html').write_text(html,encoding='utf8')
