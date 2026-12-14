from PIL import Image
import sys
for n in sys.argv[1:]:
 im=Image.open('tmp/pdfs/'+n+'.jpg')
 im.thumbnail((877,1120))
 im.save('tmp/pdfs/'+n+'t.png')
