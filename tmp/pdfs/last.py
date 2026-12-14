from pathlib import Path
def fig(i,a,b):
 p=Path(f'figures/fig{i:02}.tex');s=p.read_text();assert a in s;p.write_text(s.replace(a,b))
fig(29,'(.32*\\x,-.45)','(-.26*\\x,-.47)')
fig(29,r'\draw[alt](0,-2.04)--++(-.58,0) (0,-3.98)--++(0,.68) (0,-5.92)--++(0,.68);',r'''\draw[alt](0,-2.04)--++(-.58,0);
\draw[alt](0,-3.98)--++(0,.68);
\draw[alt](0,-5.92)--++(0,.68);''')
fig(42,r'node[above]{$a$}',r'node[pos=.87,above,inner sep=1pt]{$a$}')
fig(43,r'node[above]{$a$}',r'node[pos=.86,above,inner sep=1pt]{$a$}')
fig(44,'yshift=13pt','yshift=16pt')
fig(45,'yshift=13pt','yshift=16pt')
fig(47,'pos=.86,right','pos=.65,right')
fig(52,r'(-.99,6.19)node[right]{$D$}',r'(-.99,6.19)')
fig(54,r'(-.65,0) (2,0)',r'(-.65,0);'+ '\n'+r'\draw[alt](2,0)')
fig(49,'1.63/b','2.51/b')
fig(49,'12*','8*')
fig(49,'4.78','7.162')
fig(49,'(1.41-.16*cos(8*\\u))*sin(\\u-\\t*7.162*sin(8*\\u))','(1.41-.16*cos(8*\\u))*sin(\\u-\\t*7.162*sin(8*\\u))')
fig(49,r'\node at(0,-2.79)',r'''\ifdim\t pt>2pt
 \draw[direction](-.67,-.33)--(-.04,-.38);
 \draw[direction](.03,-.38)--(.67,-.33);
 \draw[direction](.33,1.47)--(-.33,1.47);
 \fi
 \node at(0,-2.79)''')
fig(16,r'node[below left]{$\mathbf p^{X}',r'node[below left]{$\mathbf p^{X}') if False else None
fig(16,r'node[below left]{$\mathbf',r'node[pos=.36,below left]{$\mathbf')
fig(16,r'at(1.57,.28)',r'at(1.5,.24)')
fig(11,'(1.56,2.6)node[right]','(1.56,2.36)node[right]')
fig(36,r'(-.34,-.77)--node[fill=white,below left]{$h$}(-.34,1.18)',r'(-.34,-.77)--node[fill=white,left,inner sep=1pt,pos=.27]{$h$}(-.34,1.18)')
fig(37,r'node[right]{$m_1$}',r'node[above right]{$m_1$}') if False else None
