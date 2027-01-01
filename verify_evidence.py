#!/usr/bin/env python3
import hashlib,json
from pathlib import Path
r=Path(__file__).resolve().parent
e=json.loads((r/'evidence/observations.json').read_text())
repro=json.loads((r/'evidence/reproduced-component-checks.json').read_text())
def require(ok,label):
    if not ok: raise SystemExit('FAIL: '+label)
    print('PASS: '+label)
require(len(e['source_snapshot']['sha256'])==64 and e['source_snapshot']['matches_dec26_original'] is True,'historical source fingerprint and archive match recorded (private original unavailable)')
a=e['component_checks_on_FED_PC'];b=repro['results']
require(len(a)==len(b)==7 and all(x['passed'] for x in a+b),'seven collected and seven independently reproduced checks')
require([(x['check'],x.get('observed_peak')) for x in a]==[(x['check'],x.get('observed_peak')) for x in b],'same case names and recorded concurrency peaks')
require([x['observed_peak'] for x in a if 'observed_peak' in x]==[2,1],'independent versus write-classified observed peaks')
h=e['historical_tool_exchange_metadata']
require(h['delegation_calls']==h['delegation_matched_results']==32,'32 delegation call/response pairs in recorded metadata')
require(h['mcp_calls']==h['mcp_matched_results']==7,'seven MCP call/response pairs in recorded metadata')
require(e['configuration']['mcp_server_entries']==2,'two recorded MCP entries')
print('Offline consistency check only; private source bytes were not rehashed; original database, operation success and live integration were not independently authenticated.')
