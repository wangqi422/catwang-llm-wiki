const fs = require('fs');
const path = require('path');

const repo = __dirname;
const src = path.join(repo, 'docs/ai-daily/ai-daily-card-20261130-toc.html');
const out = path.join(repo, 'docs/ai-daily/ai-daily-card-20261201-toc.html');

const lines = fs.readFileSync(src, 'utf8').split('\n');
// head = lines[0..141] (line 142 = </head>), tail = from back-to-top button (line 397 => index 396)
const head = lines.slice(0, 142).join('\n')
  .replace('AIGC 日报 · 2026.11.30', 'AIGC 日报 · 2026.12.01');
const tail = lines.slice(396).join('\n'); // from <button class="back-to-top"...> to end

const cards = [
  {
    n: 1,
    title: 'Anthropic 同日踩下两脚刹车：CEO Amodei 把下一代模型预训练至少推迟六周、设 14 天 RSI 等待期、百余骨干转岗安全，提出五项立法原则；同步官宣 Claude 找到针对后量子格密码 ML-KEM/ML-DSA 的渐近更快量子算法但强调无现实影响；Altman 与 Brockman 发文提议给超级智能设动态上限呼应',
    tag: '🛑 AI 治理 / 密码学 / P0',
    desc: '刚上市不久的 Anthropic 一口气投下两枚重磅：CEO Dario Amodei 发《We Must Pace the Frontier, Part 2》，把下一代前沿模型预训练从 11 月推到明年 1 月、至少<strong>六周</strong>，不达标继续拖；近月已将数十名 RL/预训练/推理骨干转岗安全、另增调 100 多人，并设 <strong>14 天</strong>等待期——新模型训练完成后两周内不得用于研发下一代。文章提出五项立法原则：强制风险评估、独立审计、员工级权限评估员、限制递归自我改进、按能力门槛限速。同期官宣 Claude 找到针对格密码 <strong>ML-KEM/ML-DSA</strong> 的渐近更快量子算法，但反复强调"无现实影响"、需配合可用量子计算机，21 位密码学家的 CIRG 已上线声明页。几小时后 OpenAI 的 Altman 与 Brockman 发文《人类必须掌控未来》提议给超级智能设动态能力上限呼应。两大对手同日"限速"，Anthropic 股价当日涨超 15%。',
    chips: [['预训练推迟','至少 6 周'],['RSI 等待期','14 天'],['立法原则','5 项'],['当日股价','+15%']]
  },
  {
    n: 2,
    title: 'Cursor 被收购 108 天后正式更名 Grok Build，AI 编程窗口从零重写：摆脱 VS Code 内部架构、响应速度提升 3 倍、整体 3–10 倍且内存更低，支持数百智能体并行；重写本身由小团队用 Grok Build 多智能体协作在数周内完成',
    tag: '✍️ 行业整合 / AI 编程 / P0',
    desc: '11 月 30 日，马斯克旗下 SpaceX 宣布把 SpaceXSI 与 Cursor 的 AI 编程产品统一到 <strong>Grok Build</strong> 品牌——距 8 月以 <strong>600 亿美元</strong>隐含估值收购 Anysphere、完成交割已过去 108 天。官方："今天，Cursor 变成了 Grok Build。我们还从头重写了它，速度达到此前的 3 至 10 倍。"核心升级是桌面端 Agents Window 全面重写：不再依赖 VS Code 内部架构、耗时任务移到独立线程，交互响应速度提升 <strong>3 倍</strong>、长对话切换从数秒到近乎即时，可支持数十至数百智能体并行。更耐人寻味的是，这次重写本身就借助 Grok Build 的 Projects 功能、由一支工程师/PM/设计师小队用多智能体协作在数周内完成。TUI 接入 Anthropic/Google/开源模型、可续接 Claude Code 与 Codex 会话；12 月 7 日起 @Cursor 需改 @Build。',
    chips: [['收购估值','600 亿'],['更名用时','108 天'],['整体提速','3–10x'],['并行智能体','数百']]
  },
  {
    n: 3,
    title: 'AWS 在 re:Invent 前夕推出 AI 原生办公三件套 Quick Docs / Quick Sheets / Quick Slides：让员工与 AI 智能体在同一份文档中协作（可追踪修订与"代理光标"），Quick Sheets 支持 500+ 函数、Rust 引擎核心由 AI 代理群编写，直接挑战 Office 与 Workspace',
    tag: '📄 海外大厂 / AI 办公 / P0',
    desc: '11 月 30 日，亚马逊宣布升级 AI 办公平台 AWS Quick，新增 <strong>Quick Docs / Quick Sheets / Quick Slides</strong> 三款 AI 原生工具，主打让员工与 AI 智能体在同一份文档中协作——AI 依据连接的企业信息提修改建议、用户决定是否采纳，改动可追踪修订并带"代理光标"。Quick 被定位为企业级"工作操作系统"，以任务（而非文件）为单位，从对话直接生成文档、表格与演示。Quick Sheets 支持 <strong>500+ 函数</strong>与透视表、Rust 计算引擎核心由 AI 代理群"Swarmi"编写、可连 AWS 数据库自动更新。三款兼容导入导出 Word/Excel/PPT：Docs 12 月预览、另两款明年 1 月预览，商业版每用户每月约 3–40 美元；并与惠普合作 2027 年在部分 AI PC 上云端+本地混合运行。',
    chips: [['办公工具','3 款'],['表格函数','500+'],['月费区间','3–40$'],['Docs 预览','12 月']]
  },
  {
    n: 4,
    title: '阶跃星辰 12 月 1 日凌晨正式上线旗舰 Step 5：Artificial Analysis 智能指数较预览版 +11 至 40 分，跑完整套评测平均输出 token 减少约 38%、单任务成本 3.94→2.53 美元；匿名模型 HungerG 被认领为早期测试版、曾冲进 OpenCode 周调用量前三',
    tag: '🇨🇳 国产模型 / 旗舰发布 / P0',
    desc: '12 月 1 日凌晨，阶跃星辰正式上线新一代旗舰基座模型 <strong>Step 5</strong>。第三方机构 Artificial Analysis 综合智能指数从预览版约 29 分升至 <strong>40 分</strong>（+11），智能体任务性能超越 Preview；更值得注意的效率数据：跑完整套评测平均输出 token 减少约 <strong>38%</strong>，单任务成本从 3.94 降到 2.53 美元——"更聪明"和"更省"同时发生。API 支持接入现有 agent harness。伏笔埋在几天前：匿名模型 HungerG 未挂品牌登陆 OpenCode、Qoder 就凭限免冲进 OpenCode 周调用量前三；11 月 30 日印奇发视频认领其为 Step 5 早期测试版。定价维持每百万输入 7 元、输出 20 元、100 万上下文。但 40 分仍低于同价位中位数约 44 分、且未开放权重——闭源路线与价位竞争力是必须写明的两处短板。',
    chips: [['智能指数','40 分'],['较预览版','+11'],['输出 token','-38%'],['上下文','100 万']]
  },
  {
    n: 5,
    title: '英伟达宣布在以色列大规模扩建 AI 基础设施：联合四家伙伴到 2030 年前分阶段部署超 20 万块 Blackwell/Rubin GPU，媒体估算价值 200–300 亿美元；同日扩大出口管制合规计划、新设首席合规官、要求非美 Neocloud 用 Fleet Intelligence 验证 GPU 身份位置',
    tag: '🏭 算力基建 / 出口管制 / P0',
    desc: '11 月 30 日，英伟达宣布联合 Crusoe、Highrise AI、Nebius、SDS AI 四家伙伴在以色列建设多个 AI 工厂，到 <strong>2030 年前</strong>分阶段部署超 <strong>20 万块</strong> Blackwell 与 Rubin GPU、配套 Grace/Vera CPU；媒体估算项目价值 200–300 亿美元（官方未披露成本）。Nebius 已签超 200 兆瓦电力，SDS AI 2027 年先部署 30240 块 Rubin、逐步扩至 10 万块。同日英伟达还宣布扩大国家安全与出口管制合规计划：要求非美新兴云服务商用 <strong>Fleet Intelligence</strong> 验证 GPU 身份与位置、配合 BIS 审计（已覆盖超 10 万块数据中心 GPU）；新设直接向 CEO 与董事会汇报的首席合规官、首席安全官与全球情报/国家安全副总裁。"建工厂"与"上合规锁"同日发布，被解读为扩产能与回应走私挪用的双重动作。',
    chips: [['部署 GPU','20 万块'],['完成节点','2030 年'],['估算价值','200–300 亿'],['芯片追踪','10 万块+']]
  },
  {
    n: 6,
    title: 'Google 团队用 Gemini 4 Carbon 驱动的智能体，宣称证明困扰 69 年的三维 Hadwiger 覆盖猜想：任意 3D 凸体可被 8 个更小副本覆盖，一步把已知上界从 14 压到紧上界 8；另一套智能体在 Lean 4 中形式化、跨 34 文件 13725 行代码零未证明缺口',
    tag: '📐 AI 数学 / 形式化验证 / P1',
    desc: 'Google 研究者 Dror Aiger、Goran Žužić 与 UIUC 的 Sariel Har-Peled 在 11 月 24 日的预印本中宣称：任意三维凸体可被 <strong>8 个</strong>更小的同位相似副本覆盖——正好达到 Hadwiger 1957 年猜想的紧上界（正方体恰好需 8 个、每角一个）。这个猜想困扰数学界 <strong>69 年</strong>：3D 已知最好上界 1988 年为 34、2023 年 Prymak 降到 14，仍与 8 差 6 个。核心思路来自"边界照明"方法，由基于 Gemini 4 Carbon、人工干预极少的智能体 harness 找到；另一套智能体把想法在证明助手 Lean 4 中形式化，验证跨 34 个文件、<strong>13725 行</strong>代码、零未证明缺口。"AI 找到想法 + Lean 机械验证"是可信科研的模板；但论文尚未同行评审、4 维及以上仍未解决，别读成"猜想已全面解决"。',
    chips: [['悬案年数','69 年'],['上界跃迁','14→8'],['形式化代码','13725 行'],['未证明缺口','0']]
  },
  {
    n: 7,
    title: '字节发布音频创作模型 Seed Audio 1.5：首次引入视频参考可按画面动作/场景/节奏自动配对白音效配乐，单次生成从约 2 分钟提升至最长 6 分钟，支持时间戳控制与按人声/音乐/音效独立分轨，30 语种视频翻配保留原音色，已接入即梦、剪映',
    tag: '🎬 AI 音频 / 创作工具 / P1',
    desc: '11 月 30 日，字节跳动发布 <strong>Seed Audio 1.5</strong>，面向影视、广告、有声书等专业场景。最大增量是首次引入视频参考：模型解析画面人物形象、动作、场景与节奏，据此生成高度匹配的对白、音效与配乐——同样是"推门进屋"，动作急促就配短促关门声与紧凑底噪，动作舒缓则生成轻柔门轴声与绵长混响。长音频方面单次生成从约 2 分钟提升至最长 <strong>6 分钟</strong>、最多 6 个声音参考、音色保持稳定；支持时间戳精细控制语音/音乐/音效/环境声。后期可按人声/音乐/音效<strong>独立分轨</strong>、再按角色细分，直接接入专业混音流程局部微调、无需重跑全流程。支持 <strong>30 语种</strong>视频翻配、保留音色情绪呼吸笑声，官方称纯人声分轨可用率超 96%。已接入即梦、剪映等，API 本周上火山方舟。',
    chips: [['生成时长','6 分钟'],['翻配语种','30 种'],['人声可用率','96%+'],['接入平台','即梦/剪映']]
  },
  {
    n: 8,
    title: '阿里千问发布 Qwen-Audio-3.1-Live 全双工实时语音模型：双流交错架构支持边听边说、随时插话改需求，前后台 Harness 让同一会话最多 4 路任务并行；十项双工子测试综合 83.65、插话响应率 94.5%、话轮接管率 99.16%，已上线千问平台并开放 API',
    tag: '🎙️ 国产模型 / 语音交互 / P1',
    desc: '11 月 30 日，阿里千问发布 <strong>Qwen-Audio-3.1-Live</strong>，一款面向实时通话与任务协作的全双工实时语音模型，主打"边听、边说、边办事"。与"一问一答"轮次模式不同，它采用双流交错架构：一路持续接收音频、一路同步生成回应，两条流沿同一时间线推进——用户随时插话、补充条件或改主意，它先停下来听、再从停下的地方接着讲。关键在前后台分工：<strong>Harness</strong> 把实时对话放前台、复杂推理与工具调用交后台，同一会话最多 <strong>4 路任务</strong>并行、进度实时回灌。官方十项双工子测试综合 <strong>83.65</strong>：插话响应率 94.5%、话轮接管率 99.16%、附和时继续原话 96.94%、工具调用 F1 92.1。已上线千问 AI 平台并开放 API（Preview），提供 Responses / Client 两种接入模式，面向客服、车载、同传、数字人等场景。',
    chips: [['双工综合','83.65'],['插话响应','94.5%'],['并行任务','4 路'],['工具 F1','92.1']]
  }
];

