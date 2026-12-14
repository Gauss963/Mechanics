from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from tempfile import mkdtemp
import subprocess,fitz,hashlib
q=Path('tmp/pdfs')
t=Path(mkdtemp(prefix='unpack-',dir=q))
files=sorted(Path('.').glob('*.tex'))+sorted(Path('figures').glob('*.tex'))+[Path('figures/landau.jpg')]
print(len(files),t,flush=True)
with ZipFile('mechanics-latex.zip','w',ZIP_DEFLATED) as z:
 for p in files:z.write(p)
with ZipFile('mechanics-latex.zip') as z:
 assert z.testzip() is None
 z.extractall(t)
subprocess.run(['tectonic','--keep-logs','main.tex'],cwd=t,check=True)
a=fitz.open(t/'main.pdf')
b=fitz.open('main.pdf')
assert len(a)==len(b)
for x,y in zip(a,b):
 assert x.get_text()==y.get_text(),x.number
 assert x.get_pixmap().digest==y.get_pixmap().digest,x.number
print('Rebuild verified',len(a),len(files),flush=True)
