---
title: 按思考类型索引（capture_type）
type: insight
capture_type: pattern
track: shared
created: 2026-05-31
updated: 2026-05-31
sources:
  - "[[2026-05-31-obsidian-vellum-second-brain]]"
tags:
  - meta
  - graph-health
  - capture-type
aliases:
  - 思考型索引
  - capture-type-index
used_by:
  - "[[constraints-as-leverage]]"
  - "[[CHIEF]]"
  - "[[2026-05-31-obsidian-vellum-second-brain]]"
contribution_count: 3
surfaced_with:
  - "[[constraints-as-leverage]]"
  - "[[2026-05-31-obsidian-vellum-second-brain]]"
  - "[[2026-04-11-obsidian-ai-second-brain]]"
review_flagged: null
---

# 按思考类型索引（capture_type）

> ⭐ **图谱通电的核心维度**。来自 [[2026-05-31-obsidian-vellum-second-brain]]：
>
> *"When you organize by topic, a note about a crypto pattern and a note about a psychological principle never meet. When you organize by type, they both land in the patterns folder and the system finds the connection between them automatically."*

按 `capture_type` 而非主题分类，让跨领域同型笔记自动聚类。判断决策树见 [[CODEBUDDY|CODEBUDDY.md §4.1.1]]。

---

## 🔁 PATTERN — 跨领域反复出现的同一原理

> 这是图谱里最值钱的一类。同一原理在 CODM、心理学、设计、AI 工程多个领域都能找到映射。

```dataview
TABLE WITHOUT ID
  file.link AS "页面",
  track AS "轨道",
  contribution_count AS "用过",
  updated AS "更新"
FROM "wiki"
WHERE capture_type = "pattern" AND !contains(file.path, "_archive")
SORT contribution_count DESC, updated DESC
```

---

## 💡 IDEA — 我自己的观察、假设、主张

> 你独立思考的产物。这一类的密度决定你是否在"用脑"而非"搬运"。

```dataview
TABLE WITHOUT ID
  file.link AS "页面",
  track AS "轨道",
  contribution_count AS "用过",
  updated AS "更新"
FROM "wiki"
WHERE capture_type = "idea" AND !contains(file.path, "_archive")
SORT contribution_count DESC, updated DESC
```

---

## ❓ QUESTION — 真正的未解之惑

> 你确实不知道答案的真问题。这是研究方向的雷达。

```dataview
TABLE WITHOUT ID
  file.link AS "页面",
  track AS "轨道",
  contribution_count AS "用过",
  updated AS "更新"
FROM "wiki"
WHERE capture_type = "question" AND !contains(file.path, "_archive")
SORT contribution_count DESC, updated DESC
```

---

## 📊 NUMBER — 真实数据点

> 带具体数字的事实锚点。决策时最稀缺的弹药。

```dataview
TABLE WITHOUT ID
  file.link AS "页面",
  track AS "轨道",
  contribution_count AS "用过",
  updated AS "更新"
FROM "wiki"
WHERE capture_type = "number" AND !contains(file.path, "_archive")
SORT contribution_count DESC, updated DESC
```

---

## 📰 ARTICLE — 别人写的、你高亮过的素材

> 二手知识。如果这一类占比 > 70%，说明你在搬运而非思考，触发 darwin。

```dataview
TABLE WITHOUT ID
  file.link AS "页面",
  track AS "轨道",
  contribution_count AS "用过",
  updated AS "更新"
FROM "wiki"
WHERE capture_type = "article" AND !contains(file.path, "_archive")
SORT contribution_count DESC, updated DESC
```

---

## ⚠️ 缺失 capture_type 的笔记（必须修复）

```dataview
LIST FROM "wiki"
WHERE !capture_type AND !contains(file.path, "_archive") AND !contains(file.path, "INDEX")
SORT file.path ASC
```

---

## 📈 类型分布健康度基线

| 类型 | 健康占比 | 含义 |
|------|---------|------|
| `pattern` | ≥ 15% | 跨领域抽象能力 |
| `idea` | ≥ 25% | 独立思考密度 |
| `question` | ≥ 10% | 研究方向感 |
| `number` | ≥ 15% | 决策弹药库 |
| `article` | ≤ 35% | 搬运占比上限（超过触发 darwin） |

低于基线 → 触发 [[darwin|darwin]] 反思流程或 [[distill|distill]] 主动蒸馏。

---

## Related

- [[CODEBUDDY|CODEBUDDY.md §4.1.1 capture_type 规范]]
- [[2026-05-31-obsidian-vellum-second-brain]]
- [[ingest]]
- [[connection-surface]]
- [[weekly-audit]]

---
## 引用此页的日报

[[AIGC_Daily_Report_20260409]] · [[AIGC_Daily_Report_20260411]] · [[AIGC_Daily_Report_20260412]] · [[AIGC_Daily_Report_20260413]] · [[AIGC_Daily_Report_20260414]] · [[AIGC_Daily_Report_20260415]] · [[AIGC_Daily_Report_20260430]] · [[AIGC_Daily_Report_20260511]] · [[AIGC_Daily_Report_20260512]] · [[AIGC_Daily_Report_20260513]] · *(共49篇)*

---
*品牌设计库：[[brand-design-library]]*


## 产出归档

[[README]]

<!-- 反向引用 -->
[[awesome-design-md]]

<!-- 反向引用 -->
[[output-generator]]
