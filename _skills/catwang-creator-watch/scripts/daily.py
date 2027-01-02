"""Deterministic local validation and rendering for Creator Watch. No publishing or messaging."""
import argparse, datetime as dt, hashlib, html, json, re, sys
from pathlib import Path
from urllib.parse import urlsplit, parse_qs, urlencode, urlunsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError
import xml.etree.ElementTree as ET
from email.utils import parsedate_to_datetime
ROOT=Path(__file__).resolve().parents[1]
CST=dt.timezone(dt.timedelta(hours=8))
BASE="https://wangqi422.github.io/catwang-llm-wiki/docs/creator-watch/"
GROUPS={"delta":"三角洲行动","arena":"暗区突围","codm":"CODM"}
SECTIONS=[("competition","竞品速递"),("fresh","每日新鲜"),("ainews","AI快讯"),("files","沉淀文件")]
def read(p): return json.loads(Path(p).read_text(encoding="utf-8"))
def write(p, s): Path(p).write_text(s,encoding="utf-8")
def dump(p,x): write(p,json.dumps(x,ensure_ascii=False,indent=2))
def esc(x): return html.escape(str(x),quote=True)
def utc(s):
    x=dt.datetime.fromisoformat(s.replace("Z","+00:00"))
    if x.tzinfo is None: raise ValueError("timestamp needs offset")
    return x.astimezone(CST)
def canon(url):
    p=urlsplit(url); h=p.netloc.lower().removeprefix("www."); path=p.path.rstrip("/")
    if p.scheme not in ("https","http") or not h or p.username or p.password: raise ValueError("invalid public source URL")
    if h in ("youtube.com","m.youtube.com","youtu.be"):
        v=parse_qs(p.query).get("v",[""])[0] if path=="/watch" else path.split("/")[-1] if h=="youtu.be" or path.startswith("/shorts/") else ""
        if v: return "youtube:"+v
    if h in ("x.com","twitter.com","mobile.twitter.com") and (m:=re.search(r"/status/(\d+)",path)): return "x:"+m[1]
    if h in ("bilibili.com","m.bilibili.com") and (m:=re.search(r"/(?:video/|opus/)(BV[\w]+|\d+)",path,re.I)): return "bili:"+m[1].lower()
    q=sorted((k,v) for k,vs in parse_qs(p.query).items() for v in vs if not k.lower().startswith(("utm_","spm")) and k.lower() not in ("s","t","ref","from"))
    return urlunsplit(("https",h,path,urlencode(q),""))
def history(out):
    keys=set(); events=set()
    for item in read(ROOT/"references/history-links.json"):
        for u in item["links"]:
            try: keys.add(canon(u))
            except ValueError: pass
    for p in Path(out).glob("????-??-??/report.json"):
        for c in read(p).get("cards",[]):
            if c.get("status")=="new":
                keys.add(canon(c["url"])); events.add(c["event_key"])
    return keys,events
