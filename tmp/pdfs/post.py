from pathlib import Path
import re
for n in range(1,8):
 p=Path(f'chapter{n}.tex')
 s=p.read_text()
 if n==2:s=s.replace("E' = E_t","E' = E_i")
 if n==3:
  s=s.replace(r'\Sigma',r'\sum ').replace(r'M\mathbf{R}^2',r'M\dot{\mathbf{R}}^2').replace(r'm\sum \mathbf{R}_a^2',r'm\sum \dot{\mathbf{R}}_a^2')
  s=s.replace(r'distance $\mathbf{r}$ from some',r'distance $r$ from some').replace(r'U(\mathbf{r})/\partial \mathbf{r} = -(\dd U/\dd \mathbf{r})\mathbf{r}/\mathbf{r}$; its magnitude is likewise a function of $\mathbf{r}$',r'U(r)/\partial \mathbf{r} = -(\dd U/\dd r)\mathbf{r}/r$; its magnitude is likewise a function of $r$')
 if n==4:
  s=s.replace(r'system $\dd o$ not','system do not').replace('E_{i1}','E_{1i}').replace(r'\sin \theta_0 - \cot',r'\sin \theta_0 \cdot \cot').replace(r'relation $\alpha \sin \alpha',r'relation $a \sin \alpha')
 if n==5:
  a=re.search(r'\\problems\\fn{Calculations .+',s)[0]
  s=s.replace(a,r'\par\Needspace{6\baselineskip}\medskip\centerline{\scshape Problems\footnotemark}\footnotetext'+a.split(r'\fn')[-1]+r'\par\nobreak\smallskip')
 if n==7:
  x=re.search(r'\\fn{Rotational co-ordinates .+',s)[0]
  s=s.replace(x,'').replace(r'function $\dagger F(p, q)$','function'+x+' $F(p, q)$').replace('I_t','I_i')
 p.write_text(s)
