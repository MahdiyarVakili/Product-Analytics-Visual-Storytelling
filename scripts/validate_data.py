"""Read-only validation of supplied CSVs; does not execute DAX. Requires pandas."""
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
P = ROOT / 'data' / 'processed'
raw = pd.read_csv(ROOT / 'data/raw/raw_ga4_events.csv')
e = pd.read_csv(P / 'Fact_Events.csv')
s = pd.read_csv(P / 'Fact_Sessions.csv')
checks = {}
for name, key in [('Customers','Customer_Key'), ('Date','Date_ID'), ('Device','Device_ID'), ('Geography','Geography_ID'), ('Traffic','Traffic_ID')]:
    dim = pd.read_csv(P / f'Dim_{name}.csv')
    checks[f'Dim_{name} keys nonnull and unique'] = dim[key].notna().all() and dim[key].is_unique
    for label, fact in [('Events',e),('Sessions',s)]:
        checks[f'{label} {key} references valid'] = fact[key].notna().all() and fact[key].isin(dim[key]).all()
checks['Event keys unique and nonnull'] = e.Event_ID.is_unique and e.Event_ID.notna().all()
checks['Session keys unique and nonnull'] = s.Session_ID.is_unique and s.Session_ID.notna().all()
keys = ['Customer_Key','Session_ID']
joined = e.merge(s[keys], on=keys, how='left', indicator=True, validate='many_to_one')
checks['Events have matching session pairs'] = joined._merge.eq('both').all()
checks['Raw and processed event counts agree'] = len(raw)==len(e)
checks['Raw and processed recorded revenue agrees'] = abs(raw.purchase_revenue.sum()-e.Purchase_Revenue.sum())<1e-6
counts=e.groupby(keys).size().rename('observed').reset_index()
compare=s.merge(counts,on=keys,how='left',validate='one_to_one')
checks['Per-session event counts agree'] = compare.Total_Events.eq(compare.observed).all()
checks['Nonnegative and nonnull durations'] = s.Session_Duration_Minutes.ge(0).all()
for stage in ['session_start','view_item','add_to_cart','begin_checkout','purchase']:
    actual=e.loc[e.Event_Name.eq(stage)].groupby(keys).size().rename('observed').reset_index()
    c=s.merge(actual,on=keys,how='left',validate='one_to_one')
    checks[f'{stage} counts and flags agree'] = c[stage].eq(c.observed.fillna(0)).all() and c[f'Has_{stage}'].eq(c[stage].gt(0).astype(int)).all()
for name, passed in checks.items(): print(f'{"PASS" if passed else "FAIL"}: {name}')
purchase=e[e.Event_Name.eq('purchase')]
print(f'Events={len(e)}; Sessions={len(s)}; Users={e.Customer_Key.nunique()}; Purchase events={len(purchase)}; Purchasing users={purchase.Customer_Key.nunique()}; Purchase sessions={s.Has_purchase.sum()}; Revenue={e.Purchase_Revenue.sum():.2f}; Nonblank purchase revenue={purchase.Purchase_Revenue.count()}')
print(f'Observed date IDs: {e.Date_ID.min()} to {e.Date_ID.max()}')
print(f'Passed {sum(checks.values())}/{len(checks)} checks')
if not all(checks.values()): raise SystemExit(1)
