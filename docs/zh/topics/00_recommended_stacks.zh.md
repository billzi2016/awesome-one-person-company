# 00. 推荐组合

推荐组合放在第 0 章，是为了让读者先看到可执行路线，再按需进入后面的细分 topic。这里不是唯一答案，而是给一人公司快速选栈的起点：先把业务跑起来，再决定哪些模块需要换成更重、更稳或更可控的方案。

每套组合都按同一个逻辑写：适合什么项目，省掉哪些工作，主要限制是什么，什么时候该替换。商业平台只列名称和特点，不加商业链接。

## 00.1 Vue + Django：稳妥型 SaaS 和后台业务

Vue + Django 适合后台系统、B2B SaaS、数据录入、审批、报表、客户门户、内部工具和业务管理系统。Vue 负责前端交互和管理界面，Django 负责认证、权限、ORM、后台、API 和业务逻辑。它的优点是清楚、成熟、文档多，适合一人公司长期维护。

这一套能省掉很多基础工作：Django Admin 可以先承担内部管理后台，Django ORM 能快速建数据模型，Django REST Framework 或 Ninja 可以提供 API，前端用 Vue、Nuxt、Element Plus、Naive UI 或 Ant Design Vue 做管理界面。

限制是前后端分离后会多一层 API 维护，权限和序列化要认真设计。如果产品只是简单内容站或极轻量工具，Vue + Django 可能偏重；如果后续进入复杂企业权限、审计、队列和报表，它反而更稳。

可替换项：前端可以换 Nuxt 或 React；后端可以换 FastAPI；数据库优先 PostgreSQL；身份可以从 Django 内置账号起步，后续接 Clerk、Auth0、WorkOS 这类托管身份平台名称对照。

## 00.2 Spring Boot + Vue：企业系统和 Java 生态

Spring Boot + Vue 适合企业内部系统、权限复杂的管理后台、B2B 产品、政府/行业客户、流程审批、报表和需要 Java 生态的项目。它比 Django 更重，但在企业开发、权限、审计、集成和长期维护上有成熟路径。

这套组合适合借鉴 RuoYi、若依类后台、Spring Security、MyBatis-Plus、Sa-Token、Vue admin 模板等成熟轮子。一个人做时，不要把所有企业架构都搬进来；先保留用户、角色、菜单、权限、审计、字典、文件、任务和核心业务模块。

限制是样板代码多，配置多，启动慢，过度分层容易让小项目变成大公司项目。只有当客户、行业或团队背景明确偏 Java 时才优先选它。

可替换项：后端可以换 Kotlin + Spring；前端可以换 React；权限可以先用轻量 RBAC，等企业客户出现后再加组织、审计和 SSO。

## 00.3 Next.js + 托管身份：内容驱动 SaaS 和开发者工具

Next.js + 托管身份平台适合 landing page、文档、博客、开发者工具、dashboard、订阅产品、AI 工具和内容驱动 SaaS。Next.js 能把内容、页面、API route 和前端体验放在同一套工程里，适合快速上线。

这一套省掉的是内容站和产品站之间的割裂。首页、文档、价格页、登录后 dashboard、简单 API、webhook endpoint 都可以先放在一个项目里。身份平台名称可以作为对照：Clerk、Auth0、WorkOS、Firebase Auth、Supabase Auth。只列名称，不加商业链接。

限制是业务复杂后，后端逻辑容易挤在前端工程里。支付、队列、长任务、权限、数据库迁移和后台管理要早设边界，否则后期会乱。

可替换项：数据库可以用 PostgreSQL + Prisma 或 Drizzle；后台任务可以接 Trigger.dev、Inngest、Temporal 这类名称对照；部署可以用 Vercel、Netlify、Render、Fly.io 名称对照，也可以自托管。

## 00.4 BaaS-first：最快原型和低代码后台

BaaS-first 适合验证阶段、MVP、内部工具、社区产品、轻量 SaaS、移动 app 后端和数据结构还没稳定的项目。Supabase、Appwrite、PocketBase、Nhost、Firebase、Convex 这类方案能快速提供数据库、认证、文件、实时能力、function 和后台界面。商业平台只列名称，不加商业链接。

这一套省掉的是后端起步成本。你可以先把登录、数据表、文件上传、权限和 API 跑起来，把精力放在用户问题和核心流程上。

限制是迁移边界要提前想。数据库权限、业务逻辑、serverless function、文件路径、实时订阅和认证模型如果全部写死在平台里，后续换栈会很痛。

可替换项：早期可以 PocketBase 单文件部署；需要 PostgreSQL 生态时优先 Supabase；需要移动端生态和 Google 平台时可以看 Firebase 名称对照；需要自托管控制时看 Appwrite 或 Nhost。

## 00.5 自托管后台：RuoYi / Django Admin / Directus / Strapi

自托管后台适合内容管理、业务管理、数据审核、客户记录、订单处理、运营配置和内部工具。它不是产品亮点，但能让一个人少写很多 CRUD。

Django Admin 适合 Django 项目内部管理。RuoYi/若依类后台适合 Java + Vue 企业管理系统。Directus 适合数据库优先的内容和数据后台。Strapi、Payload、Keystone 适合 headless CMS 和内容模型。

限制是后台很容易变成“万能入口”，最后业务规则散在表单、hook、脚本和人工流程里。关键业务仍然要写在清楚的后端模块里，后台只负责操作和审核。

可替换项：内容为主用 CMS；流程为主用业务后台；数据为主用 Directus；企业权限为主用 Spring Boot + Vue。

## 00.6 AI 工具产品：Next.js + Python/FastAPI + 队列

