# 项目结构

```text
awesome-one-person-company/
├── .gitignore
├── AGENTS.md -> specs/constitution.zh.md
├── CONTRIBUTING.md
├── LICENSE
├── README.md
├── README.zh.md
├── mkdocs.yml
├── specs/
│   ├── constitution.zh.md
│   ├── prd.zh.md
│   ├── project-tree.zh.md
│   ├── tasks.zh.md
│   └── final_check.zh.md
├── docs/
│   ├── en/
│   │   ├── index.md
│   │   └── topics/
│   │       ├── 00_recommended_stacks.md
│   │       ├── 01_market_and_audience.md
│   │       ├── ...
│   │       └── 23_design_patterns_and_principles.md
│   ├── zh/
│   │   ├── index.zh.md
│   │   └── topics/
│   │       ├── 00_recommended_stacks.zh.md
│   │       ├── 01_market_and_audience.zh.md
│   │       ├── ...
│   │       └── 23_design_patterns_and_principles.zh.md
│   └── assets/images/
├── skill/
│   ├── en/
│   │   ├── SKILL.md
│   │   └── references.md
│   └── zh/
│       ├── SKILL.zh.md
│       └── references.zh.md
├── tools/
│   ├── check_bilingual_files.py
│   └── check_bilingual_files.log
└── .github/
    ├── ISSUE_TEMPLATE/
    ├── workflows/
    │   └── deploy-mkdocs.yml
    └── pull_request_template.md
```

## 目录职责

- 根目录文件：英文项目入口、中文入口、贡献说明、MIT 许可证和文档站点配置。
- `.gitignore`：排除本地 MkDocs `site/` 产物、Python 缓存和双语检查 log；其中 `/site/` 规则不得删除或放宽。
- `AGENTS.md`：指向 `specs/constitution.zh.md` 的相对符号链接，不保存第二份 Agent 规则内容。
- `specs/`：唯一的项目规格来源；`constitution.zh.md` 同时承担唯一 Agent 执行规范，内容保持中文。
- `docs/zh/`：面向读者的中文原稿页面；00–23 共 24 个 Topic，直接依据 PRD 和已核实来源写作。
- `docs/en/`：用户明确要求翻译后写入，与中文原稿完整对应；00–23 共 24 个 Topic。
- `docs/assets/images/`：项目图片与图表；只保存有明确读者价值的原创或可合法复用资产。
- `skill/`：一人公司构建 Skill；中文为源版本，英文为翻译版本，用于商业计划可行性、技术栈、funding、建站路径和任务拆分分析。
- `tools/`：双语文件一致性检查工具；检查结果写入同名 log，log 不进入 Git。
- `.github/`：英文协作模板与自动部署工作流。

## 模板遗留与结构约束

- `README.zh.md`、`docs/zh/`、`docs/en/` 和双语检查工具按双语原稿与翻译流程保留。
- 翻译任务之外不得随意改写 `docs/en/`；本项目英文内容已在用户明确要求后生成，并通过双语检查。
- 任何新增文件必须归入其唯一职责目录，不得在多个位置保存同一权威内容。
- README、MkDocs 导航、`docs/zh/topics/`、`docs/en/topics/` 和 `skill/` 的路径必须与此结构保持一致。
