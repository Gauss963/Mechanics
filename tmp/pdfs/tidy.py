from pathlib import Path
import re
def fix(name,*pairs):
 p=Path(name+'.tex')
 s=p.read_text()
 for a,b in pairs:
  if a not in s: print('missing',name,a)
  s=s.replace(a,b)
 p.write_text(s)
def fig(n,*pairs):fix('figures/fig%02d'%n,*pairs)
fix('biography',(r'L.\,D.~Landau---a biography',r'\texorpdfstring{L.\,D.~Landau---a biography}{L. D. Landau---a biography}'))
for i,a,b in [(2,'DURING','During'),(3,'THE motion','The'),(4,'In many cases','In'),(5,'A VERY','A very'),(6,r'A \emph{rigid',r'A')]:
 fix(f'chapter{i}',('\n'+a+' ','\n'+r'\lead{'+b+'}'+{3:' motion',4:' many cases',6:r' \emph{rigid'}.get(i,'')+' '))
for i in range(1,8):
 p=Path(f'chapter{i}.tex')
 s=p.read_text().replace(r'(d/\dd t)',r'(\dd/\dd t)')
 s=re.sub(r'\n\n(% Source PDF (?:112|114|127|191)\n)',r'\n\1',s)
 s=re.sub(r' ([+-]) \\\\ (&(?:\\quad)? )\1 ',r' \\\\ \2\1 ',s)
 s=s.replace('‘',chr(96)).replace(r'\ii le^',r'\ii l\e^')
 p.write_text(s)
fig(8,(r'\draw[track](2.55,2.3)..controls(3.7,1.55)and(3.68,.2)..(4.9,-.75);',r'\draw[track](2.55,2.3)..controls(3.21,1.91)and(3.64,1.61)..(B)..controls(3.98,.73)and(3.83,.36)..(A)..controls(4.17,-.36)and(4.51,-.56)..(4.9,-.75);'),(r'\mathrm{d}',r'\dd'))
fig(9,('210-36*','210-36*'),('node[pos=.75,left]','node[pos=.84,left,fill=white,inner sep=1pt]'),('at(0,-.19)','at(0,-.17)'),('180:3.29','174:3.29'),('180:216:3.29','174:210:3.29'))
fig(11,(r'\draw[track]',r'\draw[axisline](1.56,-2.3)--(1.56,2.6)node[right]{$y$};'+'\n'+r'\draw[track]'),('(1.56,-2.43)--(1.56,2.23)','(1.56,-2.43)--(1.56,-2.29)'))
fig(12,('1-.25*\\t*\\t','2.5-1.5*sqrt(1+\\t*\\t/2.25)'),('(-.95,2)--(0,2)','(-.95,2)--(0,2)'))
fig(18,('track,<-,domain','track,motion=.72,domain'),('motion=.72','postaction={decorate},decoration={markings,mark=at position .72 with {\\arrowreversed{Stealth}}}'))
fig(22,('label=below:$m$','label=below left:$m$'))
fig(23,(r'\draw[dim](-.57,0)--node[left]{$l$}(-.57,4.79);',r'''\draw[guide](-.8,4.79)--(0,4.79) (-.8,2.32)--(0,2.32);
\draw[dim](-.64,2.32)--node[left]{$l$}(-.64,4.79);'''))
fig(29,('(-2.5,0)--(2.5,0)','(-2.5,0)--(2.5,0)node[right]{$x$}'),('at(0,1.26)','at(0,1.42)'),('(.5*\\x,.25)','(.5,.25*\\x)'),('(.48*\\x,.31)','(.32*\\x,-.45)'),('xshift=6pt','xshift=4pt'))
fig(32,('2.28,2.23','2.54,2.47'),('node[above right]{$E$}','node[above right,inner sep=1.1pt]{$E$}'),('node[above]{$F$}','node[above right,inner sep=1pt]{$F$}'))
fig(41,('++(53:.92)','++(90:.92)'))
fig(42,(r'{$\phi$}',r'{$\theta$}'),(r'\node[AngleInk,above]at(2.79,.08){$\alpha$};',r'\draw[alt](.22,.09)--node[above]{$a$}(2.86,.09);'))
fig(43,(r'{$\phi$}',r'{$\theta$}'),(r'\draw[ang](2.4,0)arc(0:-10.2:2.4);',r'\draw[alt](.17,0)--node[above]{$a$}(2.83,0);'),(r'\node[AngleInk]at(-5:3.19){$\alpha$};',''))
