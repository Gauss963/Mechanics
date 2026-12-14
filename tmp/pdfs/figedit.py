from pathlib import Path
p=Path('figures/fig09.tex')
s=p.read_text().replace(r'\draw[BodyBlue,->,thick]({210-36*\j+80}:1.815)--++({210-36*\j+210}:.12);',r'''\draw[BodyBlue,->,thick,domain=.224:.25,samples=9,variable=\t]
 plot ({(1.79+1.31*cos(360*\t))*cos(210-36*\j+324*\t)},{(1.79+1.31*cos(360*\t))*sin(210-36*\j+324*\t)});''')
p.write_text(s)
p=Path('figures/fig12.tex')
s=p.read_text().replace(r'(1,0)--(1,-1.11)',r'(1,0)--(1,-2.21)').replace(r'(0,-1.02)--(1,-1.02)node[midway,below]',r'(0,-2.11)--(1,-2.11)node[midway,below right]')
p.write_text(s)
p=Path('figures/fig14.tex')
s=p.read_text().replace(r'''  \path[name path=ray](A)--(C);\path[name path=ring](0,0)circle(2.15);
  \path[name intersections={of=ray and ring,by={B,D}}];
  \node[below right] at(D){$B$};''',r'''  % The product of the two secants from A is AO^2 - R^2.
  \pgfmathsetmacro{\ab}{(\a*\a-2.15*2.15)/veclen(2.15*cos(52)-\a,2.15*sin(52))}
  \node[above left,inner sep=1pt] at ($(A)+(\an:\ab)$){$B$};''')
p.write_text(s)