def validate(d,out):
    errors=[]; known,events=history(out)
    try:
        run=utc(d["run_at"]); date=d["date"]
        if date!=run.date().isoformat(): errors.append("date and CST run_at mismatch")
    except Exception: return ["invalid date/run_at (ISO with offset)"]
    if not isinstance(d.get("demo"),bool): errors.append("demo must be explicit true/false")
    if not d.get("demo") and any(a["date"]==date for a in read(ROOT/"references/archive-seed.json")):errors.append("historical date already archived; do not overwrite")
    if not d.get("title") or not d.get("conclusion"):errors.append("title/conclusion required")
    cards=d.get("cards",[]); ids=set(); eventids=set(); slots=[]
    for i,c in enumerate(cards):
        prefix=f"card {i+1}: "
        sec=c.get("section"); status=c.get("status")
        if sec not in ("competition","director","method","news"): errors.append(prefix+"invalid section");continue
        if sec=="competition":slots.append(c.get("game"))
        if status=="empty":
            if sec=="news" or not c.get("reason"):errors.append(prefix+"empty card needs reason and must be competition/director/method")
            continue
        required=["url","title","event_key","published_at","source","evidence","facts","application","priority","metrics"]
        if status!="new" or any(not isinstance(c.get(k),str) or not c[k].strip() for k in required):
            errors.append(prefix+"missing required nonempty fields");continue
        try:
            k=canon(c["url"])
            if k in ids or (k in known and not d["demo"]):errors.append(prefix+"duplicate source")
            ids.add(k)
            e=c["event_key"].strip().casefold()
            if e in eventids or (e in events and not d["demo"]):errors.append(prefix+"duplicate event")
            eventids.add(e)
            pub=utc(c["published_at"]); effective=utc(c.get("new_information_at",c["published_at"]))
            cutoff=dt.timedelta(hours=24) if sec=="news" else dt.timedelta(days=7)
            if effective>run or pub>run or run-effective>cutoff:errors.append(prefix+"outside publication window")
            if effective!=pub and (not c.get("freshness_note") or not c.get("freshness_url")):errors.append(prefix+"new event date needs explanation and direct evidence link")
            if sec=="competition":
                if not k.startswith(("youtube:","bili:","x:")):errors.append(prefix+"competition needs official individual YouTube/Bilibili/X post")
                if c.get("official_verified") is not True or not c.get("region"):errors.append(prefix+"verify official identity and region")
            if c.get("priority") not in ("P0","P1","P2"):errors.append(prefix+"bad priority")
            if sec in ("director","method") and not isinstance(c.get("method_steps"),list):errors.append(prefix+"method steps must be list")
            if c.get("media_kind","editorial") not in ("editorial","link"):errors.append(prefix+"public bundle only editorial visuals or links; authorized media reviewed separately")
        except Exception as ex:errors.append(prefix+str(ex))
    if sorted(str(x) for x in slots)!=sorted(GROUPS): errors.append("exactly one competition card each: delta/arena/codm")
    for k in ("director","method"):
        if not any(c.get("section")==k for c in cards):errors.append(f"missing {k} (explicit empty allowed)")
    if not d.get("scan_log"):errors.append("scan_log required (checked/no update/blocked including reasons)")
    return errors
def nav():return "".join(f'<a href="#{s}"><span class="no">{i+1:02d}</span> {n}</a>' for i,(s,n) in enumerate(SECTIONS))
def diagram(c):
    # Original schematic, not a screenshot; no network or third-party assets.
    label=esc(c.get("section","")).upper(); step="空期 / 待核" if c["status"]=="empty" else "事实 → 方法 → 应用"
    return f'<div class="media"><svg viewBox="0 0 720 180" role="img" aria-label="编辑整理示意图"><rect width="720" height="180" fill="#e9e4d6"/><rect x="25" y="25" width="670" height="130" fill="#D6DD63" stroke="#2A241B"/><text x="44" y="75" font-size="18" fill="#2A241B">{label}</text><text x="44" y="120" font-size="24" fill="#2A241B">{esc(step)}</text></svg><div class="cap">编辑整理示意图（非原帖截图）；原始视觉请打开来源。</div></div>'
def card(c):
    name=GROUPS.get(c.get("game"),{"director":"博主导演拆解","method":"其他博主 AI 方法","news":"AI 快讯"}.get(c["section"],""))
    if c["status"]=="empty": return f'<article class="card empty-card"><span class="tag warn">{esc(name)} · 空期</span><h3>未取得合格新增</h3>{diagram(c)}<p>{esc(c["reason"])}</p></article>'
    steps="".join(f"<li>{esc(x)}</li>" for x in c.get("method_steps",[])); steps=f'<div class="label">可复用流程</div><ul>{steps}</ul>' if steps else ""
    action="".join(f"<span>{esc(k)}</span><span>{esc(v)}</span>" for k,v in c.get("uses",{}).items())
    extra=("<p>"+esc(c.get("freshness_note",""))+"</p>") if c.get("freshness_note") else ""
    cls="news-card" if c["section"]=="news" else "card"
    return f'<article class="{cls}"><span class="tag {c["priority"].lower()}">{esc(c["priority"])}</span><span class="tag">{esc(name)} {esc(c.get("region",""))}</span><h3>{esc(c["title"])}</h3><div class="meta">{esc(c["source"])} · {esc(c["published_at"])} · {esc(c["metrics"])}<br><a href="{esc(c["url"])}" rel="noopener noreferrer">打开原帖 / 原文</a></div>{diagram(c)}<p>{esc(c["facts"])}</p>{extra}<div class="note"><b>证据边界：</b>{esc(c["evidence"])}</div>{steps}<p class="takeaway"><b>应用：</b>{esc(c["application"])}</p><div class="use">{action}</div></article>'

