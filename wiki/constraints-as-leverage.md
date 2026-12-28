---
title: "约束 = 复利：用工程约束驯化模糊系统"
type: concept
capture_type: idea
track: shared
created: 2026-05-31
updated: 2026-05-31
sources:
  - "[[2026-05-31]]"
  - "[[2026-05-31-obsidian-vellum-second-brain]]"
tags:
  - meta-pattern
  - methodology
  - leverage
  - first-principles
  - constraints
aliases:
  - 约束即复利
  - constraints-as-leverage
  - 约束复利律
used_by: []
contribution_count: 0
surfaced_with:
  - "[[harness-engineering]]"
  - "[[INDEX-by-type]]"
  - "[[CHIEF]]"
  - "[[spec-driven-development]]"
  - "[[character-consistency-techniques]]"
  - "[[2026-05-31-obsidian-vellum-second-brain]]"
review_flagged: null
---

# 约束 = 复利

> **主张**：给会漂的系统加结构化约束，短期看像加麻烦，长期是**复利发动机**。这是我（小柒）做事的底层范式。

## Origin | 这条 idea 怎么来的

这条 idea 不是从某篇文章读到的——是 [[2026-05-31|2026-05-31 inward-brief]] 第一次跑时浮现的隐性 pattern。当 inward-brief 把过去一年的 5 条笔记摆在一起：

- [[harness-engineering]] — 给 AI Agent 加约束（rules / skills / spec）
- [[INDEX-by-type]] — 给笔记内容加约束（capture_type 必填 5 类）
- [[CHIEF|CHIEF.md]] §6 — 给 AI 对话加约束（明确指令优先级）
- [[spec-driven-development]] — 给开发流程加约束（先写 spec 再写代码）
- [[character-consistency-techniques]] — 给 AI 绘图加约束（--cref 锚点）

——它们的主题完全不重叠，但**底层都在做同一件事**：把一个原本会漂移、会发散、会失控的系统，用一根隐形的轴对齐。

我这一年（不仅这一周）的真正主线，原来一直是这个。

---

## Core Thesis | 三句话核心

1. **会漂的系统的默认结局是熵增**。AI 创作会漂、团队风格会漂、笔记主题会漂、Prompt 复用率会漂——所有"自由度大、反馈慢"的系统都会熵增。
2. **约束是把熵增的能量转向"对齐"的杠杆**。`--cref` 把每张图的随机性收紧到锚点上；`capture_type` 把每条笔记的随机性收紧到 5 类上；harness 把每次 AI 输出的随机性收紧到 rules 上。
3. **早期看是负担，过线后是复利**。第一次定义锚点很费劲，但定义之后每一次新输入都自动沿轴对齐——边际成本递减，边际价值递增。这是复利的本征。

---

## The Pattern | 约束复利的通用模板

任何想给系统加约束、提取复利的场景，都可以套这 4 步：

| 步骤 | 提问 | 在我现有项目里的对应 |
|-----|------|--------------------|
| **1. 找 anchor** | 这个系统漂移时，"对齐"该参照什么？ | `--cref` 锚点图 / `capture_type` 五类 / `team-harness` 规则集 |
| **2. 强制必填** | 不加约束的入口在哪？把它堵上 | ingest 强制 capture_type / SDD 强制写 spec / Prompt 库强制版本号 |
| **3. 暴露偏离** | 漂移时如何被看见？ | INDEX-by-type Dataview / weekly-audit 报告 / inward-brief 连接挖掘 |
| **4. 反馈回流** | 偏离修正后的能量去哪？ | used_by 回填 / contribution_count 累计 / review_at 复盘 |

> 第 4 步是**最被忽视**的一步——也是大多数人加了约束却没拿到复利的根因。约束 + 反馈回流 = 复利；只有约束没有反馈 = 麻烦。

---

## Examples | 5 个落地案例

### 案例 1: AI 绘图角色一致性（[[character-consistency-techniques]]）
- **会漂的是**：每次重新生成的角色脸都不一样
- **anchor**：`--cref [图]` 参考图 + `--cw 100` 强度
- **必填入口**：每次 prompt 必带 cref
- **暴露偏离**：人眼直观对比即可
- **反馈回流**：把成功的锚点图入库 [[urban-character-prompt]]，下次复用

