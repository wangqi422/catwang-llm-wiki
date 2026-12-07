# AI 干货周报 · 2026.11.30 - 2026.12.06

> 自动扫描 65 个顶级 AI Builder / 官方账号的近 7 天公开信号，
> 只筛选立刻能用的工具、工作流与方法论。

## 作者
小柒AI速递

## 本期先说结论
这周是名副其实的「**Agent 记忆与约束工程周**」：模型侧继续狂卷（Qwen4 开源小钢炮、FLUX 3.1 三秒出图、Gemini 4 Live 语音延迟砍到 0.39 秒），但真正值钱的进步在"怎么用"——OpenRouter 用实测证明：**给 Agent 一份 250 词的摘要笔记，只用 1% 的 token 就能追平全量历史**；Anthropic 把 CLAUDE.md 里的软规矩变成 Stop hook 硬检查，让"我说干完了"必须先过测试；连"理解债"这种新概念都开始流行——你以为 Agent 懂了，其实它只是跑得快。一句话：**少给上下文、多给约束、常回填记忆**。本期精选 10 条，每一条都今天能试。

## 🔗 本周自我连接（来自 vault 连接发现）
本周 vault 无新增知识笔记，但 Phase 0.1 审计新激活的 11 篇 stub 里，浮出一条与本主题高度呼应的规律：**卡尼曼（给直觉加约束）和塔勒布（给风险加约束）两本完全不同的书，ingest 时都被同一把 lens 读取——「用结构化约束驯化会漂的系统」，正是 [[constraints-as-leverage]] 的核心命题**（⭐⭐⭐）。本周主推的 Claude Code Stop hook（把"干完了"变成必须先过测试）就是这条范式的最新工程化样本：**Prompt 是软约束，hook 是硬约束**。另发现"入向链度量知名度、出向链才看价值直觉""待归档 stub 可能是活知识的唯一溯源入口"等 4 条非显式连接，详见 `wiki/insights/weekly-connections-2026-W50.md`。

## 🛠️ 实用工具箱 (Tools & Apps)

### 1. FLUX 3.1 Image — 3 秒出 100 万像素，还能锁版式框精准改图
**是什么**：Black Forest Labs 最新图像生成 / 编辑模型，1MP 生成仅 **3 秒**、16MP 不到 15 秒；第三方 Elo 排名较 FLUX 3 Image **上升 14 位**、超过 Nano Banana 2.1，主打**多参考图一致性编辑 + 像素级精确编辑**，并开放权重授权供按自有 IP / 视觉风格微调。
**获取方式**：fal.ai、Recraft Studio、OpenRouter 均已上线（fal 提供 Quality / Fast 两档、1K/2K/4K、最多 **10 张参考图 + 32 个版式框**控制物体摆放）；OpenRouter 定价 1K fast 每张 $0.0075、quality $0.015，12/17–12/31 全档 75 折。
**上手建议**：适合电商主图批量改款、海报多版本一致性出图、宣发 KV 局部精修。最快路径：Step 1 上传参考图锁定视觉风格 → Step 2 用版式框圈定要改的物体位置 → Step 3 Fast 档批量打样、Quality 档出终稿。
*Source: @blackforestlabs / @fal / Recraft*

### 2. Comfy Agent 登陆 ComfyUI 本地端 — 边聊边搭工作流，还能自装节点
**是什么**：Comfy Cloud 的同款智能体现在跑在 **ComfyUI Desktop 本地端**，可同时处理最多 5 个工作流、边聊边编辑；新增**现场编写并安装自定义节点**、读取本机 GPU 与已装模型自动匹配硬件、运行前显示 credit 估算、跨 6 个垂直领域超 100 项能力 + 1000 个专业术语的模型推荐，以及**可保存的 Skills**。
**获取方式**：ComfyUI Desktop 本地应用，更新到最新版即可用 Comfy Agent。
**上手建议**：适合受够了手搭节点的 ComfyUI 用户、需要私有化跑图的团队。最快路径：Step 1 用自然语言描述想要的出图流程 → Step 2 让 Agent 读取本机模型自动配节点 → Step 3 把调好的流程存成 Skill 复用。
*Source: Comfy Blog*