def poster(d,title):
    date=d["date"]; cards=d["cards"]
    by={k:[c for c in cards if c["section"] in sections] for k,sections in [("竞品速递",("competition",)),("每日新鲜",("director","method")),("AI快讯",("news",))]}
    def new(cs):return [c for c in cs if c["status"]=="new"]
    def short(t,n=42):return t if len(t)<=n else t[:n-1]+"…"
    def heading(c):return short(c["title"],36) if c["status"]=="new" else GROUPS.get(c.get("game"),"本组")+"：空期"
    def dominant(cs):return heading(new(cs)[0]) if new(cs) else "无合格新增"
    a,b,c=[by[k] for k in ("竞品速递","每日新鲜","AI快讯")]
    totals=[len(new(v)) for v in (a,b,c)]
    labels=["竞品速递","每日新鲜","AI快讯"]
    css=(ROOT/"templates/poster.css").read_text(encoding="utf-8")
    body=f'<main class="poster"><header><div class="kicker">Creator Watch · Daily Brief · {date}</div><div class="title-row"><h1>小柒 <span style="font-style:italic">AI 日报</span></h1><div class="dots"><i></i><i></i><i></i><i></i></div></div><p class="lead">{esc(short(title+" · "+d["conclusion"],80))}</p><div class="meta">'+''.join(f'<span>{k} {v} 条</span>' for k,v in zip(labels,totals))+'</div></header>'
    body+=f'<section class="hero"><div class="hero-card"><div class="num">01</div><div><div class="hero-label">每日新鲜 · 博主方法</div><div class="hero-title">{esc(dominant(b))}</div><div class="hero-sub">有据可查 · 原帖直链 · 方法可复用</div></div><span class="source-tag">今日重点</span></div></section><section class="pair">'
    for i,x,cs in [(2,"竞品速递",a),(3,"AI快讯",c)]:body+=f'<div class="pair-card"><div class="num">{i:02d}</div><div><div class="pair-label">{x}</div><div class="pair-title">{esc(dominant(cs))}</div><div class="pair-sub">{len(new(cs))} 条新增 · 一手核验</div></div></div>'
    body+='</section><div class="category-grid">'
    for k,cs in [(labels[0],a),(labels[1],b)]:
        body+=f'<section class="section compact"><div class="section-label"><h2>{k} · {len(new(cs))} 条</h2><span>DAILY</span></div><div class="rows">'
        for i,item in enumerate(cs):body+=f'<div class="row"><div class="num">{i+1:02d}</div><div class="row-title">{esc(heading(item))}</div><div class="row-tag">{esc(short(item.get("source","空期"),15))}</div></div>'
        body+='</div></section>'
    body+='</div><section class="section"><div class="section-label"><h2>AI快讯 · '+str(totals[2])+' 条</h2><span>AI NEWS</span></div><div class="news-grid">'
    for i,item in enumerate(c):body+=f'<div class="news-item"><div class="num">{i+1:02d}</div><div class="row-title">{esc(heading(item))}</div></div>'
    if not c:body+='<div class="news-item">未取得合格新增</div>'
    body+='</div></section><div class="bottom"><section class="stats">'
    for k,v in zip(labels,totals):body+=f'<div class="stat"><div class="stat-label">{k}</div><div class="stat-value">{v} 条</div></div>'
    body+=f'<div class="stat"><div class="stat-label">竞品空期</div><div class="stat-value">{len(a)-totals[0]}</div></div></section><section class="tagline"><div class="tagline-main">今日招式：{esc(short(d["conclusion"],55))}</div><div class="tagline-sub">完整事实、引用与方法见 H5。</div></section><footer><span>小柒AI日报 · {date}</span><span>catwang-llm-wiki</span></footer></div></main>'
    return f'<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=1080,initial-scale=1"><title>小柒AI日报 · {date} · 微信简介</title><style>{css}</style><body>{body}</body></html>'
