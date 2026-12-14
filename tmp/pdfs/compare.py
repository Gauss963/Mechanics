from pathlib import Path
import fitz,re,collections,unicodedata
from check import read,words
from bs4 import BeautifulSoup
from convert import starts,figpages
d=fitz.open('main.pdf');o=fitz.open('Mechanics note.pdf')
names=d.resolve_names()
toc=d.get_toc()
indices={k:v['page']+1 for k,v in names.items()}
page={**{n:n for n in range(1,11)},**{n:indices['bio.'+str(n)] for n in range(11,29)},29:23,**{n:indices['original.'+str(n-29)] for n in range(30,197)},197:len(d)-2,198:len(d)-1,199:len(d)}
new=[p.get_text() for p in d]
def ww(t):
 t=unicodedata.normalize('NFKC',t.replace('\xad',''))
 return re.findall(r'[a-zA-Z]{4,}',re.sub(r'-\s*\n','',t).lower())
data=[]
for i in range(8,200):
 if i in [9,29]:continue
 z=page[i];q=max(z,page.get(i+1,z))
 if i>=197:z,q=len(d)-2,len(d)
 t=' '.join(new[max(0,z-2):q+1])
 a=ww(read(o[i-1]));b=set(ww(t))
 raw=Path(f'tmp/pdfs/pages/{i:03}.html')
 if raw.exists():
  h=BeautifulSoup(raw.read_text(),'html.parser')
  for g in h.find_all(['math']):g.decompose()
  c=ww(' '.join(x.get_text() for x in h.find_all('div') if x.get('data-label') not in ['Page-Header','Page-Footer','Caption','Equation-Block']))
 else:c=a
 same=set(c)&set(a)
 missing=same-b
 if missing:print(i,' '.join(sorted(missing))[:172])
 data.append((i,len(same),len(missing)))
print('total',sum(x[1] for x in data),sum(x[2] for x in data))
print(toc[:2],[(s,j) for k,s,j in toc if k==1])
print('index',len([l for p in d[-3:] for l in p.get_links() if l.get('nameddest','').startswith('original.') and l.get('page')==indices[l['nameddest']]-1]))
print('pages out of order',[(n,z) for n,z in page.items() if n>1 and z<page[n-1]])
