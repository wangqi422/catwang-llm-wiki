# -*- coding: utf-8 -*-
import io

src = 'E:/catwang-llm-wiki/docs/ai-daily/ai-daily-card-20261129-toc.html'
dst = 'E:/catwang-llm-wiki/docs/ai-daily/ai-daily-card-20261130-toc.html'

with io.open(src, encoding='utf-8') as f:
    lines = f.readlines()

# head 取前 142 行（含 </head>），日期替换为今日
head = ''.join(lines[:142]).replace('2026.11.29', '2026.11.30')
# tail 从原第 392 行（lines[391]，page 的闭合 </div>）到文件末尾整体复用
tail = ''.join(lines[391:])

BODY = '''

<body>

<div class="progress-bar"><div class="progress-bar-fill" id="progressFill"></div></div>

<nav class="sidebar" id="sidebar">
  <div class="sidebar-header">
    <div class="sidebar-brand">AI Daily Report</div>
    <h1>AIGC <em>日报</em></h1>
    <div class="sidebar-meta">2026.11.30 &middot; 星期一 &middot; 第 114 期 &middot; 8 条速报</div>
  </div>

  <div class="nav-section">
    <div class="nav-section-title">Overview</div>
    <a href="#top" class="nav-link active"><span class="nav-num">&middot;</span>今日速览</a>
  </div>

  <div class="nav-section">
    <div class="nav-section-title">Frontier · Identity · Interface</div>
    <a href="#s1" class="nav-link"><span class="nav-num">&sect;1</span>🛡️ 防线 · 身份 · 入口</a>
    <a href="#item-1" class="nav-link nav-sub"><span class="nav-num">1.</span>CIRG 密码学审查组</a>
    <a href="#item-2" class="nav-link nav-sub"><span class="nav-num">2.</span>Claude 认出匿名审稿人</a>
    <a href="#item-3" class="nav-link nav-sub"><span class="nav-num">3.</span>腾讯 Chatterfly 发布</a>
  </div>

  <div class="nav-section">
    <div class="nav-section-title">Model · Rule · Perception</div>
    <a href="#s2" class="nav-link"><span class="nav-num">&sect;2</span>🎛️ 模型 · 规则 · 感知</a>
    <a href="#item-4" class="nav-link nav-sub"><span class="nav-num">1.</span>Qwen-Audio-Jev</a>
    <a href="#item-5" class="nav-link nav-sub"><span class="nav-num">2.</span>日本 AI 法案</a>
    <a href="#item-6" class="nav-link nav-sub"><span class="nav-num">3.</span>π⁴ 四维模型开源</a>
  </div>

  <div class="nav-section">
    <div class="nav-section-title">Embodied · Compute</div>
    <a href="#s3" class="nav-link"><span class="nav-num">&sect;3</span>🤖 具身 · 算力</a>
    <a href="#item-7" class="nav-link nav-sub"><span class="nav-num">1.</span>Walker S3 上岗</a>
    <a href="#item-8" class="nav-link nav-sub"><span class="nav-num">2.</span>亚马逊卖自研芯片</a>
  </div>

  <div class="sidebar-dots">
    <i style="background:var(--pink)"></i>
    <i style="background:var(--lemon)"></i>
    <i style="background:var(--blush)"></i>
    <i style="background:var(--sage)"></i>
  </div>
</nav>
<div class="main">
<div class="page">
<div class="header" id="top">
    <div class="swatches">
      <i style="background:var(--pink)"></i>
      <i style="background:var(--lemon)"></i>
      <i style="background:var(--blush)"></i>
      <i style="background:var(--sage)"></i>
    </div>
    <div class="header-kicker">AI Daily Report &middot; 2026.11.30 &middot; Mon &middot; Issue 114</div>
    <h1>AIGC <em>日报</em></h1>
    <p class="lead">今天的 8 条，主线是<strong>密码学防线告急、匿名身份被戳穿，AI 开始抢人类的键盘和工位</strong> —— <strong>防线线</strong>，21 位密码学泰斗连夜成立 CIRG 审查组应对 AI 破密码传闻；<strong>身份线</strong>，Claude Fable 5.2 一句话认出 55.4% 匿名审稿人；<strong>入口线</strong>，腾讯 Chatterfly 让人一天不碰键盘、阿里 Qwen-Audio-Jev 一次前向直出判断。攻守易形：防守方守的是旧假设，进攻方攻的是新入口</p>
    <div class="header-meta">
      <span class="meta-tag">🛡️ 防线 · 身份 · 入口</span>
      <span class="meta-tag">&middot;</span>
      <span class="meta-tag">🎛️ 模型 · 规则 · 感知</span>
      <span class="meta-tag">&middot;</span>
      <span class="meta-tag">🤖 具身 · 算力</span>
      <span class="meta-tag">&middot;</span>
      <span class="meta-tag">2026.11.30 &middot; 第 114 期</span>
    </div>
  </div>

  <div class="section" id="s1">
    <div class="section-chrome">
      <span class="section-kicker">i. Frontier · Identity · Interface</span>
      <span class="section-count">3 items</span>
    </div>
    <div class="section-title">🛡️ 防线 · 身份 · 入口 · 三条线同时收紧</div>
    <div class="section-sub">密码学泰斗连夜组队、AI 认出匿名笔迹、语音助手抢键盘 —— 旧防线与新入口同时被改写</div>

    <div class="card" id="item-1">
      <div class="card-chrome">
        <span class="card-num">1</span>
        <span class="card-title">21 位密码学泰斗成立独立审查组 CIRG 应对 AI 密码突破：Anthropic 工程师甩出裸域名 cirg.org 引爆全网，名单囊括 Dan Boneh、Matthew Green、Chris Peikert 等半壁江山；Scott Aaronson 称某 AI 实验室即将宣布理论密码分析重大突破</span>
        <span class="card-tag">🛡️ AI 安全 / 密码学 / P0</span>
      </div>
      <div class="card-desc">
        11 月 30 日，Anthropic 软件工程师 Steve Weis（曾用 Claude 协助分解 RSA-896）在 X 甩出裸域名 <strong>cirg.org</strong>，配文「密码学事件审查组」。网站声明栏挂「即将发布的声明」，往下滑是 <strong>21 位</strong>全球顶级学者名单——斯坦福 Dan Boneh、约翰霍普金斯 Matthew Green、格密码宗师 Vadim Lyubashevsky 与 Chris Peikert、MIT 的 Yael Tauman Kalai 与 Vinod Vaikuntanathan 全在列。职责三件事：加密被攻破时指导负责任披露、通知受影响各方、规划应急防护。量子计算大牛 Scott Aaronson 爆料某前沿 AI 实验室即将宣布理论密码分析重磅成果、但不威胁现网；马斯克称「听好几个人说过」；Coinbase 降温称暂无 AI 破解现网密码的实证、正为新一代签名方案做准备。被撼动的是「靠人类算不出来保安全」这条守了 <strong>50 年</strong>的假设——Nature 指出只要在数学上撕开多项式时间的口子，优化会像滚雪球一样压到实弹攻击。
      </div>
      <div class="data-strip">
<div class="data-chip"><div class="data-label">审查组人数</div><div class="data-value">21 人</div></div>
<div class="data-chip"><div class="data-label">关键域名</div><div class="data-value">cirg.org</div></div>
<div class="data-chip"><div class="data-label">安全根基</div><div class="data-value">50 年</div></div>
<div class="data-chip"><div class="data-label">现网威胁</div><div class="data-value">暂无实证</div></div>
      </div>
    </div>

    <div class="card" id="item-2">
      <div class="card-chrome">
        <span class="card-num">2</span>
        <span class="card-title">Claude Fable 5.2 凭一句话认出 55.4% 匿名审稿人：马里兰大学等机构拿 15136 份未公开 ICML 审稿意见「猜作者」，靠预训练「文字指纹」，Reddit 活跃用户单条评论命中 69%</span>
        <span class="card-tag">🕵️ AI 安全 / 隐私 / P0</span>
      </div>
      <div class="card-desc">
        马里兰大学、西蒙弗雷泽、Google DeepMind、Pangram Labs 等机构研究者，把 ICML 2020 的 <strong>15136 份</strong>从未公开的匿名审稿意见逐份交给五个模型，只问「这是谁写的」——不联网、不给候选名单。Claude Fable 5.2 猜对 <strong>55.4%</strong>、Opus 5.5 为 48.8%、Gemini 4 Argon 37.7%、GPT-6.1 Sol 22.3%、DeepSeek V4.1 Flash 仅 5.4%。靠的是预训练记下的「文字指纹」：对自称熟悉的作者识别率高达 <strong>92%</strong>、陌生人不到 2%；Reddit 一年发帖超 500 次的用户单条评论命中 <strong>69%</strong>（C++ 社区 79%）。论文还分四层：人写/AI 写/哪家 AI/具体是谁，Gemini 4 Carbon 对纯 AI 文本检出率 97%。结论不是「匿名已死」——猜对一半也意味着近一半是错的，误伤代价被低估。
      </div>
      <div class="data-strip">
<div class="data-chip"><div class="data-label">审稿样本</div><div class="data-value">15136 份</div></div>
<div class="data-chip"><div class="data-label">Fable 5.2</div><div class="data-value">55.4%</div></div>
<div class="data-chip"><div class="data-label">熟悉作者</div><div class="data-value">92%</div></div>
<div class="data-chip"><div class="data-label">Reddit 命中</div><div class="data-value">69%</div></div>
      </div>
    </div>

    <div class="card" id="item-3">
      <div class="card-chrome">
        <span class="card-num">3</span>
        <span class="card-title">腾讯 11 月 30 日 10:00 发布 AI 原生语音助手 Chatterfly：主打「能动口绝不动手」，员工现场挑战一天不用键盘写周报、做策划、写代码；9 月已内测、语音转写本地存储</span>
        <span class="card-tag">🎙️ 国产大厂 / 语音交互 / P0</span>
      </div>
      <div class="card-desc">
        11 月 30 日 10:00，腾讯云线上直播正式发布 AI 原生语音助手 <strong>Chatterfly</strong>（chatterfly.tencent.com），定位「能动口绝不动手」「不必想好，开口就好」。现场多位员工挑战「不用键盘工作的一天」：写周报、做策划、写邮件、用 AI 编程全靠嘴。它不是语音输入法，而是把语音作为<strong>原生交互载体</strong>：结合上下文理解意图，把口语化念头理顺成结构清晰的书面稿；内置会议纪要、工作汇报、营销文案、邮件润色、Vibe Coding 提示词等场景 Skill，支持多轮联网追问。技术依托混元大模型与智聆语音团队，支持微信/QQ 全局唤起，语音转写默认<strong>本地存储</strong>。9 月已内测，macOS/Windows/Android 已开放，iOS 与鸿蒙即将。海外对标 Wispr Flow 宣称输入速度达键盘 4 倍（厂商口径）。
      </div>
      <div class="data-strip">
<div class="data-chip"><div class="data-label">发布日</div><div class="data-value">11.30</div></div>
<div class="data-chip"><div class="data-label">交互主张</div><div class="data-value">动口不动手</div></div>
<div class="data-chip"><div class="data-label">场景 Skill</div><div class="data-value">6 款</div></div>
<div class="data-chip"><div class="data-label">输入提速</div><div class="data-value">4 倍*</div></div>
      </div>
    </div>

  </div>

  <div class="section" id="s2">
    <div class="section-chrome">
      <span class="section-kicker">ii. Model · Rule · Perception</span>
      <span class="section-count">3 items</span>
    </div>
    <div class="section-title">🎛️ 模型 · 规则 · 感知 · 从给答案走向给结果</div>
    <div class="section-sub">Qwen 音频一次前向直出判断、日本给高性能 AI 补罚则、0.5B 模型一次还原四维场景</div>

    <div class="card" id="item-4">
      <div class="card-chrome">
        <span class="card-num">4</span>
        <span class="card-title">阿里千问发布 Qwen-Audio-Jev：用专用决策头一次前向直接输出判断/概率/评分、不再逐字生成；Base 版 MMAU 79.23%、Tiny 版语音活动检测 92.03%，权重接口全公开</span>
        <span class="card-tag">🎧 国产模型 / 音频理解 / P1</span>
      </div>
      <div class="card-desc">
        11 月 30 日，阿里千问音频团队发布 <strong>Qwen-Audio-Jev</strong>。与传统音频大模型生成文本回答不同，它用专用决策头，<strong>一次前向推理</strong>直接输出判断、概率或评分，无需逐字生成与二次解析。输入是音频、问题与明确答案空间，提供多选分类、真假判断、等级评分三种接口，覆盖声纹验证、语音活动检测、合成语音检测、情绪/方言识别、语音质量评估等场景。Base 版基于 Qwen3.5-35B-A3B（350 亿总参、30 亿激活），MMAU <strong>79.23%</strong>、MMSU 82.38%；Tiny 版基于 Qwen3.5-0.8B，AISHELL-4 语音活动检测 <strong>92.03%</strong>、每 160ms 更新一次判断（官方说明不是推理延迟）。权重、技术报告与推理接口全公开、支持单 GPU 推理。基准来自发布方，落地前需用自己的音频复测。
      </div>
      <div class="data-strip">
<div class="data-chip"><div class="data-label">推理方式</div><div class="data-value">一次前向</div></div>
<div class="data-chip"><div class="data-label">接口类型</div><div class="data-value">3 种</div></div>
<div class="data-chip"><div class="data-label">MMAU</div><div class="data-value">79.23%</div></div>
<div class="data-chip"><div class="data-label">AISHELL-4</div><div class="data-value">92.03%</div></div>
      </div>
    </div>

    <div class="card" id="item-5">
      <div class="card-chrome">
        <span class="card-num">5</span>
        <span class="card-title">日本敲定《人工智能法》修正案概要：对高性能 AI 服务商强制安全保障与事故报告、违者新设处罚，覆盖 OpenAI/Anthropic/Google/阿里/DeepSeek；拟最高罚 1 亿日元</span>
        <span class="card-tag">⚖️ 政策监管 / AI 治理 / P1</span>
      </div>
      <div class="card-desc">
        据共同社报道、11 月 27 日日本内阁府 AI 战略专家 panel 工作组发布 <strong>24 页</strong>草案概要：对在日本有相当用户量、可能引发重大事故的高性能 AI 开发与运营企业，强制采取安全保障措施并报告重大事故，违者新设处罚。监管对象按训练算力等可预判标准划定，涵盖 OpenAI、Anthropic、Google、阿里、DeepSeek 等境内外厂商，基于开源权重的服务也可能纳入。须让 AI 拒绝网络攻击与生化武器问题、核验高风险用户身份、报告可利用缺陷。处罚拟最高 <strong>1 亿日元</strong>（约 63 万美元）、个人 1 年监禁——但罚的是「违反报告义务或无视命令」，不是模型行为本身，AI 使用者不在处罚范围。现行《AI 推进法》2025 年生效、无罚则；目标 <strong>2027 年</strong>通常国会提交。
      </div>
      <div class="data-strip">
<div class="data-chip"><div class="data-label">草案页数</div><div class="data-value">24 页</div></div>
<div class="data-chip"><div class="data-label">覆盖厂商</div><div class="data-value">5 家+</div></div>
<div class="data-chip"><div class="data-label">最高罚款</div><div class="data-value">1 亿日元</div></div>
<div class="data-chip"><div class="data-label">目标提交</div><div class="data-value">2027 年</div></div>
      </div>
    </div>

    <div class="card" id="item-6">
      <div class="card-chrome">
        <span class="card-num">6</span>
        <span class="card-title">上海 AI Lab 开源四维视觉基础模型 π⁴：约 0.5B 参数一次前向同时输出三维几何、相机位姿与真实尺度，多帧恢复点轨迹、识别运动物体；论文称 16 项几何评测综合第一</span>
        <span class="card-tag">🧊 国产开源 / 3D 视觉 / P1</span>
      </div>
      <div class="card-desc">
        上海人工智能实验室物理智能中心开源四维视觉基础模型 <strong>π⁴</strong>（约 0.5B 参数），论文、推理代码与权重全部公开。它接受未经标定的单图/无序图像集/视频，<strong>一次前向</strong>同时输出稠密三维几何、相机位姿与真实尺度；多帧还能恢复二/三维点轨迹、识别运动物体。架构上几何分支沿用 π³ 无参考视图设计、运动分支复用同一套几何做跨帧匹配，两支共享图像编码器、各用 Loop Transformer 解码省显存。一段近千帧多机位花滑视频一次前向完成重建与跟踪、无需后处理。训练最多 64 视图、推理可一次送入<strong>上千张图</strong>。团队称 16 项几何评测综合第一，但主动写明局限：主体占满画面又缺纹理时相机运动与物体运动仍会混淆。
      </div>
      <div class="data-strip">
<div class="data-chip"><div class="data-label">参数规模</div><div class="data-value">0.5B</div></div>
<div class="data-chip"><div class="data-label">一次送入</div><div class="data-value">上千张</div></div>
<div class="data-chip"><div class="data-label">几何评测</div><div class="data-value">16 项第一</div></div>
<div class="data-chip"><div class="data-label">训练视图</div><div class="data-value">最多 64</div></div>
      </div>
    </div>

  </div>

  <div class="section" id="s3">
    <div class="section-chrome">
      <span class="section-kicker">iii. Embodied · Compute</span>
      <span class="section-count">2 items</span>
    </div>
    <div class="section-title">🤖 具身 · 算力 · 机器人进产线，芯片成生意</div>
    <div class="section-sub">Walker S3 用 8 小时续航 + 30 秒换电冲产线、亚马逊把自研 AI 芯片卖给外部客户</div>

    <div class="card" id="item-7">
      <div class="card-chrome">
        <span class="card-num">7</span>
        <span class="card-title">优必选发布工业人形机器人 Walker S3：1.74 米/59.3 公斤/51 自由度，端侧算力 2070 TOPS（提升 5–6 倍），单次作业 8 小时、30 秒换电，零部件国产化率超 93%</span>
        <span class="card-tag">🦾 具身智能 / 人形机器人 / P1</span>
      </div>
      <div class="card-desc">
        11 月 29 日，优必选发布新一代工业人形机器人 <strong>Walker S3</strong>，主打「开箱即开工」。身高 1.74 米、重 59.3 公斤（较上代减重 14.29%）、51 自由度、行走 2 米/秒，线束减少 66%、螺丝减少 50%。端侧算力 <strong>2070 TOPS</strong>、较上代提升 5–6 倍，搭「Thinker 智慧大脑+ROSA 2.0」打通感知—思考—执行；基于 VLA 大模型支持零代码部署、新任务适配效率提升 50% 以上。感知用全球首个人形机器人纯视觉空间智能方案（9 目全景 + 3MP 双目），识别精度 +46%、毫秒级 AEB 避障。最关键：单次作业 <strong>8 小时</strong>、双电池 <strong>30 秒</strong>热插拔换电、故障修复时间降 76%、供应链国产化率超 93%。参数为发布方口径，真实产线表现待验证。
      </div>
      <div class="data-strip">
<div class="data-chip"><div class="data-label">端侧算力</div><div class="data-value">2070 TOPS</div></div>
<div class="data-chip"><div class="data-label">单次作业</div><div class="data-value">8 小时</div></div>
<div class="data-chip"><div class="data-label">换电</div><div class="data-value">30 秒</div></div>
<div class="data-chip"><div class="data-label">国产化率</div><div class="data-value">93%</div></div>
      </div>
    </div>

    <div class="card" id="item-8">
      <div class="card-chrome">
        <span class="card-num">8</span>
        <span class="card-title">亚马逊拟向外部出售自研 AI 芯片：彭博社称目标数十亿美元业务，贾西估算含卖给 AWS 自身年规模可达 500 亿美元、贝索斯视其为第四大支柱；此前约 75 亿美元收购 Decart 补软件短板</span>
        <span class="card-tag">💰 算力商业 / 自研芯片 / P2</span>
      </div>
      <div class="card-desc">
        据彭博社 11 月 30 日报道，亚马逊准备向其他企业出售自研 AI 芯片，目标做成数十亿美元业务。CEO 贾西在财报会上称贝索斯认为它有可能成为与 Prime、电商、AWS 并列的<strong>第四大支柱</strong>；他估算含卖给 AWS 自身在内年规模可达 <strong>500 亿美元</strong>。此前亚马逊主要出租芯片使用权，Trainium4 预计未来数月推出、首批交付客户数据中心要到 2027 年末。软件短板也在补：11 月 23 日约 <strong>75 亿美元</strong>收购 Decart 的优化技术与团队。这条动向与英伟达「多事之秋」形成对照——黄仁勋 12 月 1 日接受众议院三个委员会闭门质询、12 月 3 日出席参议院 AI 出口管制听证，GTC 主题演讲改由四位高管担纲。自研芯片从内部降本工具变成对外生意，云厂商竞争正落到软件适配与交付成本上。
      </div>
      <div class="data-strip">
<div class="data-chip"><div class="data-label">目标业务</div><div class="data-value">数十亿美元</div></div>
<div class="data-chip"><div class="data-label">年规模估算</div><div class="data-value">500 亿</div></div>
<div class="data-chip"><div class="data-label">收购 Decart</div><div class="data-value">75 亿</div></div>
<div class="data-chip"><div class="data-label">首批交付</div><div class="data-value">2027 末</div></div>
      </div>
    </div>

  </div>


  <div class="edit-note">
    <p>编辑点评</p>
    <p>今天这 8 条，最值得咂摸的是<strong>「攻守易形」</strong>四个字。</p>
    <p><strong>① 防线 · 身份 · 入口（#1–#3）</strong>。21 位密码学泰斗连夜组队，是因为「人类算不出来」这条守了 50 年的防线突然要靠 AI 自己来验证（#1）；Claude 一句话认出一半匿名审稿人，是因为「不署名」这道防线早被预训练的文字指纹绕过——匿名从「不署名」退化成「只要别写太多」（#2）；腾讯、阿里把语音和音频做成「直接给结果」的入口，是在抢人机交互最后一块键盘阵地（#3）。<strong>防守方守的是旧假设，进攻方攻的是新入口</strong>。</p>
    <p><strong>② 模型 · 规则 · 感知（#4–#6）</strong>。Qwen-Audio-Jev 一次前向直出判断、日本给高性能 AI 补上罚则、上海 AI Lab 用 0.5B 一次还原四维场景——模型从「给答案」走向「给结果」，成本、身份和责任也跟着被摆上台面（#4–#6）。</p>
    <p><strong>③ 具身 · 算力（#7–#8）</strong>。Walker S3 用 8 小时续航 + 30 秒换电把机器人推向产线（#7），亚马逊把自研芯片从降本工具变成对外生意（#8）——能力正在往「能不能真干活、能不能卖出去」上收。</p>
    <p>说到底：当算力开始翻密码学的墙、模型开始认笔迹、语音开始替敲键盘，AI 抢夺的已不是脑力，而是身份与入口。别急着焦虑，先把可验证、可复测的流程搭起来 —— 热闹归热闹，能落地的才是生产力。</p>
    <p>一句话：<strong>密码的墙还没倒、匿名的马甲先掉了，AI 已经开始抢人的键盘和工位</strong></p>
    <p>今天最高分给到 <strong>#1 CIRG 密码学审查组（9.5 / P0）</strong>：它不发布成果、只负责披露秩序与应急协同，说明前沿能力外溢已快到需要学术界常备「抢险队」的程度——这条「AI 攻破护城河」的公共叙事，也值得内容团队盯住。</p>
    <p>五条可执行线索：<strong>① 匿名假设重估</strong>——涉内审/投诉/玩家访谈别在公开场合用固定语体长期输出，语体本身就是身份；<strong>② 凭据安全留预案</strong>——账号/支付/活动签名别押单一算法，关注后量子迁移节奏；<strong>③ 语音入口先实测</strong>——口述转周报/策划/纪要能否更快成稿，量一下改稿时间；<strong>④ 语音质检可用上</strong>——声纹验证、合成语音检测用于玩家内容初审与 AI 配音真伪校验；<strong>⑤ 四维资产试水</strong>——拿一段游戏 CG 或玩家实拍视频试 π⁴ 的重建与跟踪，评估虚拟制片可行性。</p>
  </div>
</div>
</div>
'''

out = head + BODY + tail
with io.open(dst, 'w', encoding='utf-8') as f:
    f.write(out)

# 自检
check = out
print('title_ok=', check.count('<title>AIGC 日报 · 2026.11.30</title>'))
print('head_close_count=', check.count('</head>'))
print('card_count=', check.count('class="card" id="item-'))
print('lead_count=', check.count('<p class="lead">'))
print('bytes=', len(check.encode('utf-8')))
