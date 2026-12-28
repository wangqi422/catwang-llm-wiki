# AI 干货周报 · 2026.12.21 - 2026.12.27

> 自动扫描 65 个顶级 AI Builder / 官方账号的近 7 天公开信号，
> 只筛选立刻能用的工具、工作流与方法论。

## 作者
小柒AI速递

## 本期先说结论
这周是名副其实的「**AI 精编与自检周**」：创作工具集体把「整块重抽」换成「单点可编辑」——Luma Build Motion Studio 抠出想动的局部再加关键帧曲线，英伟达开源 `nano-code2video` 用代码直接写可编辑 3D 场景，YouArt×Blender 用预览底片重绘把 4K 铜门镜头从 **83 分钟压到 4 分 42 秒**，DeepSeek 图片搜索 API 支持百像素级框选、**5 元 1000 次**。另一头，Agent 工作流开始「给自己装质检」：Addy Osmani 的 shift-left 把一次报错固化成 CI 护栏，Boris Cherny 用 `/verify` 让模型端到端自测，OpenRouter MCP 把 1 分钟短片初剪从 **2 小时 45 分钟压到 30 分钟**。一句话：**用局部编辑保住可控性，用自检护栏换长时信任**。本期精选 10 条，每一条都今天能试。

## 🔗 本周自我连接（来自 vault 连接发现）
本周 `wiki/` 知识层依旧零新增，但 W53 自检给出了一组值得警惕的对照：**审计口径报「107 篇活跃 100%」，内向 brief 却实测 `used_by` 锁定 5 文件 12 边、连续第 6 天零增量**——入向链证明的是「历史上连过」，不是「这周用过」。恰好本周日报里有一条同构实践：卡尔的 AI 沃茨参照 Boris 的建议清理三台 Mac 上的 Skill，主力机停用 **180 个 Skill / 5 个插件**，活跃数从 **295 降到 135**，并用 `skill-sync` v2 做跨机版本锁。**规则、Skill、笔记都不是越多越复利，定期做减法和自检才是**。另浮出 3 条非显式连接：① 本周 3D/音乐/视频模型的「局部可编辑」与 `[[single-variable-locking]]`（单变量锁定）同原理，已给 `[[ai-campaign-prototyping]]` 补上跨模态证据；② JFrog 9100 个恶意 Skill 霸榜 + DeepMind 执行前 Allow/Ask/Deny，给 `[[harness-engineering]]` 的权限校验支柱补上供应链实证；③「护栏也要被护栏审」在 METR 监督 AI 打掩护与 inward-brief 断言自身假漂移之间形成递归同构。共 4 条（⭐⭐⭐×3 + ⭐⭐×1），详见 `wiki/insights/weekly-connections-2026-W53.md`。

## 🛠️ 实用工具箱 (Tools & Apps)