AI 工具产品适合文本处理、代码生成、图片/文档处理、内部 agent、工作流助手、资料分析和自动化服务。前端可以用 Next.js，后端可以用 FastAPI，长任务用队列，结果存 PostgreSQL 或对象存储。

这一套省掉的是前端和 AI 后端互相拖累。短请求走 API，长任务进队列，文件进对象存储，状态写数据库，前端轮询或订阅任务状态。

限制是成本和失败处理。AI API 会超时、失败、涨价、变慢，用户输入也会很乱。必须有重试、取消、日志、费用上限、内容长度限制和结果回放。

可替换项：队列可以用 Celery、RQ、Dramatiq、BullMQ、Temporal、Inngest、Trigger.dev 名称对照；模型网关和商业模型平台只列名称，不加链接。

## 00.7 数据产品：PostgreSQL + DuckDB + Metabase

数据产品适合报表、行业目录、数据清洗、CSV/Excel 分析、轻量 BI、内部数据服务和付费数据看板。PostgreSQL 存业务数据，DuckDB 处理本地文件和分析查询，Metabase 做 dashboard。

这一套省掉的是过早引入数据仓库。早期你可以用数据库、定时导入、少量 SQL 和 dashboard 解决 80% 问题。

限制是数据来源、字段定义、权限和更新频率。数据产品不能靠“看起来像真的”内容填充；每个数据源、字段含义、更新时间和限制都要写清楚。

可替换项：数据量变大后看 BigQuery、Snowflake、Redshift、Databricks 名称对照；转换流程稳定后加 dbt Core；需要数据同步再看 Airbyte、Meltano。

## 00.8 内容和 SEO 产品：Astro / MkDocs / Docusaurus + 轻量 analytics

内容驱动产品适合资料目录、课程、文档、行业知识库、模板库、工具集合、research hub 和 Awesome list。Astro 适合内容站和落地页，MkDocs 适合文档目录，Docusaurus 适合产品文档和版本化资料。

这一套省掉的是复杂应用开发。你先把结构、页面、关键词、摘要、内部链接、更新节奏和订阅入口做好，再决定是否需要登录、支付和 dashboard。

限制是内容质量和维护。SEO 不是堆关键词，每个页面都要回答真实问题。资料目录尤其要防垃圾内容、广告和无来源数据。

可替换项：Newsletter 可以用 Listmonk、Ghost、Beehiiv、Substack 名称对照；analytics 可以用 Plausible、Umami、Matomo、PostHog。

## 00.9 Marketplace：Medusa / Saleor + Stripe Connect 名称对照

Marketplace 适合撮合供需、卖家入驻、商品/服务目录、订单、支付分账、评价、争议处理和平台规则。它比普通 SaaS 难，因为你要同时解决买家和卖家两边的问题。

Medusa、Saleor、Vendure、Spree 可以提供 commerce 基础。Stripe Connect、Sharetribe、Shopify、Mirakl 这类商业平台名称可以作为能力对照，但不加链接。

限制是合规和运营压力。分账、退款、税务、争议、欺诈、内容审核、卖家质量和客服都会变成真实成本。一个人做 marketplace，最好从极窄垂直场景和手动审核开始。

可替换项：如果只是卖自己的数字产品，用普通支付和文件交付就够了；如果只是线索撮合，可以先用表单、CRM 和人工匹配，不要直接做完整 marketplace。

## 00.10 可观测性组合：Grafana + Prometheus + Loki

可观测性组合适合已经上线、有客户、有后台任务、有支付或有多个服务的项目。Prometheus 收指标，Grafana 看 dashboard，Loki 查日志，Alertmanager 做告警，Healthchecks 盯定时任务，Uptime Kuma 做外部可用性检查。

这一套省掉的是出事时盲查。你能看到请求量、错误率、延迟、任务失败、支付 webhook 失败、数据库问题和服务可用性。

限制是维护成本。小项目不需要一开始就全上；先做 uptime、错误追踪、日志和备份，再逐步加指标、dashboard、traces。

可替换项：托管可观测平台名称包括 Datadog、New Relic、Grafana Cloud、Honeycomb、Sentry、Better Stack。只列名称，不加链接。

## 00.11 美国 funding 型项目：技术创新 + SBIR/STTR 路线

如果项目有明确研发创新、美国 agency mission fit、技术验证计划和商业化路径，可以考虑 SBIR/STTR。技术栈不应该为了 proposal 好看而复杂化；Phase I 更需要清楚验证目标、实验计划、prototype 和风险。

适合的工程组合通常是：规格文档、可运行 demo、实验记录、数据来源、版本控制、SBOM、许可证说明、部署说明和可复现实验。这里 AI 编程可以加速原型，但不能编造数据、结果或 funding 资格。

限制是申请成本。SBIR/STTR 不适合普通 SaaS 套壳、内容站、咨询服务或没有研发属性的业务。

可替换项：如果 funding fit 不强，优先做客户预售、付费试点、采购相邻小合同或公开 launch。

## 00.12 怎么选

如果目标是最快验证，选 BaaS-first 或内容/SEO 组合。如果目标是长期 B2B SaaS，选 Vue + Django 或 Next.js + 清楚后端边界。如果目标是企业 Java 客户，选 Spring Boot + Vue。如果目标是 AI 工具，选 Next.js + Python/FastAPI + 队列。如果目标是数据产品，选 PostgreSQL + DuckDB + Metabase。如果目标是 marketplace，先做窄场景和人工审核，不要一开始追求平台完整性。

选栈不要只看流行度。一个人能不能维护、能不能部署、能不能排错、能不能迁移、能不能控制成本，比“看起来先进”更重要。
