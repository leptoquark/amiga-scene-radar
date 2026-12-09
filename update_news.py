#!/usr/bin/env python3
"""Refresh public RSS/Atom feeds into a static JSON archive; no API keys required."""
import datetime as dt, email.utils, hashlib, html, json, pathlib, re, urllib.request, xml.etree.ElementTree as ET
ROOT=pathlib.Path(__file__).resolve().parent
FEEDS=[('Amiga-News','https://www.amiga-news.de/en/rss.xml'),('Indie Retro News','https://www.indieretronews.com/feeds/posts/default?alt=rss'),('Pouet','https://www.pouet.net/rss.php')]
KEYWORDS={'Demoscene':['demo','demoscene','intro','revision','demoparty','scene','pouet','64k','4k'],'Sviluppo':['developer','development','assembler','coding','compiler','toolchain','editor','release','update','emulator','aros','morphos'],'Hardware':['hardware','accelerator','fpga','pistorm','board','chip','adapter'],'Giochi':['game','gaming','playable','port','remake','arcade']}
def plain(s):return re.sub(r'\s+',' ',html.unescape(re.sub(r'<[^>]+>',' ',s or ''))).strip()
def child(node,name):
 for c in node:
  if c.tag.split('}')[-1]==name:return c.text or ''
 return ''
def parse_date(s):
 try:return email.utils.parsedate_to_datetime(s).date().isoformat()
 except Exception:
  try:return dt.datetime.fromisoformat(s.replace('Z','+00:00')).date().isoformat()
  except Exception:return dt.date.today().isoformat()
def collect():
 items=[]
 for source,url in FEEDS:
  try:
   req=urllib.request.Request(url,headers={'User-Agent':'AmigaSceneRadar/1.0 (+static RSS aggregator)'})
   with urllib.request.urlopen(req,timeout=18) as res: xml=res.read(3_000_000)
   root=ET.fromstring(xml)
   entries=[e for e in root.iter() if e.tag.split('}')[-1] in ('item','entry')]
   for e in entries[:80]:
    title=plain(child(e,'title')); summary=plain(child(e,'description') or child(e,'summary') or child(e,'content'))[:350]
    link=child(e,'link')
    if not link:
     for c in e:
      if c.tag.split('}')[-1]=='link' and c.attrib.get('href'):link=c.attrib['href'];break
    if not title or not link.startswith(('http://','https://')):continue
    date=parse_date(child(e,'pubDate') or child(e,'published') or child(e,'updated'))
    words=(title+' '+summary).lower()
    if source!='Amiga-News' and not any(k in words for k in ['amiga','68k','a500','a1200','ocs','ecs','aga','demoscene']):continue
    category=max(KEYWORDS,key=lambda k:sum(w in words for w in KEYWORDS[k]))
    tags=[t for t,needles in [('OCS/ECS',['ocs','ecs','a500']),('AGA',['aga','a1200']),('68k',['68k','68000','m68k']),('PPC',['ppc','powerpc']),('Emulazione',['emulator','emulation','winuae'])] if any(w in words for w in needles)]
    specificity=min(30,8+4*len(tags)+min(14,len(summary)//35)); relevance=20 if 'amiga' in words else 12
    freshness=max(0,15-min(15,max(0,(dt.date.today()-dt.date.fromisoformat(date)).days)//14))
    score=min(100,round((35 if source in ('Amiga-News','Pouet') else 27)+specificity+relevance+freshness))
    items.append(dict(id=hashlib.sha256(link.encode()).hexdigest()[:16],title=title,summary=summary or 'Apri la fonte per i dettagli.',date=date,category=category,tags=tags,score=score,url=link,source=source))
   print(source,'ok')
  except Exception as ex:print(source,'unavailable:',ex)
 return items
if __name__=='__main__':
 path=ROOT/'news.json'
 try:old=json.loads(path.read_text(encoding='utf-8')).get('items',[])
 except Exception:old=[]
 fresh=collect(); merged={n['id']:n for n in old}
 for n in fresh:merged[n['id']]=n
 result=sorted(merged.values(),key=lambda n:n['date'],reverse=True)[:400]
 path.write_text(json.dumps({'updated':dt.datetime.now(dt.timezone.utc).isoformat(timespec='minutes'),'items':result},ensure_ascii=False,indent=2),encoding='utf-8')
 print('Saved',len(result),'items')
