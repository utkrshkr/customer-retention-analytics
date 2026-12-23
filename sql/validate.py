"""Validate in a disposable PostgreSQL cluster without opening network ports."""
from pathlib import Path
import pandas as pd
import subprocess
import tempfile

root = Path(__file__).resolve().parents[1]
out = root / 'outputs'
with tempfile.TemporaryDirectory() as folder:
    db = Path(folder)/'db'
    subprocess.run(['initdb','-D',str(db),'--no-locale','-E','UTF8'],check=True,stdout=subprocess.DEVNULL)
    commands = [
        'CREATE TABLE retail_orders(buyer int,invoice text PRIMARY KEY,purchased date,gbp numeric(16,2));',
        'CREATE TABLE study_settings(start_day date,recent_day date,cutoff_day date,stop_day date);'
    ]
    def literal(path):
        return "'" + str(path).replace("'", "''") + "'"
    for table, file in [('retail_orders','orders'),('study_settings','settings')]:
        source = literal(out/f'{file}.csv')
        commands.append(f'COPY {table} FROM {source} WITH CSV HEADER;')
    for name in ['segments','cohorts']:
        sql = (root/'sql'/f'{name}.sql').read_text()
        query = ' '.join(line.split('--')[0] for line in sql.splitlines()).strip().rstrip(';')
        target = literal(Path(folder)/f'{name}.csv')
        commands.append(f'COPY ({query}) TO {target} WITH CSV HEADER;')
    subprocess.run(['postgres','--version'],check=True)
    run = subprocess.run(['postgres','--single','-D',str(db),'postgres'],
                         input='\n'.join(commands)+'\n',text=True,capture_output=True,check=True)
    if 'ERROR:' in run.stderr:
        raise ValueError(run.stderr)
    result = pd.read_csv(Path(folder)/'segments.csv')
    pd.testing.assert_frame_equal(result,pd.read_csv(out/'segments.csv'),check_dtype=False,rtol=0,atol=1e-6)
    cohort = pd.read_csv(Path(folder)/'cohorts.csv')
    # Rebuild independently from distinct buyer-month pairs.
    df = pd.read_csv(out/'orders.csv')
    df['month'] = df.purchased.str[:7]
    df = df[df.month < df.month.max()].drop_duplicates(['buyer','month'])
    pairs = df.groupby([df.groupby('buyer').month.transform('min'),df.month]).size()
    assert len(cohort)==78
    for row in cohort.itertuples():
        key = (str(row.cohort)[:7],str(row.activity)[:7])
        assert row.active == pairs.get(key,0) and row.buyers == pairs[key[0],key[0]]
    cohort.to_csv(out/'cohorts.csv',index=False)
    print('Verified all four groups and',len(cohort),'monthly cells')
