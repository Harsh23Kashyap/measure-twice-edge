"""Source-bound metric audit and offline source-function fixtures. Never calls a model."""
import ast,hashlib,itertools,json,math,sys
from pathlib import Path
import openpyxl
ROOT=Path(__file__).resolve().parent
SOURCE_HASH='b667ef75c591f53dc3aa50697ebe470412f0d3bf1458b35d6481fd69098b4f95'
WORKBOOK_HASH='fa1b599c089e61461cdbb757a4e0fa77a31590cd6df6cdcea20888ffcf17d5c4'
def fixture(name,cap,actual,duration,preface):
 code=(ROOT/'sources/upstream/benchmark.py').read_text();assert hashlib.sha256(code.encode()).hexdigest()==SOURCE_HASH
 module=ast.parse(code);node=next(n for n in module.body if isinstance(n,ast.FunctionDef) and n.name==name)
 times=([0,.01,10,10+.3,10+duration] if name!='benchmark_gpu_hailo' else [10,10+(.1 if preface else .3),10+duration])
 calls=[]
 class Clock:
  def perf_counter(self):return times.pop(0)
 class Response:
  text='Offline warmup fixture'
  def iter_lines(self):
   if preface:yield json.dumps({'response':'','message':{'content':''},'done':False}).encode()
   yield json.dumps({'response':'illustration','message':{'content':'illustration'},'done':False}).encode()
   yield json.dumps({'response':'','message':{'content':''},'done':True,'eval_count':actual}).encode()
  def close(self):pass
 class Requests:
  def post(self,url,**kwargs):
   assert url in ['http://localhost:11434/api/generate','http://localhost:8000/api/chat'];calls.append({'url':url,'payload':kwargs.get('json'),'stream_transport':kwargs.get('stream',False)});return Response()
 namespace={'requests':Requests(),'time':Clock(),'json':json,'print':lambda *args,**kwargs:None}
 exec(compile(ast.Module(body=[node],type_ignores=[]),'<pinned-source-function>','exec'),namespace)
 result=namespace[name]('authored-offline-fixture',cap)
 assert not times
 return {'function':name,'requested_cap':cap,'scripted_actual_count':actual,'scripted_duration_s':duration,'initial_empty_content_chunk':preface,'source_elapsed_s':result['elapsed'],'source_ttft_s':result['ttft'],'content_arrival_s':.3,'cap_based_tokens_s':cap/result['elapsed'],'actual_based_tokens_s':actual/duration,'overstatement_ratio':cap/actual,'calls':len(calls),'network_calls':0}
def workbook_rows():
 p=ROOT/'sources/benchmark_results.xlsx';assert hashlib.sha256(p.read_bytes()).hexdigest()==WORKBOOK_HASH
 w=openpyxl.load_workbook(p,data_only=True,read_only=True);sheet=w['benchmarking'];result=[]
 for i,row in enumerate(sheet.iter_rows(min_row=2,values_only=True),2):
  model,size,device,cm3,m3,mode,runs,cap,total,seconds,tps,ttft,power,joules,cost,mj,density=row
  assert all(isinstance(x,(int,float)) and math.isfinite(x) and x>0 for x in [cm3,m3,runs,cap,seconds,tps,power])
  result.append({'row':i,'id':f'workbook-row-{i}','model_raw':model,'billions_raw':size,'device_raw':device,'power_mode_raw':mode,'runs':runs,'token_field':cap,'elapsed_s':seconds,'throughput_reported':tps,'ttft_source_s':ttft,'power_w':power,'volume_cm3':cm3,'energy_cached_mj_mtok':mj,'density_cached_tps_m3':density,'recomputed_cap_tokens_s':cap/seconds,'recomputed_energy_j_token':power*seconds/cap,'recomputed_reported_density':tps/m3,'energy_difference':mj-power*seconds/cap,'density_difference':density-tps/m3,'volume_difference':m3-cm3/1e6})
 return result
if __name__=='__main__':
 out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
 rows=[fixture(name,cap,int(cap*fraction),duration,preface) for name,cap,fraction,duration,preface in itertools.product(['benchmark_cpu','benchmark_gpu','benchmark_gpu_hailo'],[20,100,200],[.25,.5,1.],[1,2,4],[False,True])]
 result={'offline_fixtures':rows,'source_rows':workbook_rows(),'hardware_inference_executed':False,'source_code_hash':SOURCE_HASH,'workbook_sha256':WORKBOOK_HASH}
 (out/'results.json').write_text(json.dumps(result,indent=2)+'\n');print(len(rows),'offline fixtures;',len(result['source_rows']),'source mean-summary rows.')
