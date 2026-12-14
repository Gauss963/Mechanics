from pathlib import Path
s=Path('tmp/pdfs/chapter2.tex').read_text()
for a,b in [
(r'\epsilon',r'\bm{\epsilon}'),(r'\dot{p}_i = \partial',r'p_i = \partial'),(r'the $\dot{p}_i$',r'the $p_i$'),
('the vector $\\delta\\phi$',r'the vector $\delta\bm{\phi}$'),('along $\\delta\\phi$',r'along $\delta\bm{\phi}$'),(r'and $\delta\phi$. Hence',r'and $\delta\bm{\phi}$. Hence'),
(r'= \delta\phi \times',r'= \delta\bm{\phi} \times'),(r'= \mathbf{r} \sin \theta',r'= r \sin \theta'),(r'(d/\dd t)',r'(\dd/\dd t)'),
(r'$\delta \bm{\phi} \sum_a',r'$\delta \bm{\phi} \cdot\sum_a'),(r'\[\delta \bm{\phi} \sum_a',r'\[\delta \bm{\phi} \cdot\sum_a'),
(r'homogeneous field in the $x$-direction',r'homogeneous field in the $z$-direction'),
(r'\partial \phi_a},\tag{9.7}',r'\partial \dot{\phi}_a},\tag{9.7}'),
(r'\solution \[\begin{aligned} M_z',r'\solution \[\begin{aligned} M_x'),
(r'mrz\phi',r'mrz\dot{\phi}'),(r'r^2\phi',r'r^2\dot{\phi}'),(r'r^2(\theta ',r'r^2(\dot{\theta} '),(r'\phi \sin \theta \cos \theta',r'\dot{\phi} \sin \theta \cos \theta'),
(r'r^4(\theta^2 + \phi^2',r'r^4(\dot{\theta}^2 + \dot{\phi}^2'),
('P_z, P_y, M_z','P_x, P_y, M_z'),
(r'\frac{1}{k}',r'k/2'),(r'\[f = \lim',r'\[\bar f = \lim'),(r'\[2T = \overline',r'\[2\bar T = \overline'),(r'\[2T = kU.',r'\[2\bar T = k\bar U.'),(r'Since $T + \bar{U} = E = E$',r'Since $\bar T + \bar{U} = \bar E = E$'),(r'\quad T = kE',r'\quad \bar T = kE'),(r'$\bar{U}$ and $T$',r'$\bar{U}$ and $\bar T$'),(r'$T = \bar{U}$',r'$\bar T = \bar{U}$'),(r'$2T = -\bar{U}$',r'$2\bar T = -\bar{U}$'),(r'$E = -T$',r'$E = -\bar T$')]:
 s=s.replace(a,b)
Path('chapter2.tex').write_text(s)