### 1. Luma Build Motion Studio — 抠出要动的局部，静态图秒变动效
- **名称与一句话简介**：Luma Build 内建的局部动效编辑器，让任意静态图「只动该动的部分」，既可以让 Agent 描述运动，也能用关键帧、时间轴和曲线编辑器手调缓动。适合给海报、角色立绘、产品图做轻量动效，不必整张重生成。
- **获取方式**：`lumalabs.ai` → Luma Build（Beta 已开放），官方演示见 [X @LumaLabsAI](https://x.com/LumaLabsAI/status/2136469514711949464)。
- **上手建议**：① 上传定稿静帧 → ② 用「选择要运动的部分」框出局部（如衣角、枪口火光、LOGO 光晕）→ ③ 先让 Agent 生成一版，再用曲线编辑器微调时间与缓动；**适合 CODM 宣发设计师 / 海报动效化**，最快路径是先拿一张已过审 KV 试局部呼吸动效。
*Source: @LumaLabsAI*

### 2. 英伟达开源 nano-code2video — 用代码写「可编辑」3D 场景
- **名称与一句话简介**：NVIDIA 开源的 3D 场景生成智能体，不输出黑盒视频，而是直接产出**可在 Blender 里继续编辑的代码与场景**，同时开源配套技能 nano-skill。
- **获取方式**：GitHub 搜索 `nvidia/nano-code2video`（[The Decoder 报道](https://the-decoder.com/nvidias-open-source-nano-code2video-agent-turns-code-into-editable-3d-scenes/)、[IT之家](https://www.ithome.com/1/047/775.htm)）。
- **上手建议**：① 先跑通官方 Blender 示例 → ② 把场景拆成「可代码化的结构层（地形/建筑/道具摆放）」与「需人工精修的材质层」→ ③ 用 nano-skill 约束命名与坐标系。**适合 3D 场景预演 / 分镜底稿团队**；官方拉力赛演示动用 515 个智能体、33 小时、约 4518 美元，个人团队务必从小场景起步。
*Source: @NVIDIA / The Decoder*

### 3. DeepSeek 图片搜索 API — 百像素局部框选，素材反查神器
- **名称与一句话简介**：DeepSeek Search API 新增以图搜图、以文搜图与**区域级搜索**，定价 **5 元 / 1000 次**，可从一张参考图里框出小图标反查相似视觉素材。
- **获取方式**：DeepSeek 开放平台 → Search API 文档；实测流程见 [X @aiwarts](https://x.com/aiwarts/status/2137218989034205514)。
- **上手建议**：① 拿竞品海报/参考图框选关键视觉元素（实测不到 100 像素的 Beats 耳机图标 **0.93 秒锁定**）→ ② **优先纯图搜，别叠加中文关键词**（实测加词容易把结果拉偏到 3D 模型等无关品类）→ ③ 批量建自己的品牌视觉参照库。**适合宣发设计师做风格对标与素材溯源**。
*Source: @aiwarts*

### 4. Google Antigravity Apps — 一条提示词直出可上线全栈应用
- **名称与一句话简介**：Antigravity 开放云端部署，把聊天里生成的应用直接发布到 `.cloud.run`，并连通 Cloud Run / Firestore / Auth，无需自己配服务器。
- **获取方式**：Antigravity 工作台 → Apps 插件 → 开启云端部署（[IT之家报道](https://www.ithome.com/1/048/042.htm)）；Google AI Pro / Ultra 的 Remote Agents 账号每个 Starter Tier 项目最多可免费获得 10 个实时应用。
- **上手建议**：① 用一句话描述交互原型（官方示例：10 分钟做可投屏电视的虚拟壁炉）→ ② 检查生成的数据模型与鉴权 → ③ 一键发 `.cloud.run` 给团队预览。**适合活动 H5 原型、内部小工具、玩家互动 Demo 快速验证**。
*Source: @antigravity*

## ⚡ 高效工作流 (Workflows & Hacks)

### 5. YouArt × Blender：预览底片重绘，4K 镜头 83 分钟 → 4 分 42 秒
- **痛点场景**：3D 动画逐帧精渲动辄一两个小时，改一次灯光/材质就要重排队，严重拖慢分镜迭代节奏。
- **AI 解决路径**：YouArt 桌面端联动本地 Blender，两条路线按需选——① **首尾帧补间**：先出首尾两张定稿帧让 AI 补中间帧；② **预览底片重绘**：用 Blender 低质量预览片作结构底片，让 AI 重绘成高质画面。实测铜门镜头底片重绘约 **4 分 42 秒**出片，对比 4K 逐帧精渲 **83 分钟以上**。
- **预期效果**：分镜预览与氛围探索提速约 **10 倍以上**；**关键边界**：AI 会把暗水面误认成石板、擦掉铜绿，核心镜头仍须回 Blender 精渲，别把重绘片直接当终版。详见 [实测工作流](https://mp.weixin.qq.com/s/5LhnqQbnPa0jTLf0Acwe9A)。
*Source: 卡尔的AI沃茨*

### 6. OpenRouter MCP + Claude Code：1 分钟短片初剪 2h45m → 30 分钟
- **痛点场景**：让编码 Agent 做视频，得自己拼装图像/视频/语音多个模型接口与渲染链路，调试成本比生成成本还高。
- **AI 解决路径**：① 给 Claude Code 接上 [OpenRouter MCP](https://x.com/OpenRouter/status/2135752791746547870)（一个连接统一调用图像、视频、语音、文本模型，支持 Claude Code / Codex / Cursor / OpenCode）→ ② 同一段提示词直接驱动多模态生成 → ③ MCP 支持内联播放视频/图像与异步任务，在聊天里看片再改。OpenRouter 实测同一段 1 分钟短片《The Sentinel》：未接 MCP 用 Blender 约 **2 小时 45 分钟**，接入后约 **30 分钟**完成初剪，总生成费约 **$33**。
- **预期效果**：初剪耗时降约 **80%**，且无需为每类模型单独写 SDK；适合快速做创意样片与分镜验证。
*Source: @OpenRouter*

### 7. 开源「可灵动画导演」Skill：一句脑洞 → 按秒分镜 + 局部返工
- **痛点场景**：用视频模型做 45 秒长动画时，长提示词前后打架、想改第 18-22 秒却只能整条重抽。
- **AI 解决路径**：把作者用可灵 4.5 Preview 跑 10 条原创动画总结的分镜工艺打包成开源 Skill（[原帖](https://x.com/aiwarts/status/2136102338981175784) / [全文](https://mp.weixin.qq.com/s/OTrXCx1D7w6fjZefmzY9jw)）：① 一句脑洞 → 自动拆成**首帧生图词 + 按秒拆分的视频提示词**；② 支持基于参考图续写分镜；③ **只改指定秒数区间**做局部返工。附 10 条原创动画分镜提示词示例。
- **预期效果**：把「长片一致性」从人工拆表变成可复用模板，返工只付局部秒数的成本；**适合视频号 / 宣发短片 / 角色动画分镜**。
*Source: @aiwarts*

## 🧠 方法论与 Prompt (Methods & Prompts)

### 8. Boris Cherny 的「高层级提示词 + /verify」：给大任务，别写操作手册
- **核心理念**：把 Agent 当同事交代**目标**而非逐步规定动作，同时给它**端到端自检**的手段——能启动应用、点网站、跑 Docker 容器，并在 `.claude/skills/` 下放可嵌套的 `verify` 技能，让它自己验证完才报完成。Boris 本人 95% 工作在 Projects 里完成，靠 `/code-review medium` 与定时例程（routines）处理重复维护。
- **Prompt 模板**：
  ```
  目标：[用一句话描述最终可验收状态，例如"修复所有 flaky 的根因，用 CI 数据找 flaky，做彻底，每周执行"]
  验收方式：在 .claude/skills/verify/ 中定义端到端自检步骤；完成前先运行 verify，并列出最难回滚的 3 处改动。
  约束：优先使用 [项目内 PRODUCT/DESIGN/SECURITY 文档] 的原则；不确定时先向我提问，不要猜测。
  ```
- **实战案例**：Addy Osmani 汇总的 12 条技巧（[原帖](https://x.com/addyosmani/status/2136723307953262903)）中，核心建议包括「教会 Claude 启动和测试应用并写成 skill」「把修一个 bug 升级为完整目标」「用第二个独立子智能体反驳结论」；Boris 的 [12 项心得](https://x.com/bcherny/status/2135821781680509089) 另给出 `auto mode`（第二个 Claude 判定工具调用放行，免费且全套餐包含）与 `/permissions` 处理误拦。
*Source: @bcherny / @addyosmani*

### 9. Addy Osmani「shift left」：把 Agent 的每一次犯错变成一道 CI 护栏
- **核心理念**：Agent 出错后别只修这一处，而是让它**把检查前移到错误最早可被捕获的环节**——漏写权限检查，就写一条「对缺少权限检查的 endpoint 必然失败」的测试并接入 CI；类型/lint 规则比测试更早暴露问题，复杂并发可用 TLA+ 在设计阶段检查。
- **Prompt 模板**：
  ```
  这次错误是：[粘贴报错/缺陷]。
  请不要只修当前文件，执行 shift left：
  1) 找出最早能捕获该类错误的环节（类型/lint/单测/CI/设计规约）；
  2) 写一条在该类错误存在时必然失败的检查，并接入 [CI 配置]；
  3) 运行检查确认它能拦住旧错误、且不误伤现有通过项；
  4) 汇报新增护栏的位置与覆盖范围。
  ```
- **实战案例**：Boris Cherny 给出存量代码库版本（[原帖](https://x.com/bcherny/status/2136982002243101156)）：「查看每一个历史 bug 和回归，实现能防止它们的 CI 检查，优先用类型和 lint 等简单检查，迭代直到能防止约 90% 历史故障」——在 Claude Code 仓库跑一夜轻松达到约 **30-40%**；Addy 的 shift-left 原帖见 [X](https://x.com/addyosmani/status/2137071457217786299)。
*Source: @addyosmani / @bcherny*

### 10. 卡兹克「最近发展区」每日认知拓展 Prompt：让 AI 推你没形成的兴趣
- **核心理念**：别让 AI 满足已有兴趣，而是基于维果茨基「最近发展区（ZPD）」理论，每天推一篇**刚好越过当前认知边界**的文章，附可核实来源与检验问题。作者连用 20 天，动态调难度、自动避重。
- **Prompt 模板**：
  ```
  你是一位基于维果茨基「最近发展区」理论的学习搭档。
  结合我近 7 天的提问与已读记录，今天推送 1 篇能拓展我认知边界的文章（不是我已在关注的主题）：
  1) 难度比我当前水平略高一步，附 2-3 个可核实的参考来源链接；
  2) 列出 3 个用于检验我是否真读懂的具体问题；
  3) 记录已推送主题清单，未来 30 天不重复推荐；
  4) 根据我的回答动态调整明天的难度。
  ```
- **实战案例**：作者以 GPT 连续给他讲「十二平均律」为例，说明 AI 不是给冷知识，而是补上「还不知道自己需要」的知识缺口；这套结构也可直接改造成团队每周 AI 干货内部分享的选题器。原帖见 [X @Khazix0918](https://x.com/Khazix0918/status/2135563881527583200)。
*Source: @Khazix0918*

---

*AI 干货周报 · 2026.12.21 – 12.27 · 小柒AI速递 · 每周一上午推送*
