from pathlib import Path
s=Path('tmp/pdfs/chapter3.tex').read_text()
for a,b in [
(r'\frac{1}{18}\phi',r'\frac{1}{16}\phi'),(r'\e^2','e^2'),(r'\dot{p}_i = \partial',r'p_i = \partial'),(r'\dot{p}_\phi',r'p_\phi'),(r'l^2\phi',r'l^2\dot{\phi}'),(r'r^2\phi',r'r^2\dot{\phi}'),(r'l\phi \cos',r'l\dot{\phi} \cos'),(r'rd\phi',r'r\,\dd\phi'),(r'2mf,',r'2m\dot f,'),('derivative $f$',r'derivative $\dot f$'),(r'Expressing $\phi$',r'Expressing $\dot{\phi}$'),(r'2}mr^2 = E',r'2}m\dot r^2 = E'),
(r'l^2(\theta^2 + \phi^2',r'l^2(\dot{\theta}^2 + \dot{\phi}^2'),('the $x$-component of angular','the $z$-component of angular'),(r'$2x$',r'$2\alpha$'),(r'\frac{m_1+m_2}{E+m_2gl} \sin^2\phi',r'\frac{m_1+m_2\sin^2\phi}{E+m_2gl\cos\phi}'),(r'-mx^2/2M^2',r'-m\alpha^2/2M^2'),(r'\sqrt{(mp^2/\alpha) \cdot \frac{1}{2}}',r'\frac12\sqrt{mp^3/\alpha}'),(r'1/r_1^4','1/r'),(r'\sqrt{\left(\frac{1}{2}m\right) \left(\sqrt',r'\sqrt{\frac{m}{2}} \left(\sqrt'),(r'\frac{M^2}{2m}\right)}\right)}.',r'\frac{M^2}{2m}\right)}\right).'),(r'(d/\dd t)',r'(\dd/\dd t)'),
(r'\frac{1}{2}M_z^2/ml^2 \sin^2\theta',r'\frac{M_z^2}{2ml^2\sin^2\theta}'),(r'\frac{1}{2}M_z^2/mr^2 \sin^2\alpha',r'\frac{M_z^2}{2mr^2\sin^2\alpha}'),
(r'\[t = \int \dd r / \sqrt{\left\{ \frac{2}{m}[E - U(r)] - \frac{M^2}{m^2r^2} \right\}}',r'\[t = \int \frac{\dd r}{\sqrt{\frac{2}{m}[E-U(r)]-\frac{M^2}{m^2r^2}}}'),
(r'\begin{figure}[htbp]',r'\begin{figure}[H]')]:
 s=s.replace(a,b)
Path('chapter3.tex').write_text(s)
