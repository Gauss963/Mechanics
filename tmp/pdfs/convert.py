from pathlib import Path
from bs4 import BeautifulSoup,NavigableString
import sys,re,collections
root=Path('tmp/pdfs')
starts=[30,42,54,70,87,125,160,197]
titles=['The Equations of Motion','Conservation Laws','Integration of the Equations of Motion','Collisions Between Particles','Small Oscillations','Motion of a Rigid Body','The Canonical Equations']
sections="""Generalised co-ordinates
The principle of least action
Galileo's relativity principle
The Lagrangian for a free particle
The Lagrangian for a system of particles
Energy
Momentum
Centre of mass
Angular momentum
Mechanical similarity
Motion in one dimension
Determination of the potential energy from the period of oscillation
The reduced mass
Motion in a central field
Kepler's problem
Disintegration of particles
Elastic collisions
Scattering
Rutherford's formula
Small-angle scattering
Free oscillations in one dimension
Forced oscillations
Oscillations of systems with more than one degree of freedom
Vibrations of molecules
Damped oscillations
Forced oscillations under friction
Parametric resonance
Anharmonic oscillations
Resonance in non-linear oscillations
Motion in a rapidly oscillating field
Angular velocity
The inertia tensor
Angular momentum of a rigid body
The equations of motion of a rigid body
Eulerian angles
Euler's equations
The asymmetrical top
Rigid bodies in contact
Motion in a non-inertial frame of reference
Hamilton's equations
The Routhian
Poisson brackets
The action as a function of the co-ordinates
Maupertuis' principle
Canonical transformations
Liouville's theorem
The Hamilton-Jacobi equation
Separation of the variables
Adiabatic invariants
Canonical variables
Accuracy of conservation of the adiabatic invariant
Conditionally periodic motion""".splitlines()
sp=[1,2,4,6,8,13,15,16,18,22,25,27,29,30,35,41,44,48,53,55,58,61,65,70,74,77,80,84,87,93,96,98,105,107,110,114,116,122,126,131,133,135,138,140,143,146,147,149,154,157,159,162]
figpages=[40,40,41,41,48,55,56,60,62,64,65,66,68,71,74,75,76,77,79,80,84,89,89,93,94,94,94,101,102,103,108,118,121,122,126,130,130,131,132,132,133,133,134,134,134,136,139,141,142,143,146,154,154,155,183,189]
def tex(s):
 for a,b in [('§',r'\S{}'),('–','--'),('—','---'),('…',r'\dots{}'),('“',chr(96)*2),('”',"''"),('’',"'"),('&',r'\&'),('%',r'\%'),('#',r'\#'),('ﬁ','fi'),('ﬂ','fl'),('−','-'),('′',"'"),('\xad','')]:s=s.replace(a,b)
 s=re.sub(r'"([^"]+)"',lambda m:chr(96)*2+m[1]+"''",s)
 return re.sub(r'\b(i\.e\.|e\.g\.|cf\.|Fig\.|Figs\.) ',r'\1~',s)
def equation(s):
 s=s.strip().replace('−','-').replace('′',"'").replace('∂',r'\partial ').replace('⋅',r'\cdot ').replace('×',r'\times ')
 for op,sub in [('grad',r'\nabla '),('div',r'\nabla\cdot '),('curl',r'\nabla\times '),('rot',r'\nabla\times ')]:
  s=re.sub(r'\\(?:operatorname|mathbf|mathrm|text)\{\s*'+op+r'\s*\}|\b'+op+r'\b',lambda m:sub,s)
 s=re.sub(r'\\(?:mathrm|text)\{d\}',r'\\dd ',s)
 s=re.sub(r'\\(?:mathrm|text)\{i\}',r'\\ii ',s)
 s=re.sub(r'\\(?:mathrm|text)\{e\}',r'\\e ',s)
 s=re.sub(r'\\(?:mathbf|boldsymbol)\{(\\[a-zA-Z]+)\}',r'\\bm{\1}',s)
 s=re.sub(r'\\frac\{d\}\{d([A-Za-z])\}',r'\\frac{\\dd}{\\dd \1}',s)
 s=re.sub(r'(\\[a-zA-Z]+|[a-zA-Z]+)',lambda m: (r'\dd '+m[0][1:] if re.fullmatch('d[a-zA-Z]{1,2}',m[0]) or (m[0]=='d' and s[m.end():].startswith(('\\','(','^',' '))) else m[0]),s)
 s=re.sub(r'(?<![A-Za-z\\])e\^',r'\\e^',s)
 s=s.replace(r'\dd ot',r'\dot').replace(r'\dd iv',r'\nabla\cdot ')
 if i in [35,36]:s=s.replace(r'\mathbf{e}',r'\bm{\epsilon}')
 if i==31:s=s.replace(r"\ddot{q}'",r'\dddot{q}')
 if i in [37,40,41]:
  s=re.sub(r'(?<=\^2)\\(theta|phi)(_\d)?\^2',r'\\dot{\\\1}\2^2',s)
  s=s.replace(r'\phi_1\phi_2',r'\dot{\phi}_1\dot{\phi}_2').replace(r'\dot{x}\phi ',r'\dot{x}\dot{\phi} ').replace('mlay',r'mla\gamma').replace(r'\phi = \Omega',r'\dot{\phi} = \Omega').replace(r'(\theta^2 + \Omega',r'(\dot{\theta}^2 + \Omega').replace(r'a^2 \theta^2',r'a^2 \dot{\theta}^2')
  if i==40 and s.startswith(r'L = \frac{1}{2}(m_1 + m_2)l_1'):s=r'\begin{aligned}L={}&'+s[4:].replace('+ (m_1 + m_2)gl_1',r'\\&+ (m_1 + m_2)gl_1')+r'\end{aligned}'
 return s
