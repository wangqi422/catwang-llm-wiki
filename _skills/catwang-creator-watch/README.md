# 小柒AI日报 · WorkBuddy 使用说明

这不是复制旧日报的聊天提示词，而是按真实仓库六期 Creator Watch 结构整理的可迁移技能。默认生成四板块；另有既有八条 AIGC Daily 的兼容路线。保留现有暖纸底、柠檬黄、粉、桃、绿 Soft Editorial 视觉。未改现有日报、历史文件、群配置或定时任务。

## 1. 导入 WorkBuddy
打开腾讯 WorkBuddy：左侧「专家·技能·连接器」→「技能」→「添加技能」→「上传技能」，选择此文件夹或 ZIP（内含 SKILL.md）。也可把本仓库路径发给 WorkBuddy，要求仅下载该子目录、检查文件再导入，不运行整个仓库的旧发布脚本。
官方说明：https://wb.tencentbuddy.com/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market

## 2. 首次试跑
给 WorkBuddy 发送：
> 使用 catwang-creator-watch。先读 SKILL.md 和 references/source-map.md，以北京时间为准，执行四板块日报，输出到独立本地工作区而非覆盖生产目录。真实验证一手来源、跨期去重、生成并打开 H5、检查手机版。只给我预览，暂不上传 GitHub 或发群；列出未核实来源。使用 WorkBuddy 自己的模型，不调用 OpenAI API。不要下载或公开托管未获授权的第三方原片。

如脚本环境拥有 Python 3.9+，可先用 demo.json 自检（仅模拟非新闻）：
```
python scripts/daily.py validate --input examples/demo.json --out preview
python scripts/daily.py render --input examples/demo.json --out preview
```
Windows 命令可用 py -3。打开 preview/index.html 或新期 HTML。工作区需有写权限。实际日报使用真实报告 JSON，不用 demo。
 
## 3. 每日固定任务
若已有定时任务，只在原项目更新相应任务，不另建重复计划。新用户按实际发布安排选择北京时间，任务 prompt 见 WORKBUDDY-DAILY-PROMPT.md。已有常规 AIGC 与 Creator Watch 时区分两个任务，缺当日稿则独立补扫。配置以用户实际需求为准；无需另开 ChatGPT 自动化。
官方项目定时任务说明：https://wb.tencentbuddy.com/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Project

试跑通过后，由用户批准目标群、仓库发布范围和每日发送计划，再启用相应安全连接器。群名指定，避免原 Codex 和 WorkBuddy 同时发送。普通八卡 AIGC 与四板块 Creator Watch 是两条产品，不默认同时发送。不要将 webhook URL/key 放 GitHub。

## 4. 来源、文件、验证
- references/source-map.md：各板块实际渠道和历史样本。
- references/sources.json：可修改的来源配置；旧常规日报文档宣称65个 X 信源，实际清单18+45=63，未擅补二人。Creator Watch 固定20人全表未在公开归档找到；两名已明确、其余按原维护名单导入，不把候选自动转正。
- references/history-links.json 与 archive-seed.json：2026-12-28 至2027-01-02 六期索引，后续用工作区 report.json 继续去重。
- references/aigc-profile.md：不同的八条 AIGC 常规日报及原仓库接口。
- scripts/daily.py：无需额外 Python 依赖，AI HOT 候选采集、结构校验、H5/MD/归档。X、B站、YouTube等其他来源由 WorkBuddy 的授权搜索/阅读能力提供，非全自动跨平台爬虫。采集受限时显式报告。
- 兼容性边界：本包不含真实 webhook、账号 cookie 或 API Key；WorkBuddy 实机导入、定时执行、目标群授权和实际推送要在你的客户端验证。

## V1.1 更新
保留原四项导航，新增可独立关闭的归档浮层、真实返回首页与 ScrollSpy；微信简介继承原已确认三重点版式，生成英文/中文 HTML 别名。额外采集四路 RSS/Atom 元数据，缺源时独立核实。公开包不含私有图鉴，已在用户 WorkBuddy 本地的独立 skill 文件中补齐，可用本机授权更新。

## V1.2 群消息标准
新版真正上线用「小柒AI日报全新升级」钩子；平日以当天可核实的反差与实际方法收益写一段引导，1图＋1段＋1链接，仅一次群发。不因空期凑数；同日已归档的首次试跑仅补查未收录内容，不重建。
