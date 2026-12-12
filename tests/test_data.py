from pathlib import Path
import json, pandas as pd
ROOT=Path(__file__).resolve().parents[1]
def test_phmsa():
  df=pd.read_csv(ROOT/'data'/'all_inc.csv')
  assert len(df)>1000
def test_trl5():
  r=json.load(open(ROOT/'results'/'results.json'))
  assert r['trl_claim'].startswith('TRL5')
  assert 'TRL4' not in json.dumps(r)
