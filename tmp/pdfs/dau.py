import cv2,numpy as np
q=cv2.imread('tmp/pdfs/16.jpg',0)
a=cv2.GaussianBlur(q,(3,3),0.65)
contours,_=cv2.findContours(np.uint8(a<158),cv2.RETR_LIST,cv2.CHAIN_APPROX_SIMPLE)
with open('figures/dau.tex','w') as f:
 print(r'''% A. A. Yuzefovich, “Dau said”. Outlines traced from the supplied scan.
\begin{tikzpicture}[x=.36bp,y=-.36bp]
\fill[even odd rule]''',file=f)
 for line in contours:
  if cv2.contourArea(line)<3:continue
  xy=cv2.approxPolyDP(line,.84,True).reshape(-1,2)
  if len(xy)>2:print('--'.join('(%d,%d)'%tuple(p) for p in xy)+'--cycle',file=f)
 print(r''';
\end{tikzpicture}''',file=f)
