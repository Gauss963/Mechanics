import base64, fitz, requests, sys, time
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor
out=Path('tmp/pdfs/pages')
out.mkdir(exist_ok=True)
doc=fitz.open('Mechanics note.pdf')
def read(n):
    f=out/f'{n:03}.html'
    if f.exists(): return
    pix=doc[n-1].get_pixmap(matrix=fitz.Matrix(2.65,2.65),colorspace=fitz.csGRAY)
    data=base64.b64encode(pix.tobytes()).decode()
    body=[dict(type='image_url',image_url=dict(url='data:image/png;base64,'+data)),dict(type='text',text='OCR this image to HTML. Each block is a div with data-label and data-bbox (x0 y0 x1 y1, normalized 0-1000).')]
    start=time.time()
    res=requests.post('http://127.0.0.1:58691/v1/chat/completions',json=dict(messages=[dict(role='user',content=body)],temperature=0,max_tokens=3900),timeout=360)
    if res.status_code!=200: print(res.text[:240]);return
    a=res.json()['choices'][0]
    text=a['message']['content']
    print(n,len(text),a['finish_reason'],round(time.time()-start,1))
    f.write_text(text)
with ThreadPoolExecutor(4) as pool:
    list(pool.map(read,[*range(30,200),8,*range(10,30)]))
