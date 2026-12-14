"""Acquire unchanged public source inputs, with exact hashes; no model requests."""
import hashlib,json,sys,urllib.request
from pathlib import Path
PIN='bd2c60a5da1515612696d8a8e878dca6df2d5df7'
FILES={'benchmark.py':'b667ef75c591f53dc3aa50697ebe470412f0d3bf1458b35d6481fd69098b4f95','benchmark-ax630c.py':'0fe6e5f057c60479f8956460e180e6ea3e78a3d1c123e8b5af820a92ef2dde93','LICENSE':'c71d239df91726fc519c6eb72d318ec65820627232b2f796219e87dcf35d0ab4','readme.md':'cc0b2afb803ef54bbfe60c74e6a256766ee1641bafde732459eee1edefbebc12'}
def acquire(destination):
 root=Path(destination);(root/'upstream').mkdir(parents=True,exist_ok=True)
 inputs=[(f'https://raw.githubusercontent.com/kaze-technologies/LLM-Edge-Benchmarking-Suite/{PIN}/{name}',root/'upstream'/name,sha) for name,sha in FILES.items()]
 inputs.append(('https://osf.io/download/gdxk2/',root/'benchmark_results.xlsx','fa1b599c089e61461cdbb757a4e0fa77a31590cd6df6cdcea20888ffcf17d5c4'))
 for url,path,digest in inputs:
  request=urllib.request.Request(url,headers={'User-Agent':'MeasureTwice-Reproduction/1.0'})
  with urllib.request.urlopen(request,timeout=60) as r:body=r.read()
  assert hashlib.sha256(body).hexdigest()==digest,('Source changed; stop instead of updating frozen result',url)
  path.write_bytes(body)
 print('Five source inputs acquired and hash-verified; upstream code retains Apache2.0 license.')
if __name__=='__main__':acquire(sys.argv[1])
