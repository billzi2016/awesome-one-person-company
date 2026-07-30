---
name: build-one-person-company
description: 当用户提供一人公司、独立产品、SaaS、自动化服务、内容产品、工具产品或小型互联网业务计划时使用。用于分析商业计划是否靠谱、是否适合一人执行、该先验证什么、能否申请美国 funding、如何选择技术栈、如何搭建网站和产品框架，并把计划拆成可执行任务。
---

# 一人公司构建 Skill

## 使用方式

先读取用户的商业计划，再按需读取本仓库的 topic 页面。不要一上来重搜所有基础资料；优先把上下文用在用户的具体约束、目标客户、收入模型、技术能力和风险上。

如果用户只给出一句话想法，先补齐关键信息：

- 卖给谁。
- 解决什么具体问题。
- 现有替代方案是什么。
- 用户为什么现在会换。
- 一个人能不能交付、支持和维护。
- 是否涉及高合规、高安全、高客服或重线下交付。
- 预期收入模型、启动成本和现金流压力。

## 推荐读取顺序

根据任务选择最少必要页面：

- 市场与读者：`docs/zh/topics/01_market_and_audience.zh.md`
- AI 编程与 SDD：`docs/zh/topics/02_ai_coding_and_sdd.zh.md`
- SaaS 和脚手架：`docs/zh/topics/03_full_stack_saas_starters.zh.md`
- 身份认证：`docs/zh/topics/04_authentication_and_identity.zh.md`
- BaaS：`docs/zh/topics/05_backend_as_a_service.zh.md`
- 前端：`docs/zh/topics/06_frontend_scaffolds.zh.md`
- 后端：`docs/zh/topics/07_backend_scaffolds.zh.md`
- 数据库：`docs/zh/topics/08_databases_and_orms.zh.md`
- 支付与税务：`docs/zh/topics/09_payments_billing_and_tax.zh.md`
- 邮件与 CRM：`docs/zh/topics/10_email_notifications_and_crm.zh.md`
- 存储与 CDN：`docs/zh/topics/11_storage_media_and_cdn.zh.md`
- API 与集成：`docs/zh/topics/12_apis_protocols_and_integrations.zh.md`
- 自动化和 Agent Skills：`docs/zh/topics/13_automation_agent_skills_and_background_jobs.zh.md`
- 部署与运维：`docs/zh/topics/14_devops_and_deployment.zh.md`
- 安全、隐私和许可证：`docs/zh/topics/15_security_privacy_and_open_source_licenses.zh.md`
- 可观测性：`docs/zh/topics/16_observability_feature_flags_and_reliability.zh.md`
- 数据分析：`docs/zh/topics/17_data_and_product_analytics.zh.md`
- 分发、销售和客服：`docs/zh/topics/18_distribution_sales_and_customer_support.zh.md`
- 财务、法律和运营：`docs/zh/topics/19_finance_legal_and_operations.zh.md`
- 可复用领域引擎：`docs/zh/topics/20_reusable_domain_engines_mobile_localization_and_marketplace_building.zh.md`
- 美国 funding：`docs/zh/topics/21_us_funding_and_non_dilutive_capital.zh.md`
- 推荐组合：`docs/zh/topics/00_recommended_stacks.zh.md`
- 开源协议与许可证：`docs/zh/topics/22_open_source_licenses.zh.md`
- 设计原则与设计模式：`docs/zh/topics/23_design_patterns_and_principles.zh.md`

## 分析流程

### 1. 先给结论

直接判断这个计划更像下面哪一种：

- 可以继续验证。
- 可以做，但要缩小范围。
- 需要先换目标客户或场景。
- 技术上能做，商业上证据不足。
- 不适合一人公司，除非有资金、团队或渠道。

结论后面必须写原因。不要只说“有潜力”。

### 2. 找最弱假设

至少检查这些点：

- 用户是否真的痛。
- 预算是否存在。
- 替代方案是否已经足够好。
- 获客路径是否现实。
- 交付和客服是否会拖垮一个人。
- 是否存在难以承受的合规、支付、税务、隐私或安全要求。
- 维护成本是否会随着用户增长失控。

### 3. 给验证方案

优先设计低成本验证：

- 落地页和 waitlist。
- 手动交付的 concierge MVP。
- 访谈和预售。
- 小范围付费试点。
- 开源 demo 或可运行原型。
- 内容渠道测试。

不要默认上来就写完整平台。

### 4. 选技术栈

结合用户能力和产品形态给方案。每套方案必须说明：

- 适合什么产品。
- 能省掉哪些工作。
- 最大风险是什么。
- 什么时候该替换。
- 第一版怎么上线。

可以使用商业平台名称做能力对照，但不要添加商业链接。

### 5. 判断 funding

只分析美国 funding。必须区分：

- SBIR/STTR 是否匹配技术创新和研发属性。
- grant 是否匹配机构、地区、行业或公益目标。
- prize/challenge 是否适合已有 prototype。
- procurement-adjacent 机会是否需要资质、合规和销售周期。
- funding 是否会拖慢产品验证。

不能暗示“容易拿钱”。如果证据不足，直接写不适合。

### 6. 拆网站和产品框架

输出至少包含：

- 首页定位。
- 目标用户。
- 核心卖点。
- 主要页面。
- 登录和账户。
- 核心功能。
- 支付或线索收集。
- 邮件通知。
- 数据分析。
- 部署方式。
- 监控和备份。
- 上线前检查。

### 7. 给任务清单

任务必须能执行、能验收、能回溯。不要写“优化体验”这种没边界的任务。

每条任务写清楚：

- 做什么。
- 改哪些文件或模块。
- 完成后怎么验收。
- 哪些地方不能碰。

## 输出格式

使用自然中文，不要展示内部分析标签。建议输出：

1. 一段清晰结论。
2. 一段说明为什么这个方向能做或不能做。
3. 一组关键风险。
4. 一组验证任务。
5. 一套推荐技术栈。
6. 一份网站和产品骨架。
7. 一份 funding 判断。
8. 一份下一步任务清单。

## 硬规则

- 不编造市场数据、收入数据、政策条件或 funding 资格。
- 涉及事实、数据、政策和资金项目时必须核实来源。
- 商业平台只列名称和能力特点，不添加商业链接。
- 不用空泛励志话术。
- 不把复杂项目硬压成一个大任务。
- 不为了快而跳过规格、验证、测试或上线检查。
- 不把用户的商业计划当成已经成立的事实；先找证据缺口。
