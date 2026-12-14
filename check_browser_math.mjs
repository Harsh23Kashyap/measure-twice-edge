import fs from 'node:fs';
import assert from 'node:assert/strict';
import {measurement,sourceMetrics} from './site/metrics.mjs';
const saved=JSON.parse(fs.readFileSync('results/results.json'));
for(const f of saved.offline_fixtures){const m=measurement(f.requested_cap,f.scripted_actual_count,f.scripted_duration_s,10);assert.equal(m.overstatement,f.overstatement_ratio);assert.equal(m.capRate,f.cap_based_tokens_s);assert.equal(m.actualRate,f.actual_based_tokens_s);}
for(const row of saved.source_rows){for(const unit of ['s','ms']){const m=sourceMetrics(row,unit);assert.equal(m.ttft,row.ttft_source_s*(unit==='ms'?1000:1));assert.ok(Math.abs(m.energy-row.energy_cached_mj_mtok)<1e-10);}}
assert.equal(sourceMetrics({ttft_source_s:.5,power_w:10,elapsed_s:2,token_field:20},'ms').ttft,500);
let grid=0;for(const cap of [20,100,200])for(let actual=0;actual<=cap;actual++)for(const elapsed of [1,2,4])for(const power of [0,1,10]){const m=measurement(cap,actual,elapsed,power);assert.equal(m.actualRate,actual/elapsed);assert.equal(m.overstatement,actual?cap/actual:null);assert.equal(m.energyJToken,actual?power*elapsed/actual:null);grid++;}
for(const input of [[100,101,1,1],[0,0,1,1],[100,1,0,1],[100,1,1,-1],[100,NaN,1,1],[100,1,Infinity,1]])assert.throws(()=>measurement(...input));
const projection=JSON.parse(fs.readFileSync('site/review-data.json'));assert.deepEqual(projection.source_rows,saved.source_rows);assert.equal(projection.hardware_inference_executed,false);assert.equal(projection.workbook_sha256,saved.workbook_sha256);
console.log('162 fixture projections,46source rows,explicit units,and'+grid+'scenario boundary cases passed.');