def span(t):
 if isinstance(t,NavigableString):return tex(str(t))
 if t.name=='math':
  e=equation(t.get_text())
  if e in [r'\dagger',r'\ddagger',r'\uparrow','†','‡']:return '†'
  if t.get('display')=='block':
   e=re.sub(r'\s*(?:\\[q]+uad\s*)?\((\d+(?:\.\d+)?[a-z]?)\)\s*$',r'\\tag{\1}',e)
   return r'\['+e+r'\]'
  return '$'+e+'$'
 s=''.join(span(a) for a in t.children)
 if t.name in ('i','em'):return r'\emph{'+s+'}'
 if t.name in ('sup','sub') and s not in ['†','‡']:return r'\text'+('superscript' if t.name=='sup' else 'subscript')+'{'+s+'}'
 return s
def figure(n):
 return r'\begin{figure}[htbp]'+'\n'+r'  \centering\input{figures/fig%02d}'%n+'\n'+r'  \caption{}\label{fig:%d}'%n+'\n'+r'\end{figure}'
def page():
 raw=(root/'pages'/f'{i:03}.html').read_text()
 if not raw.rstrip().endswith('</div>'):print(i,'truncated:',raw[-48:])
 d=BeautifulSoup(raw,'html.parser')
 body=[];notes=[];sec=0
 figs=[j+1 for j,p in enumerate(figpages) if p==i]
 for b in d.find_all('div'):
  label=b.get('data-label')
  s=span(b).strip()
  if label in ['Page-Header','Page-Footer','Image','Picture','Figure','Diagram']:continue
  if label=='Caption' or re.fullmatch(r'FIG\.\s*\d+\.?',s):
   if not figs:print(i,'extra caption',s[:45]);continue
   s=figure(figs.pop(0))
   if i in [130,134] and len(figs)==1 and not figs[0] in [43,44] and len(re.findall(r'\d+',b.get_text()))>1:s+='\n'+figure(figs.pop(0))
  elif label=='Footnote':
   for part in re.split(r'(?=[†‡])',s):
    if part.strip():notes.append(part.strip().lstrip('†‡ '))
   continue
  elif label=='Section-Header' or re.match(r'^\\S\{\}\s*\d+\.',s) or s.upper() in ['PROBLEM','PROBLEMS']:
   if s.upper().strip('†‡. ')=='PROBLEMS':s=r'\problems'+('†' if '†' in s else '')
   elif s.upper().strip('†‡. ')=='PROBLEM':s=r'\par\medskip\centerline{\scshape Problem}\par\nobreak\smallskip'
   elif s.startswith(r'\S{}') or (i-29 in sp and sections[sp.index(i-29)].lower() in s.lower() and not s.isupper()):
    if i-29 not in sp:print(i,'section mismatch',s);continue
    sec+=1;s=r'\section{'+sections[sp.index(i-29)]+'}'
   elif i in starts and not s.upper().startswith('PROBLEM'):continue
   else:print(i,'header?',s[:60])
  elif label not in ['Equation-Block','Text']:print(i,label,s[:50])
  s=re.sub(r'^(?:\\emph\{)?PROBLEM\s+\d+[\.:]\}?\s*',r'\\problem ',s,flags=re.I)
  s=re.sub(r'^(?:\\emph\{)?SOLUTION[\.:,]\}?\s*',r'\\solution ',s,flags=re.I)
  s=re.sub(r'^ANSWER\.\s*',r'\\problemtitle{Answer.} ',s,flags=re.I)
  if s:body.append(s)
 if i-29 in sp and sec!=1:print(i,'section',sec,body[:1])
 if figs:print(i,'unplaced figures',figs);body.extend(figure(n) for n in figs)
 out=''
 for s in body:
  if out and not (s.startswith(r'\[') or out.endswith(r'\]') or s.startswith(r'\end{')):out+='\n'
  out+='\n'+s
 if i==32:out=out.replace(r"\emph{Lagrange's equations}. If",r"\emph{Lagrange's equations}.‡ If")
 k=len(re.findall('[†‡]',out))
 if k!=len(notes):print(i,'note count',k,len(notes))
 def foot(m):
  if notes:return r'\fn{'+notes.pop(0)+'}'
  return ''
 out=re.sub('[†‡]',foot,out)
 for n in notes:out+=r'\fn{'+n+'}'
 out=out.strip()
 if i in starts:out=r'\chapter{'+titles[starts.index(i)]+'}\n'+r'\origpage{'+str(i-29)+'}%\n'+out
 else:out=r'\origpage{'+str(i-29)+'}%\n'+out
 return out
if __name__=='__main__':
 for c in map(int,sys.argv[1:]):
  out=''
  for i in range(starts[c-1],starts[c]):
   body=page()
   if out and out.rstrip().endswith(('.',r'.\]','}')):out+='\n'
   out+='% Source PDF '+str(i)+'\n'+body+'\n'
  out=out.replace('ONE of the fundamental',r'\lead{One} of the fundamental')
  (root/f'chapter{c}.tex').write_text(out)
