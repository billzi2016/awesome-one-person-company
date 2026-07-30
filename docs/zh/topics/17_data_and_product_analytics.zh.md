# 17. 数据与产品分析

数据分析的目的不是把每个按钮都埋点，而是让一人公司少靠猜。你需要知道用户从哪里来、看了什么、哪里流失、哪些功能真的被用、哪类客户会付费，以及哪些“看起来很忙”的工作其实没有带来结果。

## 17.1 先决定要回答的问题

在装任何分析工具之前，先写清楚三类问题：

- 获取：用户从哪里来，哪些页面带来注册、waitlist、试用或购买。
- 激活：用户第一次得到价值的动作是什么，卡在哪一步。
- 留存和收入：哪些用户会回来、升级、续费、推荐或产生支持成本。

一人公司不要追求“大而全数据平台”。第一版只需要能解释关键路径：访问、注册、激活、付费、留存、退款、流失、客服和推荐。

## 17.2 Web analytics：看流量和转化

[Plausible Analytics](https://github.com/plausible/analytics) 是开源、隐私友好的 Web analytics，适合看页面访问、来源、目标转化和简单事件。它的价值是清楚、轻量，不会把早期产品拖进复杂报表。

[Matomo](https://matomo.org/free-software/) 是更完整的开源 analytics 平台，适合需要自托管、站点分析、事件、目标、报表和 API 的项目。它功能更重，适合对数据控制权要求更高的站点。

[Umami](https://github.com/umami-software/umami) 是轻量 Web analytics，适合想快速自托管、看访问来源和基础事件的项目。[GoatCounter](https://github.com/arp242/goatcounter) 适合更轻量、隐私友好的网站统计。

[Ackee](https://github.com/electerious/Ackee) 也是自托管 analytics 方向，适合简单页面统计和事件跟踪。小项目选这类工具时，重点不是功能多，而是脚本轻、部署稳、数据能导出。

Google Analytics、Adobe Analytics、Fathom、Simple Analytics、Cloudflare Web Analytics 这类商业或托管 Web analytics 可以作为能力对照：它们通常提供流量来源、转化目标、广告归因、隐私设置、报表和团队权限。这里不提供商业链接；如果产品主要靠内容和 SEO 获客，Web analytics 是最早应该接入的部分。

## 17.3 Product analytics：看用户行为

[PostHog](https://github.com/PostHog/posthog) 是开源产品分析平台，覆盖 product analytics、web analytics、session replay、feature flags、experiments、surveys、data warehouse 和 data pipelines。它适合产品功能较多、需要把行为、实验和反馈放在一起看的项目。

[OpenPanel](https://github.com/Openpanel-dev/openpanel) 是开源 Web 和产品分析平台，强调 funnels、cohorts、user profiles、session history、A/B testing、revenue tracking 和 self-hosting。它适合想要 Mixpanel 风格分析、但又希望保留自托管选择的项目。

[GrowthBook](https://github.com/growthbook/growthbook) 同时覆盖 feature flags、experimentation 和 product analytics。它适合已经需要实验、灰度和指标定义的产品，而不是只想看页面访问的站点。

[Countly](https://github.com/Countly/countly-server) 是开源 product analytics 和 mobile analytics 方向，适合多平台应用、移动端和事件分析需求更强的项目。

Mixpanel、Amplitude、Heap、June、Pendo、FullStory 这类商业产品分析平台可以作为能力对照：它们通常提供事件分析、漏斗、cohort、留存、用户画像、session replay、产品体验分析和团队协作。这里不提供商业链接；如果你还没明确激活事件，先不要被复杂产品分析平台带偏。

## 17.4 事件设计：少而准

事件命名要稳定。建议先从这些事件开始：

- `page_viewed`
- `signup_started`
- `signup_completed`
- `onboarding_completed`
- `project_created`
- `core_action_completed`
- `checkout_started`
- `payment_succeeded`
- `subscription_started`
- `subscription_canceled`
- `support_requested`

每个事件都要有清楚字段，比如 plan、source、campaign、tenant、feature、price、currency、error_code、experiment_variant。不要把整段用户输入、token、邮箱正文、支付敏感信息塞进 analytics。

[Segment Analytics.js](https://github.com/segmentio/analytics-next) 可以作为事件采集接口参考。[RudderStack](https://github.com/rudderlabs/rudder-server) 是开源 customer data platform 方向，适合把事件分发到数据仓库、产品分析和营销工具。

[Snowplow](https://github.com/snowplow/snowplow) 适合更严肃的事件管道和 schema 化采集。它更像数据基础设施，不适合只想看简单页面转化的早期项目。

Segment、RudderStack Cloud、mParticle、Customer.io Data Pipelines、Hightouch、Census 这类商业数据管道平台可以作为能力对照：它们通常提供事件采集、身份合并、目的地分发、仓库同步、实时转发和治理。这里不提供商业链接；一人公司只有在工具变多、事件需要复用时才需要 CDP。

## 17.5 漏斗、留存和 cohort

漏斗适合回答“用户卡在哪一步”，比如访问落地页、点击 CTA、注册、完成 onboarding、创建项目、完成核心动作、开始付费。不要只看注册数；如果注册后没人完成核心动作，说明产品价值没有到达。

留存适合回答“这个产品是否值得用户回来”。内容站看回访和订阅，SaaS 看周留存、月留存、功能重复使用，工具产品看任务完成频率和导出/分享行为。

Cohort 适合比较不同来源、不同价格、不同 onboarding、不同功能入口的用户。小项目不用复杂模型，也能用 cohort 看出哪类用户更值得服务。

[Metabase](https://github.com/metabase/metabase) 适合把数据库里的业务数据做成 dashboard。它对一人公司很实用：不用搭完整数据团队，也能看订单、活跃用户、退款、客服量和内容转化。

[Apache Superset](https://superset.apache.org/) 适合更完整的数据探索和可视化，支持 SQL、dashboard、图表和多数据源。它功能强，但部署和维护比简单 analytics 工具更重。

Mode、Looker、Tableau、Power BI、Hex、Preset 这类商业 BI 和 notebook 平台可以作为能力对照：它们通常提供数据连接、语义层、dashboard、权限、协作、报表订阅和企业治理。这里不提供商业链接；早期项目优先用简单 dashboard 回答固定问题。

## 17.6 实验和 A/B 测试

[GrowthBook documentation](https://docs.growthbook.io/) 适合了解 feature flag 和实验怎么连起来。实验不是“随便换个按钮颜色”，而是先定义目标指标、样本、分组、运行时间和停止条件。

[OpenFeature](https://openfeature.dev/specification/) 可以作为 feature flag API 标准，减少实验代码绑定在某个平台上。产品还小时，可以先手动灰度；当功能和用户群复杂后，再引入统一 feature flag。

[Wasabi](https://github.com/intuit/wasabi) 是开源 A/B testing platform 方向，适合理解实验平台的结构，但维护活跃度和适配成本需要单独检查。

Statsig、Optimizely、VWO、Eppo、LaunchDarkly、Split 这类商业实验和功能开关平台可以作为能力对照：它们通常提供分流、指标、统计引擎、灰度发布、实验报告、SDK 和权限管理。这里不提供商业链接；如果样本量很小，不要把实验结果当成确定结论。

## 17.7 Session replay、调查和用户反馈

Session replay 适合发现用户在哪里误点、卡住、反复尝试或放弃。它不是用来偷窥用户，而是找交互问题。录制前要考虑隐私遮罩、敏感字段、保存时间和用户告知。

PostHog、OpenPanel、rrweb、highlight.io 这类工具可以提供 session replay 或相关能力。[rrweb](https://github.com/rrweb-io/rrweb) 是 Web session replay 的开源基础项目，适合理解录制和回放机制。[highlight.io](https://github.com/highlight/highlight) 同时覆盖 session replay、错误监控和日志方向。

[Formbricks](https://github.com/formbricks/formbricks) 是开源 survey 和用户反馈平台，适合做 NPS、产品反馈、退出原因和用户访谈招募。[LimeSurvey](https://github.com/LimeSurvey/LimeSurvey) 更偏传统问卷系统。

Hotjar、FullStory、LogRocket、Maze、UserTesting、Typeform、SurveyMonkey 这类商业体验分析和调查平台可以作为能力对照：它们通常提供热图、录屏、表单分析、问卷、用户测试和团队协作。这里不提供商业链接；一人公司要避免收集过多隐私数据。

## 17.8 仓库、转换和轻量数据栈

一人公司不一定需要数据仓库，但需要知道数据在哪里。支付在一个平台，邮件在一个平台，产品事件在另一个平台，客服又在一个平台时，很容易看不到完整用户旅程。

[DuckDB](https://duckdb.org/) 适合本地分析、CSV/Parquet 查询和轻量报表。[MotherDuck](https://motherduck.com/) 是商业托管能力对照，强调 DuckDB 云端协作和管理；这里不提供链接。

[dbt Core](https://docs.getdbt.com/docs/core/about-core-setup) 适合把 SQL 转换、模型、测试和文档组织起来。只有当你已经有稳定数据源和固定报表时，再考虑 dbt；太早引入会变成维护负担。

[Meltano](https://github.com/meltano/meltano) 和 [Airbyte](https://github.com/airbytehq/airbyte) 适合数据抽取和同步。[Dagster](https://github.com/dagster-io/dagster) 和 [Prefect](https://github.com/PrefectHQ/prefect) 适合更复杂的数据任务编排。

BigQuery、Snowflake、Redshift、Databricks、MotherDuck、Fivetran、Airbyte Cloud、Stitch 这类商业仓库和数据集成平台可以作为能力对照：它们通常提供托管计算、连接器、调度、权限、伸缩和企业数据治理。这里不提供商业链接；小项目可以先从数据库查询、CSV 导出和 Metabase 开始。

## 17.9 一人公司的分析仪表盘

第一版 dashboard 可以只有这些：

- 访问量、来源、转化页面。
- 注册数、激活数、核心动作完成数。
- 试用、付费、退款、取消订阅。
- 每周活跃用户和留存。
- 支付失败、邮件失败、后台任务失败。
- 客服请求数量和主要原因。
- 内容页面带来的注册或收入。
- 实验或功能开关的核心指标。

如果一个指标看了以后不会改变行动，就先不要放进 dashboard。对一人公司来说，dashboard 的价值是让下一步更清楚，而不是证明自己“数据驱动”。

## 17.10 选择顺序

内容和落地页阶段，先接轻量 Web analytics，记录来源、页面和转化。MVP 阶段，加上少量产品事件，知道用户是否完成核心动作。开始收费后，把支付、订阅、退款和客服数据纳入同一张运营表。用户量和功能变多后，再考虑 product analytics、实验、BI、数据管道和仓库。

不要让分析工具替你定义产品问题。先写问题，再选事件，再看数据，最后决定要不要改产品。