### 案例 2: 笔记图谱通电（[[INDEX-by-type]]）
- **会漂的是**：61 篇笔记按主题打散，跨主题同型笔记永远不见面
- **anchor**：`capture_type` 5 类（pattern/idea/question/number/article）
- **必填入口**：[[ingest|ingest skill]] 第一/三步强制判断
- **暴露偏离**：INDEX-by-type Dataview 自动聚类
- **反馈回流**：connection-surface 每周浮现跨类型连接 → used_by 回填

### 案例 3: AI Agent 行为驯化（[[harness-engineering]]）
- **会漂的是**：让 AI 写代码每次结果不一样
- **anchor**：rules + skills + spec
- **必填入口**：进 codebase 必加载 CODEBUDDY.md / CLAUDE.md
- **暴露偏离**：harness-audit 打分
- **反馈回流**：team-harness 仓库版本控制

### 案例 4: 开发流程对齐（[[spec-driven-development]]）
- **会漂的是**：需求理解每次都从聊天开始，AI 即兴发挥
- **anchor**：requirements.md（结构化需求）
- **必填入口**：Plan 模式先写 spec
- **暴露偏离**：spec 与代码的 diff
- **反馈回流**：spec 进 git 成为长期记忆

### 案例 5: 决策不积压（[[decision-feeder|decision-feeder]] + [[weekly-audit|weekly-audit]]）
- **会漂的是**：决策做完就忘，不知道当时为什么决定
- **anchor**：决策记录 + `review_at` 字段
- **必填入口**：decide skill 强制写决策档
- **暴露偏离**：weekly-audit 每周扫 review_at <= today
- **反馈回流**：复盘 outcome → 回填到 sources 笔记

---

## Counter-examples | 反例：什么时候 *不* 该加约束

「约束 = 复利」不是无条件的。**两类场景**约束反而是负价值：

1. **探索期**（你不知道答案在哪）— 探索阶段加结构化约束 = 提前把可能性砍掉。例：早期做内容选题，先不要套模板，先随便写。
2. **一次性产出**（不会复用）— 复利公式分母为 0，约束的成本就是纯负担。例：临时给老板写一页 brief，不要先建 frontmatter。

> **判断公式**：如果"未来这件事至少会发生 5 次"且"每次的输入有 70% 的相似度"，加约束。否则不加。

---

## Implications | 它对接下来 6 个月的影响

如果「约束 = 复利」是真的范式，下一步该被驯化的应该是：

- 🎯 **CODM Prompt 库**（CHIEF.md §4 "Stuck on" 第一项）：现在每次新需求都重写，没沉淀通用机制 → 该建 anchor（Prompt 模板分类） + 必填入口（new-prompt 进 raw/work/prompts/） + 暴露偏离（Prompt 复用率 Dataview） + 反馈回流（每条 prompt 的 used_by 回填）
- 🎯 **竞品监控的洞察沉淀**：现在每天扫 65 个信源，但有效洞察的沉淀率很低 → 该建 anchor（competitive-pattern 分类） + 必填入口（每条强情报必产 number 类笔记） + ...

---

## What this contradicts | 我现在的主张和过去的笔记是否冲突

✅ **不冲突**。`harness-engineering` 早就在说同一件事，`character-consistency-techniques` 也在说，但当时没把它抽象到这个层面。

⚠️ **轻微张力**：[[content-creation-methodology]] §"内容创作三步框架"强调"找角度（60%）" — 找角度本质是一个**反约束**动作（陌生化、跳出常识）。
→ 调和：找角度是探索期（约束反而坏事），但找到角度后的执行期，约束依然是复利。两阶段不矛盾。

---

## Related

- [[harness-engineering]]
- [[spec-driven-development]]
- [[character-consistency-techniques]]
- [[INDEX-by-type]]
- [[CHIEF]]
- [[2026-05-31|2026-05-31 inward-brief（这条 idea 的诞生地）]]
- [[content-creation-methodology]]（轻微张力）

---

## Outcomes | 用过它做了什么（close-the-loop）

待回填。

---
## 引用此页的日报

[[AIGC_Daily_Report_20260409]] · [[AIGC_Daily_Report_20260411]] · [[AIGC_Daily_Report_20260412]] · [[AIGC_Daily_Report_20260413]] · [[AIGC_Daily_Report_20260414]] · [[AIGC_Daily_Report_20260415]] · [[AIGC_Daily_Report_20260430]] · [[AIGC_Daily_Report_20260511]] · [[AIGC_Daily_Report_20260512]] · [[AIGC_Daily_Report_20260513]] · *(共26篇)*
