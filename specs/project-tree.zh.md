# 项目结构

```text
awesome-one-person-company/
├── .gitignore
├── AGENTS.md -> specs/constitution.zh.md
├── README.md
├── CONTRIBUTING.md
├── LICENSE
├── mkdocs.yml
├── specs/
│   ├── constitution.zh.md
│   ├── prd.zh.md
│   ├── project-tree.zh.md
│   ├── tasks.zh.md
│   ├── final_check.zh.md
│   └── content/
│       ├── 01_market_and_audience.zh.md
│       ├── 02_build_stack.zh.md
│       ├── 03_growth_and_operations.zh.md
│       ├── 04_governance_and_quality.zh.md
│       └── 05_topic_collection_plan.zh.md
├── docs/
│   ├── index.md
│   ├── topics/
│   │   ├── 01_opportunity_validation.md
│   │   ├── 02_ai_coding_and_sdd.md
│   │   ├── ...
│   │   └── 20_reusable_engines_and_platforms.md
│   └── assets/images/
└── .github/
    ├── ISSUE_TEMPLATE/
    ├── workflows/
    │   └── deploy-mkdocs.yml
    └── pull_request_template.md
```

## 目录职责

- 根目录文件：英文项目入口、贡献说明、MIT 许可证和文档站点配置。
- `.gitignore`：排除本地 MkDocs `site/` 产物和 Python 缓存；其中 `/site/` 规则不得删除或放宽。
- `AGENTS.md`：指向 `specs/constitution.zh.md` 的相对符号链接，不保存第二份 Agent 规则内容。
- `specs/`：唯一的项目规格来源；`constitution.zh.md` 同时承担唯一 Agent 执行规范，内容保持中文。
- `specs/content/`：五个分阶段的信息收集页面；每个阶段以 30–50 条可核实信息为目标，若充分检索后不足 30 条，必须记录缺口而非硬凑内容。
- `docs/`：仅面向读者的英文页面；`topics/` 中每份页面对应 PRD 的一个 Topic。
- `docs/assets/images/`：项目图片与图表；只保存有明确读者价值的原创或可合法复用资产。
- `.github/`：英文协作模板与自动部署工作流。

## 模板遗留与结构约束

- 复制模板带来的 `README.zh.md`、`CONTRIBUTING.zh.md`、`docs/zh/`、`docs/en/` 和双语检查工具不属于该英文单语项目的最终结构。所有 specs 完成、首次基线 push 成功且 `main` 已受保护后，才可按明确范围清理或迁移它们。
- 任何新增文件必须归入其唯一职责目录，不得在多个位置保存同一权威内容。
- README、MkDocs 导航和 `docs/topics/` 的路径必须与此结构保持一致。
