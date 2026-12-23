"""Generate a GitHub-readable SVG from the most recent sensitivity check."""
from pathlib import Path
import pandas as pd

root = Path(__file__).resolve().parent
table = pd.read_csv(root/'outputs/sensitivity.csv')
data = table[table.cutoff==table.cutoff.max()].sort_values('inactive',ascending=False)
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 330" width="960" height="330">',
       '<rect width="960" height="330" rx="14" fill="#f1f6f5"/>',
       '<g font-family="Arial,sans-serif" fill="#173940" font-size="18">']
def label(x,y,text,size=18,weight=400):
    svg.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}">{text}</text>')

label(28,40,'Who made no purchase in the following 90 days?',26,700)
for x,heading in [(28,'Prior buying / gap'),(273,'Inactive buyers'),(636,'Group rate'),(775,'Prior gross¹')]:
    label(x,83,heading,17,700)
for i,row in enumerate(data.itertuples()):
    y = 124+i*46
    label(28,y,row.segment+' · '+row.recency)
    width = 280*row.inactive/data.inactive.max()
    color = '#086b65' if i==0 else '#72b5ad'
    svg.append(f'<rect x="273" y="{y-17}" width="{width}" height="21" rx="3" fill="{color}"/>')
    label(284+width,y,row.inactive,18,700)
    label(636,y,f'{row.inactive_pct:.2f}%',18,700 if row.inactive_pct==data.inactive_pct.max() else 400)
    label(775,y,f'£{row.inactive_history_gbp:,.0f}')
label(28,305,'¹ Observed gross purchases before '+str(data.cutoff.max())+' by the inactive group. Figures exclude cancellations.',15)
(root/'docs'/'retention.svg').write_text('\n'.join(svg+['</g></svg>']),encoding='utf8')