function cardHTML(c) {
  const chips = c.chips.map(x => `<div class="data-chip"><div class="data-label">${x[0]}</div><div class="data-value">${x[1]}</div></div>`).join('\n');
  return `
    <div class="card" id="item-${c.n}">
      <div class="card-chrome">
        <span class="card-num">${c.n}</span>
        <span class="card-title">${c.title}</span>
        <span class="card-tag">${c.tag}</span>
      </div>
      <div class="card-desc">
        ${c.desc}
      </div>
      <div class="data-strip">
${chips}
      </div>
    </div>
`;
}

const body = `

<body>

<div class="progress-bar"><div class="progress-bar-fill" id="progressFill"></div></div>

<nav class="sidebar" id="sidebar">
  <div class="sidebar-header">
    <div class="sidebar-brand">AI Daily Report</div>
    <h1>AIGC <em>日报</em></h1>
    <div class="sidebar-meta">2026.12.01 &middot; 星期二 &middot; 第 115 期 &middot; 8 条速报</div>
  </div>

  <div class="nav-section">
    <div class="nav-section-title">Overview</div>
    <a href="#top" class="nav-link active"><span class="nav-num">&middot;</span>今日速览</a>
  </div>

  <div class="nav-section">
    <div class="nav-section-title">Brake · Rebuild · Interface</div>
    <a href="#s1" class="nav-link"><span class="nav-num">&sect;1</span>🛑 刹车 · 重建 · 抢入口</a>
    <a href="#item-1" class="nav-link nav-sub"><span class="nav-num">1.</span>Anthropic 同日踩刹车</a>
    <a href="#item-2" class="nav-link nav-sub"><span class="nav-num">2.</span>Cursor 更名 Grok Build</a>
    <a href="#item-3" class="nav-link nav-sub"><span class="nav-num">3.</span>AWS Quick 办公三件套</a>
  </div>

  <div class="nav-section">
    <div class="nav-section-title">Model · Compute · Math</div>
    <a href="#s2" class="nav-link"><span class="nav-num">&sect;2</span>🧠 模型 · 算力 · 数学</a>
    <a href="#item-4" class="nav-link nav-sub"><span class="nav-num">1.</span>阶跃 Step 5 上线</a>
    <a href="#item-5" class="nav-link nav-sub"><span class="nav-num">2.</span>英伟达以色列工厂</a>
    <a href="#item-6" class="nav-link nav-sub"><span class="nav-num">3.</span>Gemini 破几何悬案</a>
  </div>

  <div class="nav-section">
    <div class="nav-section-title">Audio · Voice</div>
    <a href="#s3" class="nav-link"><span class="nav-num">&sect;3</span>🎧 音频 · 语音</a>
    <a href="#item-7" class="nav-link nav-sub"><span class="nav-num">1.</span>Seed Audio 1.5</a>
    <a href="#item-8" class="nav-link nav-sub"><span class="nav-num">2.</span>Qwen-Audio-Live</a>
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
    <div class="header-kicker">AI Daily Report &middot; 2026.12.01 &middot; Tue &middot; Issue 115</div>
    <h1>AIGC <em>日报</em></h1>
    <p class="lead">今天的 8 条，主线是<strong>AI 一边给自己踩刹车，一边把工具和入口往前推</strong> —— <strong>刹车线</strong>，Anthropic 把下一代预训练推迟六周、抛出五项立法原则并官宣格密码成果，OpenAI 同日发文呼应给超级智能设上限；<strong>工具线</strong>，Cursor 更名 Grok Build 从零重写提速 3–10 倍、AWS 让员工和智能体在同一份文档共编；<strong>模型算力线</strong>，阶跃 Step 5 涨 11 分还降本近四成、英伟达以色列部署 20 万块 GPU、Gemini 4 攻下 69 年几何悬案。会造工具的手，第一次开始商量该不该踩刹车</p>
    <div class="header-meta">
      <span class="meta-tag">🛑 刹车 · 重建 · 抢入口</span>
      <span class="meta-tag">&middot;</span>
      <span class="meta-tag">🧠 模型 · 算力 · 数学</span>
      <span class="meta-tag">&middot;</span>
      <span class="meta-tag">🎧 音频 · 语音</span>
      <span class="meta-tag">&middot;</span>
      <span class="meta-tag">2026.12.01 &middot; 第 115 期</span>
    </div>
  </div>

  <div class="section" id="s1">
    <div class="section-chrome">
      <span class="section-kicker">i. Brake · Rebuild · Interface</span>
      <span class="section-count">3 items</span>
    </div>
    <div class="section-title">🛑 刹车 · 重建 · 抢入口 · 同一批人既踩油门又踩刹车</div>
    <div class="section-sub">Anthropic 主动延期六周、Cursor 重写改名、AWS 让智能体钻进办公文档 —— 加速的手和踩刹车的手，是同一批</div>
${cards.slice(0,3).map(cardHTML).join('\n')}
  </div>

  <div class="section" id="s2">
    <div class="section-chrome">
      <span class="section-kicker">ii. Model · Compute · Math</span>
      <span class="section-count">3 items</span>
    </div>
    <div class="section-title">🧠 模型 · 算力 · 数学 · 更聪明、更便宜、更接近真相</div>
    <div class="section-sub">Step 5 涨 11 分还降本、英伟达 20 万块 GPU 进以色列、Gemini 把 69 年悬案从 14 压到 8</div>
${cards.slice(3,6).map(cardHTML).join('\n')}
  </div>

  <div class="section" id="s3">
    <div class="section-chrome">
      <span class="section-kicker">iii. Audio · Voice</span>
      <span class="section-count">2 items</span>
    </div>
    <div class="section-title">🎧 音频 · 语音 · 从"看片配声"到"边聊边办事"</div>
    <div class="section-sub">Seed Audio 1.5 看视频配全套声、Qwen-Audio-Live 全双工边听边说 ——"画面/口述→可交付音画稿"的链路正被打通</div>
${cards.slice(6,8).map(cardHTML).join('\n')}
  </div>


  <div class="edit-note">
    <p>编辑点评</p>
    <p>今天这 8 条，最值得咂摸的是<strong>「会造工具的手，第一次开始认真讨论该不该踩刹车」</strong>。</p>
    <p><strong>① 刹车 · 重建 · 抢入口（#1–#3）</strong>。Anthropic 一边官宣 Claude 摸到后量子格密码的更快算法、一边把下一代预训练推迟六周、给递归自我改进上 14 天等待期（#1）；几小时后 OpenAI 用另一套"动态上限"呼应——两家最会往前冲的公司，第一次把"限速"写进日程表和组织架构。同时 Cursor 用 AI 把 AI 编程工具从零重写了一遍（#2）、AWS 让智能体钻进办公文档与人共编（#3）——<strong>加速的手和踩刹车的手，竟然是同一批</strong>。</p>
    <p><strong>② 模型 · 算力 · 数学（#4–#6）</strong>。阶跃 Step 5 分数涨、token 降，把"更聪明"和"更省"同时做到（#4）；英伟达把 20 万块 GPU 搬进以色列、同日给自己上"合规锁"（#5）；Gemini 4 攻下 69 年几何悬案、还用 Lean 4 全程机器验证（#6）——AI 在算力、工程与科研三条线上同时往前顶。</p>
    <p><strong>③ 音频 · 语音（#7–#8）</strong>。Seed Audio 1.5 看一眼视频配全套声、Qwen-Audio-Live 边聊边把事办了（#7–#8）——配合昨天 Chatterfly 的"动口不动手"，创作工具链又往前挪了一格。</p>
    <p>说到底：会造工具的手，第一次开始商量该不该踩刹车。别急着追每个新模型，把可复测的流程搭起来 —— 热闹归热闹，能落地的才是生产力。</p>
    <p>一句话：<strong>会造工具的手，第一次开始商量该不该踩刹车——而踩刹车的和踩油门的，是同一批人</strong></p>
    <p>今天最高分给到 <strong>#1 Anthropic 同日踩刹车（9.5 / P0）</strong>：延期六周、百人转岗、14 天等待期都是人力与算力的真实重新分配，比安全承诺更可核查——这是"AI 安全"议题今天最值得引用的硬证据。</p>
    <p>五条可执行线索：<strong>① 安全议题有硬料</strong>——延期/转岗/等待期比空泛表态值钱，做科技向内容可直接引用；<strong>② 凭据留后量子预案</strong>——账号/支付/签名别押单一算法，关注 CIRG 声明节奏，别制造"密码已破"恐慌；<strong>③ 编程工具实测</strong>——Grok Build 并行智能体与跨会话记忆值得试，但品牌整合期工作流有变动、留好迁移预案；<strong>④ 看片配声跑原型</strong>——PV/角色短片配音配乐先用 Seed Audio 出初稿、再分轨精修，口型与授权人工复核；<strong>⑤ 语音互动选型</strong>——全双工 Qwen-Audio-Live 适合做实时互动玩法/AI 客服，API 仍 Preview、先小场景验稳定性。</p>
  </div>
</div>
</div>
</div>
</div>

`;

const html = head + body + tail;
fs.writeFileSync(out, html, 'utf8');

// verify
const check = fs.readFileSync(out, 'utf8');
const countHeadEnd = (check.match(/<\/head>/g) || []).length;
const countCards = (check.match(/class="card" id="item-/g) || []).length;
const hasLead = check.includes('<p class="lead">');
const hasNewDate = check.includes('2026.12.01');
const hasOldDate = check.includes('2026.11.30');
console.log(JSON.stringify({
  out,
  bytes: Buffer.byteLength(check),
  lines: check.split('\n').length,
  headEndCount: countHeadEnd,
  cardCount: countCards,
  hasLead, hasNewDate, hasOldDate
}, null, 2));
