#!/usr/bin/env python3
"""Recompute historical evidence figures only; no network, writes or hardware changes."""
import json
from pathlib import Path
E=Path(__file__).resolve().parents[2]/'evidence'
def load(name):return json.loads((E/name).read_text())
d=load('reproduced-component-checks.json')
checks=d['results']; assert len(checks)==7
out={'checks':len(checks),'passed':sum(x['passed'] is True for x in checks)}
for x in checks:
 if 'observed_peak' in x:out['peak_independent' if 'independent' in x['check'] else 'peak_write_classified']=x['observed_peak']
assert out['passed']==7 and out['peak_independent']==2 and out['peak_write_classified']==1
print(json.dumps(out,indent=2))