def archive_panel(records,current):
    rows=""
    for x in records:
        if x["date"]==current:continue
        rows+=f'<a class="archive-past" href="{esc(BASE+x["url"])}"><span class="ad">{esc(x["date"])}</span><span><strong>{esc(x["title"])}</strong><small>{esc(x["summary"])}</small></span></a>'
    return '<div class="archive-overlay" id="archive-panel" aria-hidden="true" role="dialog" aria-modal="true" aria-label="历史日报"><div class="archive-sheet"><div class="archive-top"><h2 class="serif">日报归档</h2><button class="archive-close" type="button">× 关闭</button></div><button class="archive-current" type="button">当前期 · 返回正文</button>'+rows+'<a href="../index.html">打开完整归档首页 →</a></div></div>'
ARCHIVE_JS=r"""<script>(()=>{const p=document.getElementById('archive-panel'), close=p.querySelector('.archive-close'), nav=[...document.querySelectorAll('.toc a,.mobilebar nav a')];let prev;
function show(){prev=document.activeElement;p.classList.add('open');p.setAttribute('aria-hidden','false');document.body.style.overflow='hidden';close.focus()}
function hide(){p.classList.remove('open');p.setAttribute('aria-hidden','true');document.body.style.overflow='';prev?.focus()}
document.querySelectorAll('[data-archive]').forEach(b=>b.addEventListener('click',show));close.addEventListener('click',hide);p.querySelector('.archive-current').addEventListener('click',hide);p.addEventListener('click',e=>{if(e.target===p)hide()});document.addEventListener('keydown',e=>{if(e.key==='Escape'&&p.classList.contains('open'))hide();if(e.key==='Tab'&&p.classList.contains('open')){const a=[...p.querySelectorAll('a[href],button')],f=a[0],l=a[a.length-1];if(e.shiftKey&&document.activeElement===f){e.preventDefault();l.focus()}else if(!e.shiftKey&&document.activeElement===l){e.preventDefault();f.focus()}}});
const mark=id=>nav.forEach(a=>a.classList.toggle('active',a.getAttribute('href')==='#'+id));nav.forEach(a=>a.addEventListener('click',()=>mark(a.hash.slice(1))));if('IntersectionObserver'in window){let r={};let o=new IntersectionObserver(es=>{es.forEach(e=>r[e.target.id]=e.isIntersecting?e.intersectionRatio:0);let id=Object.keys(r).sort((a,b)=>r[b]-r[a])[0];if(id&&r[id])mark(id)},{rootMargin:'-10% 0px -60% 0px',threshold:[0,.1,.25,.5,.75]});document.querySelectorAll('.sec[id]').forEach(x=>o.observe(x))}mark('competition')})();</script>"""

