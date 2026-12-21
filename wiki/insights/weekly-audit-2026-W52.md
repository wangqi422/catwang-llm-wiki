---
title: "周审计报告 · 2026 第 52 周"
type: insight
capture_type: pattern
track: shared
created: 2026-12-21
updated: 2026-12-21
used_by: []; contribution_count: 0; surfaced_with: []; review_flagged: null
tags:
  - vault-health
  - weekly-audit
---

# 周审计报告 · 2026 第 52 周

> 扫描 wiki/ 根目录 **118 篇**（审计前），活跃 **107 篇**，本周新标 REVIEW **0 篇**，归档 **11 篇**。  
> 执行时间：2026-12-21 09:55（周一自动化 · W51 未执行，本周补做归档复核）

## 📊 活性统计

| 维度 | 数量 | 占比 |
|-----|-----|-----|
| 活跃（used_by / surfaced_with / 入向链 / 14d 内修改 / active tag） | 107 | 100%（审计后）|
| 本周新标 REVIEW（首次发现） | 0 | 0% |
| 本周归档（标记满 14-21 天，无活性） | 11 | — |
| **审计后 wiki/ 根总数** | **107** | 100% |
| _archive/ 累计 | 12 | — |

> 健康基线：活跃占比应 ≥ 60%。当前 **100%**（审计后）— ✅ **良好**。
>
> **口径延续 W50 修正**：已被 `review_flagged` 标记的笔记，其 mtime 由审计写标记时刷新，不得用「14 天内修改」自证判活；入向 wikilink 统计排除 weekly-audit / weekly-connections / inward-briefs / INDEX-by-type 四类系统报告作为源。

## 🟡 本周新标 REVIEW（0 篇）

无。本周审计前 13 篇带 `review_flagged` 字段的笔记中，11 篇为 W49（11-30）/ W50（12-07）已标记待归档，2 篇为字段空值（constraints-as-leverage / INDEX-by-type，见异常）。无新的首次发现。

## 📦 本周归档（11 篇 · 已执行）

W49（11-30，满 21 天）10 篇 + W50（12-07，满 14 天）1 篇，全部满足：used_by 空 / surfaced_with 空 / 无 wiki 层入向链 / 无 active tag。归档前已做**溯源检查**（W50 连接报告 [需确认] 建议）：11 篇 surfaced_with 全空、无活跃页 sources 引用，反向引用仅来自 raw/ 只读素材层（不计活性），排除无误删连接。

| 笔记 | REVIEW 起 | 已标记 | 归档路径 |
|-----|----------|--------|---------|
| [[2026-05-31-cref进阶]] | 2026-11-30 | 21 天 | _archive/2026-12-2026-05-31-cref进阶.md |
| [[2026-05-31-s39海报风格选型]] | 2026-11-30 | 21 天 | _archive/2026-12-2026-05-31-s39海报风格选型.md |
| [[chunking]] | 2026-11-30 | 21 天 | _archive/2026-12-chunking.md |
| [[karpathy]] | 2026-11-30 | 21 天 | _archive/2026-12-karpathy.md |
| [[llm wiki]] | 2026-11-30 | 21 天 | _archive/2026-12-llm wiki.md |
| [[卡尼曼-思考快与慢]] | 2026-11-30 | 21 天 | _archive/2026-12-卡尼曼-思考快与慢.md |
| [[塔勒布-反脆弱]] | 2026-11-30 | 21 天 | _archive/2026-12-塔勒布-反脆弱.md |
| [[数字生命卡兹克]] | 2026-11-30 | 21 天 | _archive/2026-12-数字生命卡兹克.md |
| [[老王]] | 2026-11-30 | 21 天 | _archive/2026-12-老王.md |
| [[芒格-穷查理宝典]] | 2026-11-30 | 21 天 | _archive/2026-12-芒格-穷查理宝典.md |
| [[2026-03-27-周复习]] | 2026-12-07 | 14 天 | _archive/2026-12-2026-03-27-周复习.md |

> 归档文件均加 `archived_at: 2026-12-21` + `archived_reason` 字段。未删除，可随时移回 wiki/。

## 💡 建议复活（surface 但未 used_by）

| 笔记 | 状态 |
|-----|------|
| [[constraints-as-leverage]] | surfaced_with 非空 + 多条入向链，但 used_by 空 → 建议在决策/写作中实际引用一次 |
| [[content-creation-methodology]] | 45 条入向链，active tag，但无 used_by → 可作为写作激活入口 |
| [[harness-engineering]] | 49 条入向链，核心概念页，无 used_by → 建议绑定一个真实项目 |

## 🚨 异常

- **知识层 mtime 持续冻结**：118 篇中绝大多数 mtime 停在 2026-10-26（批量改写），14d 判活条件对多数笔记失效；判活主要靠入向链。全库 used_by / surfaced_with 仍近 0 篇——真实使用活性指标缺失，已在连接报告持续追踪。
- **空 REVIEW 字段**：[[constraints-as-leverage]] / [[INDEX-by-type]] 的 `review_flagged:` 仍为空值（W27/W49/W50 三次提示未处理）。本次不计入 REVIEW，也不归档（二者为活跃枢纽页，有入向链）。建议下次手动清空该字段或写 `null`。
- **W51 缺跑**：上周（12-14）审计未执行，本周补做归档复核，导致 10 篇 REVIEW 延长至 21 天（原复核日 12-14）。建议核查 automation 12-14 触发日志。

## 🔄 待复盘决策（close-the-loop）

| 决策 | 决定 | review_at | 待复盘天数 |
|-----|-----|-----------|-----------|
| — | 无待复盘决策（`wiki/decisions/` 仅 README） | — | — |

---

*报告生成：weekly-audit skill | 2026 W52 | 下次审计：2026-12-28（W53）*
