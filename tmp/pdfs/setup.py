from pathlib import Path
E=Path('../Theory of Elasticity')
m=(E/'main.tex').read_text().split(r'\begin{titlepage}')[0].replace('Vol. 7','Vol. 1').replace('THEORY OF ELASTICITY','MECHANICS').replace('Structure, loads, field directions and geometric construction lines.','Paths, vectors and construction lines.').replace(r'\usepackage{pgfplots}',r'''\input{diagram-styles}
\usepackage{pgfplots}''').replace('% Keep the irregular break lines in Figs. 5--7 reproducible.','% Reproducible TikZ output.')
Path('main.tex').write_text(m+r'''\input{titlepage}
\setcounter{page}{5}
\tableofcontents
\input{preface}
\input{biography}

\mainmatter
\input{chapter1}
\input{chapter2}
\input{chapter3}
\input{chapter4}
\addtocontents{toc}{\protect\newpage}
\input{chapter5}
\input{chapter6}
\input{chapter7}
\backmatter
\input{index}
\end{document}
''')
a=Path('cover/Mechanics.tex').read_text().split(r'\input{cover-layout}')[0]
b=Path('cover/cover-layout.tex').read_text()
s=r'''% Vol. 1, adapted from cover/Mechanics.tex and cover/cover-layout.tex.
\thispagestyle{empty}
\begingroup
'''+a[a.index(r'\def\coColors'):]+b[b.index(r'\newfontfamily'):].replace('[UprightFont','[Extension=.otf,UprightFont').replace(r'\begin{document}','').replace(r'\begin{tikzpicture}[x=',r'''\noindent\begin{tikzpicture}[remember picture,overlay]
\begin{scope}[shift={(current page.north west)},x=''').replace(r'\end{tikzpicture}',r'''\end{scope}
\end{tikzpicture}''').replace(r'\end{document}',r'\endgroup')
Path('cover.tex').write_text(s)
for f in ['preface','biography','index']:
 Path(f+'.tex').touch()
