import fitz,re
from pathlib import Path
d=fitz.open('Mechanics note.pdf')
w=[]
for n in [197,198,199]:
 for b in d[n-1].get_text('dict',flags=0)['blocks'][1:]:
  for l in b['lines']:
   x,y=l['bbox'][:2];a=round((x-(71 if n==197 else 67)-(174 if x>220 else 0))/9)
   t=''.join(s['text'] for s in l['spans']).strip()
   w.append(' '*max(a,0)+t)
Path('tmp/pdfs/idx').write_text('\n'.join(w))
s='\n'.join(w).replace('\n168\n','\n').replace(',\n   49ff.',', 49ff.').replace(',\n  102f.',', 102f.')
for a,b in [('fT.','ff.'),('rT.','ff.'),('fF.','ff.'),('3In.','31n.'),('3 Off.','30ff.'),('11 Off.','110ff.'),('13Iff.','131ff.'),('Iff.','1ff.'),('13 If.','131f.'),('lOOff.','100ff.'),('11 If.','111f.'),('llf.','11f.'),('41 ff.','41ff.'),('non-Inertial','non-inertial'),('"fast"',chr(96)*2+"fast''")]:s=s.replace(a,b)
q=r'''\titlespacing*{\chapter}{0pt}{8pt}{16pt}
\chapter*{Index}
\markboth{Index}{Index}
\addcontentsline{toc}{chapter}{Index}
\begingroup
\setlength{\parindent}{0pt}
\setlength{\columnsep}{7mm}
\newcommand{\entry}[2]{\par\hangindent=\dimexpr#1em+1em\relax\noindent\hspace*{#1em}#2\par}
\newcommand{\iref}[2]{\hyperlink{original.#1}{#2}}
\footnotesize
\centerline{\itshape Page numbers refer to the original edition. Click a number to open the corresponding text.}
\medskip
\fontsize{9.5}{11.6}\selectfont
\raggedright
\begin{multicols*}{2}
'''
prev='A'
for l in s.splitlines():
 a=len(l)-len(l.lstrip())
 if not a and l[0].upper()!=prev:
  prev=l[0].upper()
  q+=r'\vspace{.65\baselineskip}'+'\n'
 t=re.sub(r'(\d+)(?:ff?\.|n\.)?',lambda m:r'\iref{'+m[1]+'}{'+m[0]+'}',l.strip()).replace('see ',r'\emph{see} ')
 q+=r'\entry{'+str(a)+'}{'+t+'}\n'
q+=r'''\end{multicols*}
\endgroup
'''
Path('index.tex').write_text(q)
print(q.count(r'\iref{'),q.count(r'\entry{'))
