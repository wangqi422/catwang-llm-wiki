---
title: "周审计报告 · 2026 第 53 周"
type: insight
capture_type: pattern
track: shared
created: 2026-12-28
updated: 2026-12-28
used_by: []; contribution_count: 0; surfaced_with: []; review_flagged: null
tags:
  - vault-health
  - weekly-audit
---

# 周审计报告 · 2026 第 53 周

> 扫描 wiki/ 根目录 **107 篇**，活跃 **107 篇（100%）**，本周新标 REVIEW **0 篇**，归档 **0 篇**。  
> 执行时间：2026-12-28 09:48（周一自动化 · W53）

## 📊 活性统计

| 维度 | 数量 | 占比 |
|-----|-----|-----|
| 活跃（used_by / surfaced_with / 入向链 / 14d 内修改 / active tag） | 107 | 100% |
| 本周新标 REVIEW（首次发现） | 0 | 0% |
| 本周归档 | 0 | 0% |
| **wiki/ 根总数** | **107** | 100% |
| _archive/ 累计 | 12 | — |

> 健康基线：活跃占比应 ≥ 60%。当前 **100%** — ✅ **良好**。
>
> **口径延续 W50/W52 修正**：`review_flagged` 笔记的 mtime 由审计写标记时刷新，禁止用「14d 内修改」自证判活；入向 wikilink 统计排除 weekly-audit / weekly-connections / inward-briefs / INDEX-by-type 四类系统报告作为源。

## 🟡 本周新标 REVIEW（0 篇）

无。5 项活性判据逐篇扫描 107 篇，无笔记同时满足「used_by 空 + surfaced_with 空 + 无入向链 + 14 天未改 + 无 active tag」。W52 归档的 11 篇 stub 已全部进入 `_archive/`，本周无残留 REVIEW 标记。

## 📦 本周归档（0 篇）

无。最近一次归档为 W52（2026-12-21，11 篇），距今 7 天，无笔记满足「已标 REVIEW 满 14 天」的归档条件。

## 💡 建议复活（surface 但未 used_by）

| 笔记 | 状态 |
|-----|------|
| [[constraints-as-leverage]] | surfaced_with 非空 + 多条入向链，但 used_by 空 → 建议在决策/写作中实际引用一次 |
| [[content-creation-methodology]] | 45 条入向链，active tag，但无 used_by → 可作为写作激活入口 |
| [[harness-engineering]] | 49 条入向链，核心概念页，无 used_by → 建议绑定一个真实项目 |

## 🚨 异常

- **知识层 mtime 持续冻结**：近 7 天（12-21 ~ 12-28）`wiki/` 知识本体与 `raw/work/` 均无新增或修改，实质变更全部发生在 `raw/daily-reports/`（7 期 AIGC 日报）与 `raw/inward-briefs/`（8 篇）。14d 判活条件对多数笔记失效，判活主要靠入向链；全库 `used_by` / `surfaced_with` 仍近 0 篇，**唯一意义指标 `contribution_count` 缺失**，已在连接报告持续追踪。
- **空 REVIEW 字段已修复**：[[constraints-as-leverage]] / [[INDEX-by-type]] 的 `review_flagged:` 空值（W27/W49/W50/W52 四次提示）本周统一改为 `null`，与 frontmatter 强制字段规范对齐。二者均为活跃枢纽页，不归档。

## 🔄 待复盘决策（close-the-loop）

| 决策 | 决定 | review_at | 待复盘天数 |
|-----|-----|-----------|-----------|
| — | 无待复盘决策（`wiki/decisions/` 仅 README） | — | — |

---

*报告生成：weekly-audit skill | 2026 W53 | 下次审计：2027-01-04（W54）*
