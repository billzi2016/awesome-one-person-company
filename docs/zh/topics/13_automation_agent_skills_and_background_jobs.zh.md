# 13. 自动化、Agent Skills 与后台任务

一人公司最容易被重复小事拖住：同步客户数据、处理 webhook、发邮件、生成报告、跑导入导出、整理内容、触发 AI 任务。自动化能省时间，但也会把流程藏到很多地方。能写进仓库的自动化尽量写进仓库；必须放到平台里的流程，也要有版本、日志、失败重试和权限边界。

## 13.1 Agent Skills 和工具化工作流

Agent Skills 的价值，是把一套固定做法打包给 AI 代理使用。它适合让代理按同一套规则写规格、审查内容、处理引用、生成报告或执行某类工程任务。技能不是魔法，里面的指令、脚本和资源仍然要可审查；否则只是把口头提示换成了更隐蔽的文件。

- [Open Agent Skills specification](https://openagentskills.dev/docs/specification)：Open Agent Skills 定义可复用 Agent Skill 的文件格式。它适合把稳定工作流程、参考资料和脚本放进一个可移植目录。使用时要控制技能范围，不能让一个技能同时承担写作、发布、删除和外部操作。

- [Build with Agent Skills](https://modelcontextprotocol.io/docs/develop/build-with-agent-skills)：这份 MCP 文档说明如何用 Agent Skills 指导 AI 编码助手构建 MCP server。它适合把 server 设计、工具模式、认证和打包流程拆成可复用技能。采用时要注意技能应该帮助代理做正确发现，而不是绕过规格阶段。

- [Agent Skills](https://learn.microsoft.com/en-us/agent-framework/agents/skills)：这份文档把 Skills 描述为包含指令、脚本和资源的可移植包，并强调按需加载。它适合理解技能如何降低上下文占用。对一人项目来说，技能最适合封装重复审查流程和特定领域规范。

- [Model Context Protocol](https://modelcontextprotocol.io/)：MCP 定义代理和工具、数据源之间的连接方式。它适合把数据库、文件、浏览器、内部 API 和业务系统交给代理调用。接入前必须写清工具权限、输入输出和危险操作边界。

- [MCP specification](https://spec.modelcontextprotocol.io/)：MCP 规格适合实现或审查 MCP server 时使用。它能帮助你理解 resources、tools、prompts、transport 等概念。不要只看示例 server，真正上线前要按规格处理错误、权限和数据暴露。

- [AGENTS.md pattern](https://agents.md/)：AGENTS.md 是给 coding agent 的仓库级指令约定。它适合把构建、测试、提交、风格和安全规则写在仓库里。它不替代项目规格，适合做执行规则入口。

商业或托管 Agent 平台可作为对照，但不提供商业链接。OpenAI Workspace Agents 偏团队内部 agent 和 API 触发；Claude Code skills 偏本地技能和编码流程；GitHub Copilot agents 偏 GitHub 工作流和代码任务；Zapier Agents 偏应用自动化和非代码流程；Relevance AI 偏业务 agent 编排和团队自动化。

## 13.2 内部自动化和低代码流程

内部自动化适合把“每天都要手动做”的流程变成可重复任务，比如新客户开通、发票提醒、数据同步、报告生成和客服分流。低代码平台能让流程更快上线，但也更容易让关键逻辑散落在 UI 里。一人项目要把凭据、触发条件、失败处理和流程版本写清楚。

- [n8n](https://github.com/n8n-io/n8n)：n8n 是开源工作流自动化工具，适合连接 API、数据库、邮件、表单和第三方服务。它适合内部运营、低频集成和原型自动化。核心业务规则不要完全藏在 n8n 节点里，否则测试和审查会变难。

- [Activepieces](https://www.activepieces.com/docs/overview/welcome)：Activepieces 是开源自动化平台，使用 pieces 连接不同应用，也支持 AI 相关流程。它适合非技术和技术用户共同维护自动化。采用时要关注每个 piece 的权限、运行日志和版本管理。

- [Windmill](https://www.windmill.dev/)：Windmill 支持脚本、flow、应用和 worker，适合把内部自动化写成 TypeScript、Python、Bash 等代码。它适合希望自动化仍然能 Git 同步和代码审查的人。它比简单 cron 更强，也需要维护 worker、资源和权限。

- [Windmill Workflows as Code](https://www.windmill.dev/docs/core_concepts/workflows_as_code)：这份文档说明 Windmill 如何用代码表达 workflow、checkpoint、并行和重试。它适合把复杂流程写成可审查代码。使用时要把每个任务的输入输出和失败恢复写清楚。

- [Node-RED](https://nodered.org/)：Node-RED 是低代码流程工具，常用于 IoT、自动化和 API 连接。它适合快速把事件、设备、HTTP 和消息队列串起来。它的流程可视化很方便，但大型业务流程需要额外管理版本和测试。

- [Huginn](https://github.com/huginn/huginn)：Huginn 是开源 agent 自动化系统，适合监控网页、RSS、事件和通知。它适合个人自动化和信息收集。它不是现代 SaaS 工作流平台，适合特定自动化场景而不是通用后台任务。

商业自动化平台可作为对照，但不提供商业链接。Zapier 偏大量 SaaS 连接和非技术用户自动化；Make 偏可视化复杂流程；Pipedream 偏开发者脚本和事件触发；Workato 偏企业集成和治理；Tray.io 偏大型集成流程；IFTTT 偏个人级简单自动化。

## 13.3 队列、worker 和后台任务

后台任务适合处理不应该堵住用户请求的工作：发邮件、调用外部 API、生成文件、处理图片、同步 CRM、跑 AI 任务。队列最重要的不是“能异步”，而是失败后怎么办、重复执行会不会出错、任务日志在哪里。每个任务都应该能安全重试，或者明确不能重试。

- [Celery](https://docs.celeryq.dev/)：Celery 是 Python 生态常用分布式任务队列，适合 Django、Flask、FastAPI 项目处理异步任务和定时任务。它功能完整，适合复杂队列需求。它配置项多，早期项目要避免过度复杂。

- [RQ](https://python-rq.org/)：RQ 是基于 Redis 的 Python 任务队列，适合简单后台任务。它比 Celery 更轻，适合一人项目先跑邮件、导出和轻量异步处理。限制是高级路由、调度和复杂工作流能力较少。

- [Dramatiq](https://dramatiq.io/)：Dramatiq 是 Python 分布式任务队列，强调简单和合理默认值。它适合 SaaS 常见后台任务。采用前要确认 broker、重试策略和监控方式是否匹配项目。

- [Huey](https://huey.readthedocs.io/)：Huey 是轻量 Python 任务队列，支持定时任务和结果存储。它适合小项目、脚本和简单异步工作。任务规模和可靠性要求上来后，要评估是否迁移到更完整方案。

- [BullMQ](https://docs.bullmq.io/)：BullMQ 是 Node.js 生态的 Redis 队列，适合 TypeScript/Node 项目的后台任务、重试、延迟任务和 job 状态。它适合发邮件、文件处理、webhook 后处理和 AI 调用。Redis 稳定性和任务幂等要一起设计。

- [Sidekiq](https://sidekiq.org/)：Sidekiq 是 Ruby 生态常用后台任务系统，适合 Rails 项目处理异步任务。它适合邮件、导入导出、第三方 API 和定时任务。商业功能边界要看清，开源版和付费版能力不同。

- [Oban](https://getoban.pro/)：Oban 是 Elixir 生态的后台 job 系统，使用 PostgreSQL 存储任务。它适合 Phoenix/Elixir 项目。它把任务放在数据库里，对一些项目来说能减少 Redis 依赖，但也要管理数据库负载。

- [Resque](https://github.com/resque/resque)：Resque 是 Ruby 生态老牌后台任务库。它适合已有 Resque 项目或需要简单队列的人。新 Rails 项目通常也会比较 Sidekiq、GoodJob、Solid Queue 等方案。

- [Solid Queue](https://github.com/rails/solid_queue)：Solid Queue 是 Rails 生态的数据库后台任务队列。它适合想少引入 Redis、直接用数据库管理任务的 Rails 项目。使用时要注意任务量对主库的压力。

商业任务队列和工作流平台可作为对照，但不提供商业链接。Trigger.dev 偏开发者后台任务和可观测性；Inngest 偏事件驱动函数和 serverless 工作流；QStash 偏 HTTP 消息队列和延迟任务；Zeplo 偏 API 请求队列和重试；Cloudflare Queues 偏边缘生态里的消息队列。

## 13.4 长任务、工作流和可靠执行

有些流程不是单个 job，而是一串可能持续很久的步骤：支付后开通、发送邮件、等待外部回调、生成报告、人工审核、失败补偿。普通队列可以跑任务，但很难表达流程状态。工作流引擎适合把这些步骤、重试、等待和补偿写清楚。

- [Temporal](https://docs.temporal.io/)：Temporal 是开源可靠执行平台，适合长任务、重试、等待、补偿和跨服务流程。它适合支付后处理、客户 onboarding、导入导出和关键业务流程。它比普通队列重，只有当任务不能丢、流程状态必须可恢复时才值得引入。

- [Hatchet](https://github.com/hatchet-dev/hatchet)：Hatchet 是开源后台任务和工作流平台，适合重试、调度、并发控制和可观测任务。它适合现代 Web 项目处理异步任务。采用前要确认它和现有队列、部署平台是否重复。

- [Trigger.dev](https://github.com/triggerdotdev/trigger.dev)：Trigger.dev 是开源后台任务平台，适合 TypeScript 项目、AI 任务、webhook 后处理和定时任务。它适合想要比普通队列更好调试体验的人。它会引入新的任务平台，核心流程要可审查。

- [Inngest](https://www.inngest.com/)：Inngest 是事件驱动后台函数和工作流平台。它适合把产品事件转为异步任务、延迟执行和多步骤流程。采用时要先定义事件名称和幂等规则。

- [Kestra](https://kestra.io/docs)：Kestra 是开源编排平台，用声明式方式管理 workflow、调度和数据流程。它适合数据管道、基础设施任务和业务流程编排。它比普通应用内队列重，适合流程数量多、需要 UI 和审计的场景。

- [Apache Airflow](https://airflow.apache.org/docs/apache-airflow/stable/authoring-and-scheduling/index.html)：Airflow 适合数据 pipeline、定时 DAG 和批处理流程。它适合数据工程任务，不是普通 Web 后台 job 的首选。用它跑业务关键路径前，要理解调度延迟、DAG 维护和运维成本。

- [Prefect schedules](https://docs.prefect.io/v3/concepts/schedules)：Prefect 支持 cron、interval 和 RRule 等调度方式。它适合数据任务、自动化流程和可观察的 batch job。采用时要区分数据工作流和产品请求链路。

- [Dagster](https://docs.dagster.io/)：Dagster 偏数据资产、数据管道和可观测数据工作流。它适合数据产品、报表和 ETL。普通 SaaS 后台任务不一定需要它。

商业工作流和编排平台可作为对照，但不提供商业链接。Temporal Cloud 偏托管可靠工作流；Prefect Cloud 偏数据流调度和监控；Dagster+ 偏数据资产和数据平台；Astronomer 偏托管 Airflow；Kestra Enterprise 偏企业工作流治理；Cloudflare Workflows 偏边缘生态里的持久流程。

## 13.5 定时任务和运行检查

定时任务看起来简单，实际很容易出事故：重复跑、漏跑、跨时区、夏令时、长任务重叠、失败无人知道。早期可以用 cron，但上线后至少要有锁、日志、失败告警和人工重跑方式。

- [Cron](https://man7.org/linux/man-pages/man5/crontab.5.html)：cron 是传统定时任务工具，适合简单服务器脚本。它适合每天同步、清理和生成报告。它没有天然分布式锁、重试和可视化，生产任务要补日志和告警。

- [systemd timers](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html)：systemd timers 可以替代部分 cron，用 systemd 管理定时服务。它适合 Linux 服务器上的系统级定时任务。它更适合单机或明确服务器环境，不是跨集群调度平台。

- [Kubernetes CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/)：Kubernetes CronJob 在集群里按时间创建 Job。它适合已经运行 Kubernetes 的项目。没有 Kubernetes 时不要为了定时任务单独引入它。

- [GitHub Actions scheduled workflows](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows#schedule)：GitHub Actions 可以按 cron 触发 workflow。它适合仓库维护、文档构建、轻量检查和低频自动化。它不适合高频、低延迟或强可靠的业务任务。

- [Healthchecks.io](https://github.com/healthchecks/healthchecks)：Healthchecks 是开源 cron job 监控工具，适合检查定时任务是否按时运行。它适合发现任务没跑、超时或失败。它不执行任务，只监控任务心跳。

商业调度和 cron 监控平台可作为对照，但不提供商业链接。Cronitor 偏 cron 监控和告警；Healthchecks.io hosted 偏托管心跳监控；GitHub Actions hosted runners 偏仓库自动化；Vercel Cron Jobs 偏前端项目定时触发；Cloudflare Cron Triggers 偏边缘定时任务。

## 13.6 选择顺序

先把后台任务分成三类：短任务用队列，长流程用工作流，低频重复事项用调度器。Python 项目可以先从 RQ、Dramatiq 或 Celery 选一个；Node 项目可以先看 BullMQ；Rails 项目看 Solid Queue、Sidekiq 或 GoodJob；复杂长流程再考虑 Temporal、Hatchet 或 Trigger.dev。Agent Skills 和 MCP 适合把固定工作方法和工具调用封装起来，但权限边界必须写进仓库规则。
