from pathlib import Path
import re
l=['']+Path('tmp/pdfs/chapter6.tex').read_text().splitlines()
def r(i,a,b,n=-1):
 if a not in l[i]:print('missing',i,a)
 l[i]=l[i].replace(a,b,n)
def dot(i,v,n=-1):r(i,'\\'+v,r'\dot{'+chr(92)+v+'}',n)
half=r'\frac{1}{2}'
r(16,r'\mathbf{t}',r'\mathfrak r');r(16,r'\dd \phi',r'\dd \bm{\phi}')
l[19]=r'''relative to the centre of mass resulting from a rotation through an infinitesimal angle $\dd\bm{\phi}$ (see (9.1)): $\dd\mathfrak r=\dd\mathbf R+\dd\bm{\phi}\times\mathbf r$. Dividing this equation by the time $\dd t$ during which the displacement occurs, and putting\fn{To avoid any misunderstanding, it should be noted that this way of expressing the angular velocity is somewhat arbitrary: the vector $\delta\bm{\phi}$ exists only for an infinitesimal rotation, and not for all finite rotations.}
\[\dd\mathfrak r/\dd t=\mathbf v,\qquad \dd\mathbf R/\dd t=\mathbf V,\qquad \dd\bm{\phi}/\dd t=\bm{\Omega},\tag{31.1}\]
we obtain the relation
\[\mathbf v=\mathbf V+\bm{\Omega}\times\mathbf r.\tag{31.2}\]'''
l[24]+=r'''

The vector $\mathbf V$ is the velocity of the centre of mass of the body, and is also the \emph{translational velocity} of the body. The vector $\bm{\Omega}$ is called the \emph{angular velocity} of the rotation of the body; its direction, like that of $\dd\bm{\phi}$, is along the axis of rotation. Thus the velocity $\mathbf v$ of any point in the body relative to the fixed system of co-ordinates can be expressed in terms of the translational velocity of the body and its angular velocity of rotation.

It should be emphasised that, in deriving formula (31.2), no use has been made of the fact that the origin is located at the centre of mass. The advantages of this choice of origin will become evident when we come to calculate the energy of the moving body.

Let us now assume that the system of co-ordinates fixed in the body is such that its origin is not at the centre of mass $O$, but at some point $O'$ at a distance $\mathbf a$ from $O$. Let the velocity of $O'$ be $\mathbf V'$, and the angular velocity of the new system of co-ordinates be $\bm{\Omega}'$. We again consider some point $P$ in the body, and denote by $\mathbf r'$ its radius vector with respect to $O'$. Then $\mathbf r=\mathbf r'+\mathbf a$, and substitution in (31.2) gives $\mathbf v=\mathbf V+\bm{\Omega}\times\mathbf a+\bm{\Omega}\times\mathbf r'$. The definition of $\mathbf V'$ and $\bm{\Omega}'$ shows that $\mathbf v=\mathbf V'+\bm{\Omega}'\times\mathbf r'$. Hence it follows that
\[\mathbf V'=\mathbf V+\bm{\Omega}\times\mathbf a,\qquad \bm{\Omega}'=\bm{\Omega}.\tag{31.3}\]
The second of these equations is very important. We see that the angular velocity of rotation, at any instant, of a system of co-ordinates fixed in the body is independent of the particular system chosen. All such systems'''
r(46,'components','components'+l[62][l[62].index(r'\fn'):]);l[62]=l[62].split(r'\fn')[0]
for i in [47,49,67,237]:r(i,'x_i^2','x_l^2')
r(85,"x'^2","x'_l{}^2")
for i in [93,213]:
 l[i]=r'\begin{figure}[H]\centering\begin{minipage}[b]{.48\linewidth}'
 l[i+3:i+6]=[r'\end{minipage}\hfill\begin{minipage}[b]{.48\linewidth}','',''];l[i+8]=r'\end{minipage}\end{figure}'
for i in [118,124]:r(i,half+'r^2',r'\frac{1}{12}')
r(120,r'\frac{3}{8}',r'\frac{2}{5}')
r(122,half+r'\mu(',r'\frac{1}{4}\mu(');r(122,half+'h',r'\frac{1}{3}h')
l[126]=l[126].split('result is')[0]+r'''result is $I'_1 = I'_2 = \frac{3}{5}\mu(\frac{1}{4}R^2 + h^2)$, $I'_3 = \frac{3}{10}\mu R^2$. The centre of mass is easily shown to be on the axis of the cone and at a distance $a = \frac{3}{4}h$ from the vertex. Formula (32.12) therefore gives $I_1 = I_2 = I'_1 - \mu a^2 = \frac{3}{20}\mu(R^2 + \frac{1}{4}h^2)$, $I_3 = I'_3 = \frac{3}{10}\mu R^2$.'''
r(136,r'\iint',r'\iiint');r(137,half,r'\frac{1}{5}')
r(141,r'l\phi',r'l\dot{\phi}');r(144,r'\phi$ $\cos',r'\dot{\phi}\cos');dot(145,'phi',2)
for i in [155,157,169,181]:r(i,r'\phi^2',r'\dot{\phi}^2')
r(155,r'l\phi',r'l\dot{\phi}');r(155,half+r'\mu',r'\frac{1}{8}\mu')
r(157,r'also $\phi',r'also $\dot{\phi}');r(157,'X^2 + Y^2',r'\dot{X}^2 + \dot{Y}^2');r(157,half+r'\mu l^2',r'\frac{1}{8}\mu l^2',1);r(157,half+r'\mu l^2',r'\frac{1}{3}\mu l^2');r(157,half+r' \mu',r'\frac{1}{12}\mu')
r(168,r'is $\phi',r'is $\dot{\phi}');r(168,r'V = \phi',r'V = \dot{\phi}');r(180,r'\phi(R',r'\dot{\phi}(R');r(181,'= '+half+r'\mu',r'= \frac{3}{4}\mu')
l[181]=l[181].replace(r'\frac{3}{4}',half,1)
for i in [186,199]:r(i,r'a\theta',r'a\dot{\theta}')
for i in [193,194,202]:dot(i,'theta')
r(193,r'\vec{s}',r'\bm{\Omega}')
r(211,r'\theta \cos',r'\dot{\theta} \cos');r(211,r'\theta \sin',r'\dot{\theta} \sin');r(211,r'\phi$, if',r'\dot{\phi}$, if')
r(225,r'\times ','');r(225,r'\theta ',r'\dot{\theta} ');r(225,r'\phi +',r'\dot{\phi} +')
r(285,r'\mathbf{t}',r'\mathfrak r')
for i in [302,303,304]:r(i,r'\Phi',r'\bm{\phi}')
for i in (354,365,372):dot(i,'theta',1)
for i in (354,365,369,371):dot(i,'phi')
for i in (354,365,370,371):dot(i,'psi')
for i,v in [(362,'psi'),(363,'phi')]:
 a,b=l[i].split(' = ',1)
 l[i]=a+' = '+b.replace(r'\psi',r'\dot{\psi}').replace(r'\phi',r'\dot{\phi}')
