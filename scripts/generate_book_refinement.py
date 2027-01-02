#!/usr/bin/env python3
"""Generate evidence-linked editing assets for the 300-page edition."""
from pathlib import Path
import json,os
ROOT=Path(__file__).resolve().parents[1]
BOOK=ROOT/'history/civilization/book'
SITE='https://zgpeace.github.io/business-empires/'
def get_turns():
 data={}
 for line in (BOOK/'turning-points.txt').read_text().splitlines():
  if not line or line.startswith('#'):continue
  n,title,pressure,choice,outcome,source,url=line.split('|')
  data[int(n)]=dict(title=title,pressure=pressure,choice=choice,outcome=outcome,source=source,url=url)
 assert set(data)==set(range(1,21))
 return data
def get_plates():
 return json.loads((BOOK/'wide-products.json').read_text())
def rel(p):return os.path.relpath(ROOT/p,BOOK)
def generate():
 turns=get_turns();plates=get_plates()
 ch=[c for p in json.loads((BOOK/'book.json').read_text())['parts'] for c in p['chapters']]
 heading='# 20个历史分水岭｜创业者与组织怎样面对选择\n\n'
 s=heading+'[全书连续阅读](https://zgpeace.github.io/business-empires/PRINT.html) · [18张产品宽幅图解](wide-product-atlas.md) · [八条商业规律](business-laws.md)\n\n这些故事是可追溯史料支持的编辑复盘，不复原人物未经记录的内心或对白。每篇按当时的约束、实际历史动作与后来的结果和代价展开；替代选择和一般化规律属于分析，不是史料原话。\n\n'
 for c in ch:
  n=c['number'];r=turns[n]
  s+=f'<a name="turning-{n:02d}"></a>\n\n## {n:02d}｜{c["short"]}：{r["title"]}\n\n'
  s+=f'![{c["sceneCaption"]}]({rel(c["sceneImage"])})\n\n> {c["sceneKind"]}｜{c["sceneCaption"]}｜[图源及历史依据]({c["sceneSource"]})。\n\n'
  s+=f'**当时的压力：** {r["pressure"]}\n\n**关键动作与证据：** {r["choice"]}\n\n**结果与代价：** {r["outcome"]}\n\n[历史来源｜{r["source"]}]({r["url"]}) · [完整经典故事]({rel(c["path"])}) · [连续阅读中的成长页]({SITE}PRINT.html#growth-{n})\n\n'
 (BOOK/'turning-points.md').write_text(s)
 s='# 18张宽幅技术与商业机制图｜产品图解阅读室\n\n[300页连续阅读](https://zgpeace.github.io/business-empires/PRINT.html) · [历史决策](turning-points.md) · [商业规律](business-laws.md)\n\n为了让纸质书中的图解真正可读，以1200×430的横幅展现技术剖面、网络、对照、时间与关键角色。所有图是原创建模或历史数据回顾，非产品实拍或精密图纸，不复刻专有界面。单位、历史节点和量化限制与图同列。\n\n'
 for k,v in plates.items():
  n,i=map(int,k.split('-'));c=ch[n-1]
  s+=f'<a name="plate-{k}"></a>\n\n## {c["short"]}｜{v["title"]}\n\n![{v["desc"]}]({rel(v["image"])})\n\n{v["desc"]}\n\n**读图注意：** {v["foot"]}。\n\n[原始来源]({v["source"]}) · [阅读相应完整产品故事]({SITE}PRINT.html#product-{k})\n\n'
 (BOOK/'wide-product-atlas.md').write_text(s)
if __name__=='__main__':generate()
