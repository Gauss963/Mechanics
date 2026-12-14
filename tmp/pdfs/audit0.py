import fitz,re,sys,collections
from pathlib import Path
from bs4 import BeautifulSoup
from convert import figpages
d=fitz.open('main.pdf')
tex='\n'.join(Path(f'chapter{i}.tex').read_text() for i in range(1,8))
pages={int(i):s for i,s in re.findall(r'% Source PDF (\d+)\s*(.*?)(?=% Source PDF |\Z)',tex,re.S)}
for i,s in pages.items():
 a=BeautifulSoup(Path(f'tmp/pdfs/pages/{i:03}.html').read_text(),'html.parser').find_all('div')
 b=[(t['data-label'],t['data-bbox'],len(t.get_text().strip())) for t in a if t.get('data-label') not in ['Page-Footer','Page-Header','Section-Header','Text','Equation-Block','Footnote','Caption']]
 if i!=126 and (len(b)!=figpages.count(i) or any(x[-1] for x in b)):print('img',i,b)
 for t in a:
  if t['data-label']=='Equation-Block' and len(t.get_text().strip())<4:print('small',i,t['data-bbox'])
 f=sum(t['data-label']=='Footnote' for t in a)
 if f!=s.count(r'\fn{'):print('foot',i,f,s.count(r'\fn{'))
a=collections.Counter(re.findall(r'\\tag{([^}]+)}',tex))
b=collections.Counter()
for p in d:
 for block in p.get_text('dict',flags=0)['blocks']:
  for ln in block['lines']:
   l=''.join(sp['text'] for sp in ln['spans']).strip()
   if ln['bbox'][2]>523 and re.fullmatch(r'\(\d+(?:\.\d+[a-z]?)?\)',l):b[l[1:-1]]+=1
print(sum(a.values()),sum(b.values()),a-b,b-a)
for i,s in pages.items():
 for e in re.findall(r'\$(.+?)\$|\\\[(.+?)\\\]',s,re.S):
  z=''.join(e)
  if re.search(r'(?<![a-zA-Z\\])d(?=[\\^(/ }])|(?<![a-zA-Z\\])d[a-zA-Z]|md(?=[\\ ])|\\dd [a-z]{2}|\\ddot\{[a-z]\}\^2|\\ddot\{\\[a-z]+\}\^2|\\dd [a-z]_[a-z] \+ \\dd [a-z]',z):
   print(i,re.findall(r'.{0,6}(?:(?<![a-zA-Z\\])d(?=[\\^(/ }])|(?<![a-zA-Z\\])d[a-zA-Z]|md(?=[\\ ])|\\dd [a-z]{2}|\\ddot\{[a-z]\}\^2|\\ddot\{\\[a-z]+\}\^2).{0,16}',z)[:3])
