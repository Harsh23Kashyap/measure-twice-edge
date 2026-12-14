import hashlib,json,subprocess,sys,tempfile,shutil
from pathlib import Path
from acquire import acquire
root=Path(__file__).resolve().parent
for name,sha in json.loads((root/'FROZEN.json').read_text()).items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==sha,name
with tempfile.TemporaryDirectory() as tmp:
 tmp=Path(tmp);acquire(tmp/'sources')
 for f in ['study.py','check.py']:shutil.copy2(root/f,tmp/f)
 subprocess.run([sys.executable,str(tmp/'study.py'),str(tmp/'output')],check=True)
 subprocess.run([sys.executable,str(tmp/'check.py'),str(tmp/'output/results.json')],check=True)
 assert (tmp/'output/results.json').read_bytes()==(root/'results/results.json').read_bytes()
for name,sha in json.loads((root/'WEBSITE_RELEASE.json').read_text()).items():assert hashlib.sha256((root/name).read_bytes()).hexdigest()==sha,name
print('Cold public input acquisition, frozen hashes, fresh fixture/source analysis and site hashes passed.')
