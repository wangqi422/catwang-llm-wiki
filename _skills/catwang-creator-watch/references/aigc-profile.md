# 常规八条 AIGC 日报（与 Creator Watch 四板块分开）
真实旧源： https://github.com/wangqi422/catwang-llm-wiki/blob/main/_skills/xiaoqi-ai-daily/SKILL.md ，以及 _skills/daily-card.md 的 §2.10 和 _skills/aihot.md。已有仓库产线，不重造或自动执行联网发布脚本。
原八轮是 AI HOT 全量24h→ 实战派/机构 → 中国AI生态 → 创作工具 → 中文媒体 → AI Agent/编程/视频垂直 → GitHub/HN → arXiv/Reddit。目标25候选精选8；不足如实降级，专题另标而不假装实时新闻。账号清单见 sources.json。官方博客/公告/发布记录优先，其次有实质证据的原报道；不收48h陈旧重复、广告、纯观点、无落地跑分。 
输出传统路径 raw/daily-reports/AIGC_Daily_Report_YYYYMMDD.md（概览表8行，新闻标题≤90字，来源、标签、重要性评分；#1–#8详情：核心事件、技术/影响、三句总结第3句关联CODM宣发）、docs/ai-daily/ai-daily-card-YYYYMMDD-toc.html（Soft Editorial、lead副题、三组3/3/2、连续8卡）、docs/ai-daily/ai-daily-poster-YYYYMMDD.png（3:4）与 docs/ai-daily/index.html/实际归档数据源。校验评分计算及保留位、日期、标题、归档URL、Pages与海报视觉。
在真实仓库副本先核现有脚本，再按其参数生成海报：node _deploy/daily-card/generate-poster.js --date YYYYMMDD --ratio 3:4 与 node _deploy/daily-card/screenshot-poster.js --html docs/ai-daily/ai-daily-poster-YYYYMMDD.html。不要用旧 run.js（历史误删H5）；不直接运行 publish-ai-daily-poster.js 正式模式（包含 git push 与群推）。确认其 dry-run 实际无外发后才使用。此包的 Python 渲染器只生成默认四板块，不声称已替代八卡产线。
Pages 真实路径含 /docs/：https://wangqi422.github.io/catwang-llm-wiki/docs/ai-daily/ai-daily-card-YYYYMMDD-toc.html 。企微群由用户确认，实际群数随配置，不写死2或3。 