### 3. Qwen4-35B-A3B — 18GB 内存本地跑的开源小钢炮，1M 上下文
**是什么**：阿里千问 Qwen4 系列首个开源权重模型（Apache-2.0），MoE 架构总参 **35B / 每步仅激活 3B**，原生多模态（图/视频输入）+ **100 万 token 上下文**。Artificial Analysis 称其为"150B 参数以下最智能模型"；每任务成本约 $0.55，约为上代 Qwen3.8-27B 的 1/6。
**获取方式**：Hugging Face / ModelScope 下官方权重；`ollama run qwen4` 一行启动，或 Unsloth 动态 GGUF（3-bit 量化 **18GB 内存**即可跑）、vLLM/SGLang Day-0 支持，SGLang 在 RTX 5090 上解码达 512 tok/s。
**上手建议**：适合想本地私有化跑 Agent / 编码的团队。最快路径：Step 1 Ollama 一行拉取 → Step 2 `ollama launch claude --model qwen4` 接入 Claude Code → Step 3 批处理/抽取用 off 或 low 推理档省钱，多步 Agent 任务才开 high。**坑位**：极低比特量化（IQ1/IQ2）可能死循环，把 min_p 设 0.01、presence_penalty 设 1.5；消费级设备单次会话控制在 100K 上下文内。
*Source: @Alibaba_Qwen / @UnslothAI / Hugging Face*

### 4. Gemini 4 Live Translate — 70+ 语言实时翻译，启动延迟近乎减半
**是什么**：Google 发布的两款原生音频模型之一（另一款 Gemini 4 Live 首音频延迟降到 **0.39 秒**、比上代快 3 倍+）。Live Translate 在 70 多种语言上把初始翻译等待时间**近乎减半**，新增自动回声消除，2K+ 声音与地区口音，还能看环境做主动视频（proactive video）。
**获取方式**：Google AI Studio 与 Gemini API 中直接试用。
**上手建议**：适合跨语种内容本地化、出海宣发的多语物料口播校对、线下活动同传。最快路径：Step 1 AI Studio 选 Live Translate → Step 2 选目标语言与声音 → Step 3 用回声消除版在耳机 / 可穿戴设备上实测面对面翻译。
*Source: @GoogleAI / Google AI Studio*

## ⚡ 高效工作流 (Workflows & Hacks)

### 5. OpenRouter 摘要笔记记忆法 — 1% 的 token 追平全量历史
**痛点场景**：给 Agent 跨会话记东西，塞全量历史贵 150 倍还越滚越大；换成结构化 JSON 事件日志反而更差（计数题 6 次只对 2 次）。
**AI 解决路径**：OpenRouter 用 12 个合成会话 × 3 款模型实测四种记忆方案。Step 1 **从摘要笔记起步**：每轮会话结束让模型把持久的事实/偏好/规则/配置重写成一份 **250 词以内**的 memory 文件，下轮直接放进 system prompt（分数 47/48，追平全量历史 46/48，token 却不到 1%，每次请求成本 $0.00011–0.00037 vs 全量 $0.012–0.066）→ Step 2 需要主机名/ID/日期这类精确细节时**再叠加检索**，取原文不取摘要 → Step 3 **计数类需求交给代码**：把失败次数等记进数据库、给 Agent 一个查询工具，别指望模型记忆 → Step 4 写笔记用便宜模型（成本占比不到精度损失）。
**预期效果**：准确率不变、成本降两个数量级；写笔记的开销 12 次会话加起来只相当于一次全量历史请求。
*Source: OpenRouter Blog*

### 6. Claude Code /goal + Stop hook — 把"我干完了"变成必须先过测试
**痛点场景**：让 Agent 跑长任务，它说"完成了"其实没达标，你得反复敲 keep going 盯着。
**AI 解决路径**：Anthropic 开发者 Ado Kukic 本周演示 `/goal`：设定条件后 Claude Code **持续工作直到条件满足**，每轮结束由一个更小的第二模型检查进度，返回 not yet / met / impossible，每次拒绝续跑都附"引导下一轮的理由"。底层就是会话级 **Stop prompt hook**。照搬最小可用版（把测试放到 Stop hook，让"干完"先过测试）：
```
# Stop hook：模型要收尾时，先跑一次测试，没过就把失败摘要打回循环
input=$(cat)
[ "$(jq -r '.stop_hook_active' <<<"$input")" = "true" ] && exit 0  # 防死循环
if ! out=$(npm test 2>&1); then
  jq -n --arg r "$(tail -20 <<<"$out")" '{decision:"block", reason:$r}'
fi
```
**预期效果**："完成"从一句声明变成可验证的门槛；两道内置刹车（stop_hook_active 检查 + 连续续跑 8 次强制结束）防止死循环。新功能还能对运行中的 subagent 发消息中途引导。
*Source: @AdoKukic / @ClaudeDevs*

