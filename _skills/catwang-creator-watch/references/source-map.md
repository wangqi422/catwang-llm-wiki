# 真实来源清单和板块映射（核对日期：2027-01-02）
本清单来自 2026-12-28 至 2027-01-02 六期公开归档、仓库原有日报 Skill 和近一期实际源码。不是推断已经每天访问所有账号；用 sources.json 作为可直接执行配置。归档：https://wangqi422.github.io/catwang-llm-wiki/docs/creator-watch/
 
| 板块 | 首选渠道 | 实际历史例子 |
|---|---|---|
| 竞品速递 | 国服官方B站、国际服官方YouTube、官方X具体帖；微博官网仅补充；官方RSS、授权API和直接页 | 暗区国服 https://www.bilibili.com/video/BV1k6Suz6ETC/ ；CODM国际服 https://www.youtube.com/watch?v=Ifc0Erl0Bvs ；三角洲 https://www.youtube.com/watch?v=LhZasH1H8kQ |
| 导演拆解 | 图鉴20人轮换深读+新增观察池；X原帖/原文、B站/YouTube/XHS，必要时明确转载身份 | TanLuAI https://x.com/TanLuAI/status/2138271328964939991 ；Orkas https://orkas.ai/blog/gpt-63-astra-video-tutorial/?lang=zh ；aiwarts https://x.com/aiwarts/status/2138968500303499300 |
| 其他博主AI方法 | 作者技术博客、X长文、作者 GitHub、公开教程 | TechHalla https://x.com/techhalla/status/2138259104120651796 ；Densitylucky https://github.com/EVEDensity/Density-List/blob/97e4a5b5bc30ef15977d347f3131f5368db05b08/reels/22/prompt.txt ；林月半子 https://www.woshipm.com/ai/6520843.html |
| AI快讯 | 同日常规AIGC摘要（存在则核日期和独立增量），AI HOT 聚合+官方公告/模型卡/GitHub releases/原报道 | Anthropic 官方 support.claude.com；Qwen Code https://github.com/QwenLM/qwen-code/releases/tag/v0.36.0 ；Hugging Face、arXiv、OpenAI/Google/字节 Seed 官方博客；中文机构媒体只作补充 |
| 沉淀文件 | 本期实际证据与原创方法总结 | Markdown＋可复用步骤、检查标准、H5、微信简介排版；不以平台AI摘要冒充作者原话 |

## 固定渠道（仓库旧规范）
来源： https://github.com/wangqi422/catwang-llm-wiki/blob/main/_skills/daily-card.md 。B站三角洲 3494376565115651、暗区手游 1915056903、暗区端游 3546578394548722；YouTube @DeltaForceGame、@CallofDuty、@callofdutymobile。国际暗区手游和端游通过官方名称查找并核账号归属，不用搬运；CODM国服具体官方动态补查，不能因只扫国际服就说国服空期。截图、视频时码只有实际看过才作视觉描述。固定3款不被 Battlefield 等大盘参考替换。
 
## 20 人图鉴与常规 AI 信源的区别
公开试跑明确固定图鉴20人，TanLuAI 及 Leaf Yeah! @leaf_sanren 已明确属名单内；图图 Elle、MAX、aiwarts 明确为新增观察而非转正。其余历史出现者列 sources.json 的 observed，不宣称原完整固定名单；请从现有 WorkBuddy/Codex 图鉴补余18人和已排除名单。不要做成20个虚构账号。
普通 AIGC 的原 Skill 宣称65个 X 账号，经逐名核对实际18机构＋45个人，共63个唯一 handle；完整逐名列表在 sources.json。机构、实战派、中文生态及工具、中文媒体、GitHub/HN、arXiv/Reddit 全部作为候选发现层。AI HOT 新端点 https://aihot.news/api/v1/items?mode=all&window=24h&limit=100 ，旧域名接口不用。2027-01-02 云端试请求返回406，不承诺本机可用；如不通记录 blocked、用授权来源补查。 

## V1.1 本机补充
CODM 国服官方 B站 https://space.bilibili.com/417296980/ 已从原 WorkBuddy 任务恢复；英文 RSS https://news.smol.ai/rss.xml 、官方 https://openai.com/news/rss.xml 、https://huggingface.co/blog/feed.xml 、https://github.com/QwenLM/qwen-code/releases.atom 已实测可读取。smol 仍属发现层，需返回原来源。可按需使用 WorkBuddy 已安装 ai-daily-pro、follow-builders、daily-news-digest、agent-reach，但只读采集并核实其现有参数，禁止用旧 AI HOT /api/public 路径或附带 deliver/push 的一条龙命令。原私有图鉴另在本机 local-authority.md，勿打包上传。
