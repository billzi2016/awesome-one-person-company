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
├── docs/
│   ├── en/
│   │   ├── index.md
│   │   └── topics/
│   ├── zh/
│   │   ├── index.zh.md
│   │   └── topics/
│   │       └── 01_market_and_audience.zh.md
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
- `docs/zh/`：面向读者的中文原稿页面；每份 Topic 页面直接依据 PRD 和已核实来源写作。
- `docs/en/`：仅在用户明确要求翻译后写入与中文原稿完整对应的英文页面。
- `docs/assets/images/`：项目图片与图表；只保存有明确读者价值的原创或可合法复用资产。
- `.github/`：英文协作模板与自动部署工作流。

## 模板遗留与结构约束

- `README.zh.md`、`CONTRIBUTING.zh.md`、`docs/zh/`、`docs/en/` 和双语检查工具按双语原稿与翻译流程保留；不得在未获明确翻译授权时修改 `docs/en/`。
- 任何新增文件必须归入其唯一职责目录，不得在多个位置保存同一权威内容。
- README、MkDocs 导航和 `docs/topics/` 的路径必须与此结构保持一致。