def render(d,out):
    out=Path(out); date=d["date"]; target=out/date
    if target.exists(): raise ValueError("date already exists; never overwrite, compare existing report or use another staging directory")
    e=validate(d,out)
    if e:raise ValueError("\n".join(e))
    out.mkdir(parents=True,exist_ok=True); target.mkdir()
    css=(ROOT/"templates/daily.css").read_text(encoding="utf-8")
    cards=d["cards"]; count=lambda s:sum(c["status"]=="new" and c["section"] in s for c in cards)
    title=("【模拟样例 · 非新闻】" if d["demo"] else "")+d["title"]
    head=f'<!doctype html><html lang="zh-CN"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>小柒AI日报 {date}</title><style>{css}\nsvg{{width:100%;display:block}}.news-grid svg{{width:100%}}@media(prefers-reduced-motion:reduce){{*{{animation:none!important;scroll-behavior:auto!important}}}}</style>'
    prior=read(out/"archive-data.json") if (out/"archive-data.json").exists() else read(ROOT/"references/archive-seed.json")
    body=f'<body>{archive_panel(prior,date)}<div class="progress"></div><aside class="sidebar"><div class="side-brand serif">小柒AI日报</div><div class="side-date">{date} · Asia/Shanghai</div><nav class="toc">{nav()}</nav><button type="button" data-archive class="back">全部期数 →</button><a class="back" href="../index.html">← 返回归档</a></aside><div class="mobilebar"><div class="m-title serif">小柒AI日报 · {date}</div><nav>{nav()}</nav><button type="button" data-archive class="m-back">全部期数 →</button><a class="m-back" href="../index.html">← 返回归档</a></div><main class="wrap"><div class="kicker">Creator Watch · Daily Brief</div><h1 class="serif">小柒AI日报</h1><div class="date">{esc(date)} · {esc(title)}</div><div class="hero-rule"></div><p class="conclusion">竞品 {count(["competition"])} 条 · 每日新鲜 {count(["director","method"])} 条 · AI快讯 {count(["news"])} 条</p><div class="band"><h2>今日招式 · 一句话</h2><p>{esc(d["conclusion"])}</p></div>'
    for i,(sid,name) in enumerate(SECTIONS):
        body+=f'<section class="sec {"alt" if i in (1,3) else ""}" id="{sid}"><div class="sec-head"><span class="n serif">{i+1:02d}</span><h2>{name}</h2></div>'
        if sid=="files": body+='<div class="files"><a href="日报.md">日报 Markdown</a><br><a href="方法模板.md">方法模板</a><br><a href="微信简介.html">微信简介排版</a></div>'
        elif sid=="competition":body+="".join(card(c) for c in cards if c["section"]==sid)
        elif sid=="fresh":
            for s,heading in (("director","02A · 博主导演拆解"),("method","02B · 其他博主 AI 方法")): body+=f'<div class="subsec"><h3>{heading}</h3></div>'+"".join(card(c) for c in cards if c["section"]==s)
        else:body+='<div class="news-grid">'+"".join(card(c) for c in cards if c["section"]=="news")+'</div>' if count(["news"]) else '<p>未取得合格新增；详见采集记录。</p>'
        body+='</section>'
    page=head+body+'<footer>来源可追溯 · 跨期去重 · 公共素材默认直链 · 群推送另授权</footer></main>'+ARCHIVE_JS+'</body></html>'
    for suffix in ("daily","监控日报"):write(target/f"{date}-{suffix}.html",page)
    md=[f"# {date} {title}",d["conclusion"],"## 采集记录",str(d["scan_log"])]
    methods=[f"# {date} 方法沉淀"]
    for c in cards:
        if c["status"]=="empty":md += [f'## {c["section"]} 空期',c["reason"]];continue
        md += [f'## {c["title"]}',f'来源：{c["url"]}（{c["source"]}；{c["published_at"]}；{c["metrics"]}）',c["facts"],"证据边界："+c["evidence"],"应用："+c["application"]]
        if c.get("method_steps"):methods += [f'## {c["title"]}',f'来源：{c["url"]}',"适用条件与证据："+c["evidence"],*[f'- {x}' for x in c["method_steps"]],"应用："+c["application"]]
    write(target/"日报.md","\n\n".join(md));write(target/"方法模板.md","\n\n".join(methods))
    poster_page=poster(d,title)
    for name in ("微信简介.html",f"{date}-微信简介.html",f"{date}-wechat-intro.html"):write(target/name,poster_page)
    dump(target/"report.json",d)
    records=read(out/"archive-data.json") if (out/"archive-data.json").exists() else read(ROOT/"references/archive-seed.json")
    records=[x for x in records if x["date"]!=date];records.append({"date":date,"title":title,"url":f"{date}/{date}-监控日报.html","summary":d["conclusion"],"tags":["当日新期"]});records.sort(key=lambda x:x["date"],reverse=True)
    dump(out/"archive-data.json",records)
    acss=(ROOT/"templates/archive.css").read_text(encoding="utf-8")
    links=[]
    for x in records:
        url=x["url"] if (out/x["url"]).exists() else BASE+x["url"]
        links.append(f'<a class="item" href="{esc(url)}"><div class="d">{esc(x["date"])}</div><div><h2>{esc(x["title"])}</h2><p>{esc(x["summary"])}</p><span class="open-btn">打开本期日报 →</span></div></a>')
    write(out/"index.html",f'<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>{acss}</style><div class="wrap"><div class="kicker">Creator Watch · Archive</div><h1 class="serif">小柒AI日报 · 归档</h1>{"".join(links)}</div>')
    print("RENDERED (local only)",target)

