from pathlib import Path
import re
from check import words,read,diff,d
data=[x.split(' ',3) for x in Path('tmp/pdfs/bio').read_text().splitlines()]
s=''
for n in range(10,29):
 blocks=[a[2:] for a in data if int(a[0])==n]
 f=[re.sub(r'^(?:[†‡]|\|\|)\s*','',b) for a,b in blocks if a=='Footnote']
 t=[]
 for a,b in blocks:
  if a=='Footnote':continue
  if a=='Section-Header':
   if n==10:b=r'''\chapter*{Lev Davidovich Landau (1908--1968)\protect\footnotemark}
\footnotetext{'''+f.pop(0)+r'''}
\markboth{Lev Davidovich Landau}{Lev Davidovich Landau}
\addcontentsline{toc}{chapter}{L.\,D.~Landau---a biography}'''
   else:b=r'\begin{center}\textsc{L. Landau}\\Beware, he bites!\end{center}'
  if a=='Image':
   if n==18:continue
   b=r'\begin{center}\input{figures/dau}\end{center}'
  b=re.sub(r' *(?:†|‡|\|\|)',lambda m:r'\fn{'+f.pop(0)+'}',b)
  t.append(b)
 assert not f
 u='\n\n'.join(t)
 if n in [15,18,28]:
  s=s.rstrip()[:-1];i=u.index(' ');s+=u[:i];u=u[i+1:]
 s+=('\n\n' if n in [11,17] else '\n')+'% Source PDF '+str(n)+'\n'+u
 diff(words(read(d[n-1])),words(u),n)
s=s.replace('VERY little',r'\lead{Very} little').replace('fizichestikh','fizicheskikh').replace("I'he","The").replace(r'\e^*','e^*').replace(r'-i\hbar',r'-\ii\hbar').replace('‘',chr(96))
s=s.replace('The striving for simplicity',r'\begin{figure}[htbp]\centering\input{figures/portrait}\end{figure}'+'\n\nThe striving for simplicity')
Path('biography.tex').write_text(s+'\n'+r'\clearpage\thispagestyle{empty}\null\clearpage'+'\n')
