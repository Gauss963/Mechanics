import convert as c,re
from bs4 import BeautifulSoup
from pathlib import Path
for n in range(10,29):
 c.i=n
 a=BeautifulSoup(Path(f'tmp/pdfs/pages/{n:03}.html').read_text(),'html.parser').find_all("div")
 for i,x in enumerate(a):
  s=' '.join(c.span(x).split())
  if x['data-label'] in ['Page-Header','Page-Footer']:continue
  print(n,i,x['data-label'],s)