### 7. tool_search + defer_loading — 两行改动砍掉多 MCP 85% 上下文开销
**痛点场景**：接了十几个 MCP server，光工具定义就吃掉一大半上下文，还没开始干活 token 先烧光。
**AI 解决路径**：Ado Kukic 给出的两行改动：Step 1 在工具里加 `tool_search_tool_bm25_20251119`（自然语言查询工具）或它的 regex 变体，让模型按需检索工具而不是全量塞入 → Step 2 对很少用的工具设 `defer_loading: true` 延迟加载。
**预期效果**：官方口径**多 server MCP 的定义开销削减 85% 以上**。这就是"少给上下文"的极致版本——工具不消失，只是从"常驻内存"改成"按需加载"。
*Source: @AdoKukic*

## 🧠 方法论与 Prompt (Methods & Prompts)

### 8. 「理解债」管理 — 别让项目的真实理解落后于 Agent 的执行
**核心理念**：Google AI 本周专栏提出 **comprehension debt（理解债）**：你对项目的理解，正在远远落后于 Agent 的实际执行——问题不限于写代码，策略文档、研究、写作都一样。欠债的代价是：Agent 跑得越快，你越不敢改、越不敢接手。
**Prompt 模板（每次让 Agent 干活后补一次"理解回填"）**：
```
[任务结束后] 用 5 行向我复述：
1. 这次你改了/决定了什么（不是怎么改）
2. 关键假设是什么，哪一步是猜的
3. 哪些地方如果出错最难被发现
4. 下次同样任务，你会复用还是重做，为什么
5. 我现在需要知道的 1 个关键点是什么
```
**实战案例**：把"派完活就不管"换成"派完活强制 5 行回填"，等于给理解债做定期还款；与本周的摘要笔记记忆法同源——**让 Agent 把隐性执行转成显性、可复用的记忆**，人跟项目才不会脱节。
*Source: Google AI（DEV 专栏）*

### 9. Gemini 4 Neon 优化循环提示词 — 只保留可测量改善的改动
**核心理念**：Philipp Schmid 给出的优化循环模板，把"帮我优化一下"变成一个有基线、有回归门槛、可验证的工程闭环——和上周的"实证"作弊码一脉相承，但更可执行。
**Prompt 模板**：
```
为 [仓库或系统] 优化 [目标：延迟 / 吞吐量 / 构建时间 / 打包体积 / 成本]。
在做任何更改之前运行 [确切的基准测试命令] 并记录基线。
每次更改后再次运行。只保留能可测量地改善该指标、
且通过 [测试命令] 且零视觉或功能回归的更改。
```
**实战案例**：优化官网加载速度时，先记 Lighthouse 基线分数，每改一版重测，只留分数确实上涨且视觉无回归的改动——避免"优化了个寂寞"和偷偷引入视觉 bug。可在 Antigravity 里配合 `/goal` 或 `/swarm` 自动跑到收敛。
*Source: @_philschmid*

### 10. Grok Bot + XHunt MCP — 定向抓 AI 一手热点，不靠全平台全量监控
**核心理念**：卡尔的 AI 沃茨公开自己的热点监控工作流核心——**放弃 12 个平台的全量监控，聚焦一个 46 人的 X List**，用一手溯源 + 事件级去重代替广撒网。
**工作流模板（可复用到竞品/行业监控）**：
```
1. 圈定信源：1 个高质量 X List（46 人）替代 12 平台全量
2. 双路检索：24h 主路 + 6h 补路，防止漏掉慢热话题
3. 重写规则：用 deepen-task 思路写提示词，强制一手溯源
4. 输出约束：事件级去重 + 覆盖披露（说明哪些源没扫到）
```
**实战案例**：作者用 Gemini 4 Neon 按上述思路重写提示词后，热点抓取从"淹没在二手转载"变成"每条都能追到原始推文"——与本周 OpenRouter"一手溯源"的结论互相印证：信息过载时代，**质量来自信源约束，不是数量**。
*Source: 卡尔的AI沃茨 @aiwarts*

---

> 📮 本期 10 条已全部按「能不能今天就试」筛过。工具优先免费/开源，工作流给足步骤，方法论附可复制 Prompt。
> —— 小柒AI速递 · 每周一上午推送
