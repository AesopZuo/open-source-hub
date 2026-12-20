# Open Source Hub · 开源项目与 Skill 索引库

> **高效选型，高品质复用。** 一个把「找开源项目 → 评估 → 落地」沉淀为长期资产的工作台，而非一次性对话。

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Maintained](https://img.shields.io/badge/maintained-yes-brightgreen.svg)](#)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-blue.svg)]()

---

## 为什么存在这个仓库

每次需要找一个开源项目或 Skill，都要从零开一个新对话：临时搜索、临时评估、临时取舍——**结果不留存，经验不沉淀，下一次还是从零开始**。

这个仓库解决三个问题：

| 痛点 | 本仓库的做法 |
|------|--------------|
| 每次从零对话找项目，耗时且随机 | 结构化索引 `index/`，按场景一键定位，直接复用结论 |
| 找到了但不确定靠不靠谱、能不能商用 | 统一评估标准（活跃度 / 许可证 / 维护度 / 替代品），入库即打分 |
| 复用过程靠记忆，无法复现 | 每个项目一张「项目卡片」，附复用方式、改造点、踩坑记录 |

**一句话：这里是你唯一的「开源项目入口」，不是又一次临时搜索。**

---

## 高效 + 高品质：本仓库的两条底线

这个仓库的存在本身，就是对「高效」与「高品质」的追求。落到操作上，是两条**不可妥协的底线**：

### 底线一 · 高效（Effortless）

- **30 秒定位**：任何需求，先查 `index/`。能查到就直接用结论，不重复搜索、不重复评估。
- **一次评估，长期复用**：项目一旦入库并打分，后续同类需求直接引用，不再重新论证。
- **模板化沉淀**：新增项目用 `index/_template.md` 填空，3 分钟完成录入，格式统一。
- **脚本化提速**：`scripts/` 提供 GitHub 批量采集脚本，批量拉取 star / 活跃度 / license，人工只做判断。

### 底线二 · 高品质（High-standard）

- **准入门槛**：入库项目必须通过「五维评估」——活跃度、许可证、维护度、社区、适配度；**不达标不入库**，宁缺毋滥。
- **可商用先确认**：许可证不明确（无 LICENSE 或限制性协议）的项目，一律标注 ⚠️ 并禁止直接商用，绝不含糊。
- **记录真实踩坑**：每个项目卡片必须有「改造点 / 坑」一栏，没有亲身验证过的项目不写「已验证」。
- **定期复审**：沉睡项目（12 个月无提交）、许可证变更、已归档仓库，季度复审时标注状态，不让索引库腐烂。

> 评价一个项目是否值得入库，本质上是问：**它能不能让下一次的我，更省时间、更少踩坑、更有把握？**

---

## 目录结构

```
open-source-hub/
├── README.md                 # 本文件 · 仓库方法论与使用说明
├── LICENSE                   # MIT
├── index/                    # 【核心】项目索引表
│   ├── README.md             # 索引使用指南 + 字段说明
│   ├── _template.md          # 项目卡片模板（复制即用）
│   └── projects.md           # 已评估入库的项目清单（主表）
├── skill/                    # 核心 Skill（可安装）
│   └── repo-radar/           # 「开源项目雷达」Skill
├── expert/                   # 专家包（可注册到专家中心）
│   ├── .codebuddy-plugin/plugin.json
│   ├── agents/               # 专家角色定义
│   ├── avatars/              # 头像
│   └── skills/               # 专家自带技能
├── scripts/                  # 采集 / 校验脚本
│   └── github_fetch.py       # 批量拉取 GitHub 项目指标
└── docs/                     # 方法论与规范
    └── evaluation-criteria.md # 五维评估标准详解
```

## 快速上手

### 1. 查一个项目（最高频）

```bash
# 打开 index/projects.md，按「场景」列检索
# 例如想找「文档解析」类：搜 "PDF" 或 "文档"
```

### 2. 录入一个新项目

1. 复制 `index/_template.md` → 改名放入 `index/projects/` 或直接追加到 `index/projects.md`
2. 按卡片字段填写，**许可证与活跃度必填**
3. 在 `index/projects.md` 主表加一行摘要（场景 / 名称 / 评分 / 状态）

### 3. 批量拉取指标（可选）

```bash
python scripts/github_fetch.py owner/repo1 owner/repo2 owner/repo3
# 输出：star 数、最近提交、license、archived 状态，供五维评估参考
```

### 4. 用 Skill / 专家

- **Skill**：`skill/repo-radar/` —— 描述需求，自动「检索 → 五维打分 → 复用建议 → 沉淀卡片」
- **专家**：`expert/` —— 开源选型与技术甄别专家包，可注册到专家中心

---

## 五维评估速查

| 维度 | 看什么 | 权重建议 |
|------|--------|----------|
| 活跃度 | 最近 12 个月提交频率、issue 响应 | 高 |
| 许可证 | 有明确 LICENSE、是否允许商用（MIT/Apache-2.0 友好） | **一票否决** |
| 维护度 | 是否归档、待处理 issue 是否积压、发布节奏 | 高 |
| 社区 | star 增长、贡献者数量、文档完整度 | 中 |
| 适配度 | 是否匹配当前真实场景、改造成本 | 高 |

> 详细判据与打分规则见 `docs/evaluation-criteria.md`。

---

## 维护节奏

- **新增**：随时。有新项目评估通过即入库。
- **复审**：每季度一次，对主表全部项目跑一遍 `scripts/github_fetch.py`，标注 `active / stale / archived`。
- **下线**：归档或许可证变更的项目，从主表移到 `index/deprecated.md`，保留记录不直接删。

---

## 许可证

本仓库内容采用 [MIT License](LICENSE)。
