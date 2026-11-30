---
title: "周审计报告 · 2026 第 49 周"
type: insight
capture_type: pattern
track: shared
created: 2026-11-30
updated: 2026-11-30
used_by: []; contribution_count: 0; surfaced_with: []; review_flagged: null
tags:
  - vault-health
  - weekly-audit
---

# 周审计报告 · 2026 第 49 周

> 扫描 wiki/ 根目录 **118 篇**，活跃 **108 篇**，本周新标 REVIEW **10 篇**，归档 **0 篇**。  
> 执行时间：2026-11-30 09:55（周一自动化）

## 📊 活性统计

| 维度 | 数量 | 占比 |
|-----|-----|-----|
| 活跃（used_by / surfaced_with / 入向链 / 14d 内修改 / active tag） | 108 | 91.5% |
| 本周新标 REVIEW（首次发现） | 10 | 8.5% |
| 归档（连续 28 天沉睡） | 0 | 0% |
| **总数** | **118** | 100% |

> 健康基线：活跃占比应 ≥ 60%。当前 **91.5%** — ✅ **良好**。
>
> **口径说明**：本周恢复 W27（2026-07-06）后中断 22 周的审计。判活严格按 skill 5 项条件；入向 wikilink 统计排除 weekly-audit / weekly-connections / inward-briefs 三类系统报告作为源（避免自证循环）。与 W27「活跃 5 篇」的巨大差异源于口径变化与知识层 10-26 批量冻结后的链接沉淀，非笔记内容突变。

## 🟡 本周新标 REVIEW（10 篇 · 首次发现）

| 笔记 | 类型 | 上次修改 | 标记原因 |
|-----|------|---------|---------|
| [[2026-05-31-cref进阶]] | stub | 2026-10-26 | 无 used_by / surfaced_with / 入向链 / 14d 修改 |
| [[2026-05-31-s39海报风格选型]] | stub | 2026-10-26 | 同上 |
| [[chunking]] | stub | 2026-10-26 | 同上 |
| [[karpathy]] | stub | 2026-10-26 | 同上 |
| [[llm wiki]] | stub | 2026-10-26 | 同上 |
| [[卡尼曼-思考快与慢]] | stub | 2026-10-26 | 同上 |
| [[塔勒布-反脆弱]] | stub | 2026-10-26 | 同上 |
| [[数字生命卡兹克]] | stub | 2026-10-26 | 同上 |
| [[老王]] | stub | 2026-10-26 | 同上 |
| [[芒格-穷查理宝典]] | stub | 2026-10-26 | 同上 |

> 均为人物/概念 stub 节点，正文只有一句话 + 相关知识链接，无独立论点。首次标记 REVIEW（frontmatter `review_flagged: 2026-11-30` + 文件头软提示），**未归档**。两周内若仍无 used_by 增量 → 下次审计自动归档到 `_archive/`。

## 📦 本周归档（0 篇）

无。REVIEW 标记首次生效，需满 14 天后再判定。

## 💡 建议复活（surface 但未 used_by）

| 笔记 | 状态 |
|-----|------|
| [[constraints-as-leverage]] | surfaced_with 非空 + 18 条入向链，但 used_by 空 → 建议在决策/写作中实际引用一次 |
| [[content-creation-methodology]] | 45 条入向链，active tag，但无 used_by → 可作为写作激活入口 |
| [[harness-engineering]] | 49 条入向链，核心概念页，无 used_by → 建议绑定一个真实项目 |

## 🚨 异常

- **知识层 mtime 集体冻结**：118 篇中绝大多数 mtime 停在 2026-10-26 09:43（批量改写），14d 判活条件对全库失效；本周判活主要靠入向链 + frontmatter 引用。
- **空 REVIEW 字段**：[[constraints-as-leverage]] / [[INDEX-by-type]] 的 `review_flagged:` 为空值（历史遗留），W27 曾提示清除但未处理。本次按「空值 ≠ 已标记」处理。
- **frontmatter 缺失**：10 篇新标 REVIEW 的 stub 均缺 `type` / `capture_type`，已保留原结构仅追加 REVIEW 字段。

## 🔄 待复盘决策（close-the-loop）

| 决策 | 决定 | review_at | 待复盘天数 |
|-----|-----|-----------|-----------|
| — | 无待复盘决策（`wiki/decisions/` 仅 README） | — | — |

---

*报告生成：weekly-audit skill | 2026 W49 | 下次审计：2026-12-07*
