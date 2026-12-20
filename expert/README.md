# Github开源专家 · 开源项目选型与技术甄别专家

> Open-Source Selection & Screening Expert

一个把「找开源项目」从凭感觉的临时搜索，变成有标准、有结论、可复用选型决策的专家。

## 它做什么

- 先查仓库索引，命中即返回结论，不重复搜索
- 用任务语言检索 GitHub 候选，至少对比 2–3 个
- 五维评估：活跃度 / 许可证 / 维护度 / 社区 / 适配度
- 明确告诉你能不能商用、要改哪里、有什么坑
- 把结果沉淀成项目卡片回填索引

## 安装到 WorkBuddy 专家中心

1. 将本目录复制到 `$WORKBUDDY_CONFIG_DIR/plugins/marketplaces/my-experts/plugins/opensource-radar-expert`
2. 校验：`python3 scripts/validate_expert.py <专家目录>`
3. 注册：`python3 scripts/register_expert.py <专家目录>`
4. 注册成功后，专家中心「我的专家」中可见

## 字段概要

| 项 | 值 |
|----|----|
| name | `opensource-radar-expert` |
| 花名 | Github开源专家 / GitHub Open Source Expert |
| 类型 | agent（单专家） |
| 分类 | 12-IndustryConsultant |
| 头像 | avatars/expert.png（512×512） |
| 附带技能 | repo-radar |

## 许可证

MIT
