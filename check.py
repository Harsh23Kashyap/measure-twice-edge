import json,sys,math
from fractions import Fraction
from pathlib import Path
r=json.loads(Path(sys.argv[1]).read_text());assert len(r['offline_fixtures'])==162 and len(r['source_rows'])==46
seen=set()
for f in r['offline_fixtures']:
 key=(f['function'],f['requested_cap'],f['scripted_actual_count'],f['scripted_duration_s'],f['initial_empty_content_chunk']);assert key not in seen;seen.add(key)
 assert f['network_calls']==0
 assert abs(f['source_elapsed_s']-f['scripted_duration_s'])<1e-12
 expected=.1 if f['function']=='benchmark_gpu_hailo' and f['initial_empty_content_chunk'] else .3
 assert abs(f['source_ttft_s']-expected)<1e-12
 actual=Fraction(f['scripted_actual_count'],f['scripted_duration_s']);cap=Fraction(f['requested_cap'],f['scripted_duration_s'])
 assert f['actual_based_tokens_s']==float(actual);assert f['cap_based_tokens_s']==float(cap);assert f['overstatement_ratio']==float(cap/actual)
for a in r['source_rows']:
 assert abs(a['energy_difference'])<1e-10 and abs(a['density_difference'])<1e-8 and abs(a['volume_difference'])<1e-15
 expected=Fraction(str(a['power_w']))*Fraction(str(a['elapsed_s']))/a['token_field']
 assert math.isclose(float(expected),a['recomputed_energy_j_token'],rel_tol=1e-12)
assert .5*1000==500
assert Fraction(1,1)*1000000/1000000==1
print('162 exact fixture identities and46source-derived energy/density/volume reconciliations passed.')
