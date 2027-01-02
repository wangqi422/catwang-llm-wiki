"""Deterministic local validation and rendering for Creator Watch. No publishing or messaging."""
import argparse, datetime as dt, hashlib, html, json, re, sys
from pathlib import Path
from urllib.parse import urlsplit, parse_qs, urlencode, urlunsplit
from urllib.request import Request, urlopen
from urllib.error import HTTPError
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
    body=f'<body><div class="progress"></div><aside class="sidebar"><div class="side-brand serif">小柒AI日报</div><div class="side-date">{date} · Asia/Shanghai</div><nav class="toc">{nav()}</nav><a class="back" href="../index.html">← 返回归档</a></aside><div class="mobilebar"><div class="m-title serif">小柒AI日报 · {date}</div><nav>{nav()}</nav><a class="m-back" href="../index.html">← 返回归档</a></div><main class="wrap"><div class="kicker">Creator Watch · Daily Brief</div><h1 class="serif">小柒AI日报</h1><div class="date">{esc(date)} · {esc(title)}</div><div class="hero-rule"></div><p class="conclusion">竞品 {count(["competition"])} 条 · 每日新鲜 {count(["director","method"])} 条 · AI快讯 {count(["news"])} 条</p><div class="band"><h2>今日招式 · 一句话</h2><p>{esc(d["conclusion"])}</p></div>'
    for i,(sid,name) in enumerate(SECTIONS):
        body+=f'<section class="sec {"alt" if i in (1,3) else ""}" id="{sid}"><div class="sec-head"><span class="n serif">{i+1:02d}</span><h2>{name}</h2></div>'
        if sid=="files": body+='<div class="files"><a href="日报.md">日报 Markdown</a><br><a href="方法模板.md">方法模板</a><br><a href="微信简介.html">微信简介排版</a></div>'
        elif sid=="competition":body+="".join(card(c) for c in cards if c["section"]==sid)
        elif sid=="fresh":
            for s,heading in (("director","02A · 博主导演拆解"),("method","02B · 其他博主 AI 方法")): body+=f'<div class="subsec"><h3>{heading}</h3></div>'+"".join(card(c) for c in cards if c["section"]==s)
        else:body+='<div class="news-grid">'+"".join(card(c) for c in cards if c["section"]=="news")+'</div>' if count(["news"]) else '<p>未取得合格新增；详见采集记录。</p>'
        body+='</section>'
    page=head+body+'<footer>来源可追溯 · 跨期去重 · 公共素材默认直链 · 群推送另授权</footer></main></body></html>'
    for suffix in ("daily","监控日报"):write(target/f"{date}-{suffix}.html",page)
    md=[f"# {date} {title}",d["conclusion"],"## 采集记录",str(d["scan_log"])]
    methods=[f"# {date} 方法沉淀"]
    for c in cards:
        if c["status"]=="empty":md += [f'## {c["section"]} 空期',c["reason"]];continue
        md += [f'## {c["title"]}',f'来源：{c["url"]}（{c["source"]}；{c["published_at"]}；{c["metrics"]}）',c["facts"],"证据边界："+c["evidence"],"应用："+c["application"]]
        if c.get("method_steps"):methods += [f'## {c["title"]}',f'来源：{c["url"]}',"适用条件与证据："+c["evidence"],*[f'- {x}' for x in c["method_steps"]],"应用："+c["application"]]
    write(target/"日报.md","\n\n".join(md));write(target/"方法模板.md","\n\n".join(methods))
    short="".join(f'<li>{esc(c["title"])}</li>' for c in cards if c["status"]=="new")
    write(target/"微信简介.html",f'<!doctype html><meta charset="utf-8"><style>body{{margin:0;background:#F2EEDF;color:#2A241B;font:28px/1.6 sans-serif;width:1080px;min-height:1440px;padding:64px;box-sizing:border-box}}h1{{font-size:76px}}li{{margin:10px 0}}</style><h1>小柒AI日报</h1><p>{esc(date)} · {esc(title)}</p><h2>{esc(d["conclusion"])}</h2><ul>{short}</ul>')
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
    dump(out,result);print(result["status"],len(result["items"]),"candidates, not verified news")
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