for i in (383,394):r(i,'M_2','M_z')
r(399,r'\Omega',r'\bm{\Omega}');r(404,r'\vec',r'\bm')
for j in (1,2,3):r(432,r'\Omega_'+str(j)+' =',r'\dot{\Omega}_'+str(j)+' =',1)
l[477]=r'''\[\begin{aligned}
\dd\Omega_2/\dd t &=(I_3-I_1)\Omega_1\Omega_3/I_2\\
&=\frac{\sqrt{(2EI_3-M^2)-I_2(I_3-I_2)\Omega_2^2}\,
\sqrt{(M^2-2EI_1)-I_2(I_2-I_1)\Omega_2^2}}{I_2\sqrt{I_1I_3}}.
\end{aligned}\tag{37.7}\]'''
r(479,r'\doteq','=')
for i in (484,494):r(i,r'\sin \tau',r'sn \tau',1)
r(494,r'\cos \tau',r'cn \tau',1);r(503,r'\dd n \tau / \sin',r'cn \tau / sn')
for i in range(484,505):
 l[i]=re.sub(r'(?<![a-z])(sn|cn|dn)(?= |[\^\\])',r'\\operatorname{\1}',l[i].replace(r'\dd n \tau',r'dn \tau'))
r(506,r'Eliminating $\theta',r'Eliminating $\dot{\theta}');r(506,r'\theta \cos',r'\dot{\theta} \cos');r(506,r'\theta \sin \psi$, we',r'\dot{\theta} \sin \psi$, we');r(506,r'= \phi',r'= \dot{\phi}');r(506,r'obtain $\phi',r'obtain $\dot{\phi}')
r(538,r'\psi + \phi',r'\dot{\psi} + \dot{\phi}')
r(543,'_{12}','_{1Z}');r(543,'_{22}','_{2Z}')
for i in range(544,548):
 for a in 'xyz':l[i]=l[i].replace('n_{3'+a+'}','n_{3'+a.upper()+'}')
r(553,r'\begin',r'\left.\begin');r(553,r'\quad \left. ','')
r(615,r'a\Omega\mathbf{r}/r',r'a\dot{\bm{\Omega}}\times\mathbf{n}');r(615,r'eliminating $\Omega',r'eliminating $\dot{\bm{\Omega}}');r(615,r'(a/r)\mathbf{n} \times \mathbf{R}',r'a\mathbf n(\mathbf n\cdot\mathbf R)')
for i in [615,623]:r(i,half,r'\frac{2}{5}')
r(616,'-F_x','-F_z')
r(654,half,r'\frac{3}{4}',1);r(654,half,r'\frac{1}{4}');r(654,r'F \cot',r'F \csc',1)
r(679,r'\[\frac',r'\[m\frac')
r(692,'mv ',r'm\mathbf{v} ');r(692,'mdv',r'm\dd \mathbf{v}');r(692,r'\dd v ',r'\dd \mathbf{v} ')
r(696,r'm\mathbf{r} \times \Omega',r'm\mathbf{r} \times \dot{\bm{\Omega}}')
r(727,'$x$','$z$',1)
for i in [727,731]:r(i,half,r'\frac{1}{3}')
r(731,r'\Omega_x v_{0z})',r'\Omega_z v_{0x})');r(731,r'v_{0z}\Omega_z',r'v_{0x}\Omega_z')
for i in list(range(26,46))+[193,202,211,225,234,235,243,248,250,252,264,302,334,418,419,438,465,496,506,557,588,589,614,615]+list(range(684,717)):
 l[i]=re.sub(r'(?<!\{)\\Omega(?![_^a-z])',r'\\bm{\\Omega}',l[i])
for i in [434,516,518,520,527,735,738,739,741]:
 l[i]=re.sub(r'(?<![a-zA-Z\\])i(?=[y$}\\])',r'\\ii ',l[i])
s='\n'.join(l[1:]).replace('[htbp]','[H]').replace(r'T_{\nabla\times }',r'T_{\mathrm{rot}}').replace(r'md\mathbf',r'm\dd \mathbf').replace(r'd/\dd t',r'\dd/\dd t')
s=s.replace(r'\d\dd',r'\dd')
Path('chapter6.tex').write_text(s+'\n')
