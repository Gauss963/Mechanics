from compare import *
import json,shutil
from PIL import Image
root=Path('proof');root.mkdir(exist_ok=True)
q=Path('tmp/pdfs')
for side in ['old','new']:shutil.copytree(q/'render'/side,root/side,dirs_exist_ok=True)
for n in (1,21,41):shutil.copy(q/f'plate{n}.png',root)
assert len(d)==168 and page[30]==24 and len(o)==199
assert 'Rebuild verified 168 74' in (q/'rebuilt.log').read_text()
assert '506 506 Counter() Counter()' in (q/'lastaudit').read_text()
assert not re.search('Overfull|Underfull|Missing character|Warning:|^!',Path('main.log').read_text(),re.M)
assert len([l for p in d[-3:] for l in p.get_links() if l.get('nameddest','').startswith('original.') and l.get('page')==indices[l['nameddest']]-1])==290
assert all(Image.open(root/f'new/{i:03}.png').getextrema()==((255,255),)*3 for i in [2,9,23])
assert sum(t.count('Solution.') for t in new)==96
fig={}
for p in d:
 for b in p.get_text('dict',flags=0)['blocks']:
  for ln in b['lines']:
   t=''.join(s['text'] for s in ln['spans']).strip()
   if m:=re.fullmatch(r'Fig\. (\d+)',t):fig[int(m[1])]=p.number+1
assert list(fig)==list(range(1,57))
spans=[]
for i in range(1,200):
 pg=page[i]
 end=pg if i<10 or i in (29,196,199) else max(pg,page.get(i+1,pg))
 if i==197:end=166
 if i==198:pg=166;end=167
 if i==199:pg=167;end=168
 if i==28:end=22
 if i==196:end=165
 ii=[j for j in fig if figpages[j-1]==i]
 if ii:pg=min(pg,min(fig[j] for j in ii));end=max(end,max(fig[j] for j in ii))
 if i==18:pg=15
 spans.append([pg,end])
def part(i):
 return (['封面','封面背面（留白）','系列書目','書名頁','出版資料','目錄','目錄','序言','留白'][i-1] if i<10 else '傳記' if i<29 else '留白' if i==29 else f'第 {sum(j<=i for j in starts[:-1])} 章' if i<197 else '索引')
text=r'''# Mechanics 第三版校對紀錄

全書以 A4 雙面重排。原稿共 199 個 PDF 頁面，新版共 168 頁。目錄採新版的印刷頁碼，索引沿用原版頁碼，點選數字會跳至新版相應段落。

[開啟逐頁對照](compare.html)　[圖 1–20](proof/plate1.png)　[圖 21–40](proof/plate21.png)　[圖 41–56](proof/plate41.png)

## 編譯與檢查

- 將原始碼壓縮檔解壓後，在同一層執行 ~tectonic main.tex~。第一次執行可能需要下載套件與字型。封面由 ~\include{cover}~ 引入。編譯不依賴原始掃描檔、舊封面目錄或校對資料。
- 七章逐章以 Tectonic 編譯，整書使用 Tectonic 0.17.0。定稿無缺字、未解析參照或超出版心警告。另於空目錄解壓 74 個檔案重編，168 頁的文字及逐頁 72 dpi 渲染結果皆一致。
- 已核對 52 節、96 題與題解、473 個節內公式編號及 33 個題內編號。506 個編號在編譯結果中的出現次數與原始碼相符。索引共有 256 條，290 個數字連結均指向對應的原頁錨點。
- 原稿 199 頁與新版 168 頁均已轉圖。以原稿文字層、第二次辨識結果及新版文字做逐頁比對，並逐頁看新版縮圖。對照範圍包括相鄰頁，因為段落、註腳及插圖會跨頁。長度至少四個字母、原稿兩次辨識相同的英文詞按頁去重後共有 19,484 筆，8 處未直接命中，回查為跨頁斷詞與連字號差異。這項檢查不涵蓋單一符號或完整詞序。
- 56 張編號圖皆為獨立的 TikZ 原始碼，逐圖檢視線條、箭頭、切點與標字。藍色多用於幾何輪廓與軌跡，紅色及青綠色區分向量，紫色表示角度。傳記漫畫由掃描輪廓描成 TikZ 路徑。傳記照片保留原始 JPEG，以 ~portrait.tex~ 排版。
- 封面背面依指定留白，取代原稿第二頁的重複書名。新版第 9、23 頁對應原稿序言及傳記後的空白頁。已檢查三頁皆為全白。

## 重點校對及原版疑義

- 原稿印刷頁 30 的質心系統動能補齊時間導數。頁 43 校正兩粒子角度式中的乘法及內能下標。頁 54 依圖 21 修正半徑 a 與入射角 α 的混淆。
- 頁 65 的複數積分式原被辨識為圖 25 的一部分，已依掃描頁補回。另核對分子振動的對稱模式下標、阻尼解根號範圍、參數共振的倍頻項及週期平均橫線。
- 頁 90 式（29.7）在掃描本中只印出右式，重排照錄。依前文消去振幅與頻差，該量應為臨界外力振幅的平方 fₖ²。
- 頁 97 原辨識中斷，已依掃描重排式（31.1）至（31.3）、圖 35、內文及註腳。頁 102–105 的慣量係數與角速度、頁 118–119 的橢圓函數及頁 124 的滾動約束均經回查。
- 頁 131 重建譯者的術語表。頁 156 的閉合積分、頁 159–162 的 Λ、λ 及角頻率導數已區分。頁 166 式（52.15）的參數導數下標 i 依掃描保留，前後文則採單一參數 λ。
- 微分符號使用正體，向量微分採 ∇ 記號。公式校對包括人工放大易誤讀的上下標、導數點、分數、希臘字母和正負號，未逐字符號做第二次獨立覆核。插圖為示意重繪，形狀與比例會和原版略有差異。

## 逐頁對照

以下採 PDF 實際頁序。新版欄為對應段落所在範圍，頁首或頁尾可能同時包含相鄰原頁的內容。

| 原稿 | 原印刷頁 | 部分 | 新版 | 插圖 |
|---:|---:|---|---:|---|
'''.replace('~',chr(96))
for i,(pg,end) in enumerate(spans,1):
 val=str(pg) if pg==end else f'{pg}–{end}'
 pics=', '.join(str(k) for k in fig if figpages[k-1]==i)
 if i in (16,18):pics={16:'漫畫',18:'照片'}[i]
 text+=f"| [{i}](compare.html#{i}) | {i-29 if i>=30 else '—'} | {part(i)} | {val} | {pics} |\n"
Path('PROOFREADING.md').write_text(text)
html=Path('tmp/pdfs/viewer').read_text().replace('MAPDATA',json.dumps(spans)).replace('FIGDATA',json.dumps(figpages)).replace('FIGNEW',json.dumps(fig))
Path('compare.html').write_text(html)
print('Report ready',len(html),len(text))