def feed_candidates(feed):
    # Only title/link/date metadata; stop after 20 entries without retrieving full articles.
    rows=[]; count=0
    with urlopen(Request(feed["url"],headers={"User-Agent":"DailyBrief/1.0"}),timeout=10) as r:
        for _,e in ET.iterparse(r,events=("end",)):
            if e.tag.rsplit("}",1)[-1] not in ("entry","item"):continue
            kids={k.tag.rsplit("}",1)[-1]:k for k in e}
            def val(k):return ((kids[k].text or "").strip() if k in kids else "")
            link=kids.get("link")
            u=link.get("href") or val("link") if link is not None else ""
            date=val("published") or val("pubDate") or val("updated")
            try:
                t=utc(date) if "T" in date else parsedate_to_datetime(date).astimezone(CST)
                if dt.datetime.now(CST)-dt.timedelta(hours=24)<=t<=dt.datetime.now(CST) and u:
                    rows.append({"title":val("title"),"url":u,"publishedAt":t.isoformat(),"source":feed["name"],"candidate_only":True})
            except (ValueError,TypeError):pass
            if len(rows)>=12:break
            e.clear()
            # Limit source scan even when all entries are stale.
            count+=1
            if count>=20:break
    return rows

def collect(out):
    # Read-only documented public endpoint. Stop on HTTP failure; no bypass.
    result={"source":"AI HOT","queried_at":dt.datetime.now(CST).isoformat(),"status":"ok","items":[]}
    url=read(ROOT/"references/sources.json")["ai_news"]["aggregator"];cur=None
    try:
        for _ in range(3):
            req=Request(url+("&"+urlencode({"cursor":cur}) if cur else ""),headers={"User-Agent":"DailyBrief/1.0","Accept":"application/json"})
            with urlopen(req,timeout=15) as r: data=json.load(r)
            for x in data["items"]:
                result["items"].append({k:x.get(k) for k in ("id","title","originalTitle","publishedAt","source","sourceName","url","sourceUrl","category")})
            cur=data.get("page",{}).get("nextCursor") or data.get("nextCursor")
            if not cur or len(result["items"])>=100:break
    except Exception as ex:result["status"]="blocked";result["error"]=str(ex)
    result["feed_status"]=[]
    for feed in read(ROOT/"references/sources.json")["ai_news"].get("feeds",[]):
        try:
            rows=feed_candidates(feed);result["items"].extend(rows);result["feed_status"].append({"name":feed["name"],"status":"ok","count":len(rows)})
        except Exception as ex:result["feed_status"].append({"name":feed["name"],"status":"blocked","error":str(ex)})
    unique={}
    for item in result["items"]:
        u=item.get("url") or item.get("sourceUrl")
        if not u:continue
        try:unique.setdefault(canon(u),item)
        except ValueError:pass
    result["items"]=list(unique.values())
    result["aihot_status"]=result["status"]
    if result["status"]=="blocked" and any(x["status"]=="ok" for x in result["feed_status"]):result["status"]="partial"
    dump(out,result);print(result["status"],len(result["items"]),"candidates, not verified news",result["feed_status"])
def main():
    p=argparse.ArgumentParser();sub=p.add_subparsers(dest="cmd",required=True)
    a=sub.add_parser("collect");a.add_argument("--out",required=True)
    for name in ("validate","render"):
        a=sub.add_parser(name);a.add_argument("--input",required=True);a.add_argument("--out",required=True)
    x=p.parse_args()
    if x.cmd=="collect":collect(x.out);return
    d=read(x.input)
    if x.cmd=="validate":
        errors=validate(d,x.out)
        if errors:raise ValueError("\n".join(errors))
        print("PASS structural checks ONLY")
    else:render(d,x.out)
if __name__=="__main__":
    try:main()
    except (ValueError,KeyError,TypeError) as ex:print("FAIL:",ex,file=sys.stderr);sys.exit(1)
