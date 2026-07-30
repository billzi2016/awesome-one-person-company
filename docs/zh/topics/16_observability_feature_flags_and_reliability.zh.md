# 16. 可观测性、功能开关与可靠性

一人公司最怕的是用户已经出问题了，自己还不知道。可观测性不是把所有日志都塞进一个平台，而是让你能回答几个问题：现在服务活着吗，哪里慢了，哪次发布引入了错误，哪个客户受影响，能不能先关掉有问题的功能。

## 16.1 先定义要看什么

[OpenTelemetry](https://opentelemetry.io/docs/what-is-opentelemetry/) 适合作为统一入口。它不是监控后台，而是一套生成、导出和采集 telemetry data 的框架，覆盖 traces、metrics 和 logs。对一人公司来说，它的价值是减少以后换监控平台时的重写成本。

[Prometheus](https://prometheus.io/docs/introduction/overview/) 适合指标和告警。它用 time series 存储指标，用 label 区分服务、环境、接口和状态。第一版不需要给所有东西都打指标，但至少应该有请求量、错误率、延迟、队列长度、数据库连接、任务失败、支付 webhook 失败这些信号。

[Grafana](https://prometheus.io/docs/visualization/grafana/) 适合把指标和日志做成 dashboard。它不是为了做漂亮大屏，而是让你在发布后能快速看到服务是否正常。Grafana + Prometheus 是一人公司很常见的开源组合：Prometheus 收指标，Grafana 看图和查问题。

[Grafana Loki](https://grafana.com/docs/loki/latest/get-started/overview/) 适合日志聚合。它更像“按标签组织日志”，而不是把日志全文全部索引。小项目如果日志量不大，可以先用平台日志；日志量、服务数量或排查需求上来后，再考虑 Loki。

Datadog、New Relic、Grafana Cloud、Honeycomb、Elastic Cloud、Splunk Observability 这类商业可观测平台可以作为能力对照：它们通常把指标、日志、追踪、告警、仪表盘、异常检测和团队协作放在一起，少运维但会增加费用和平台依赖。这里不提供商业链接。

## 16.2 错误追踪和崩溃定位

[Sentry self-hosted](https://develop.sentry.dev/self-hosted/) 适合需要错误聚合、堆栈、release 关联和 issue 跟踪的项目。对一人公司来说，最有用的是知道错误发生在哪个版本、影响多少用户、是否已经在新版本修复。

[GlitchTip](https://gitlab.com/glitchtip/glitchtip) 是 Sentry API 兼容方向的开源错误追踪工具，适合想自托管、预算有限、但又需要基础错误聚合的项目。

[Bugsink](https://github.com/bugsink/bugsink) 也是轻量错误追踪方向，适合不想引入复杂 observability 堆栈、但需要收集生产异常的小项目。

Sentry、Bugsnag、Rollbar、Airbrake、Raygun 这类商业错误追踪平台可以作为能力对照：它们通常提供多语言 SDK、release tracking、source map、告警、issue 集成、性能监控和团队工作流。这里不提供商业链接；早期项目可以先接一个错误追踪工具，不要等用户截图报错。

## 16.3 日志：少一点噪音，多一点上下文

[OpenTelemetry Logs](https://opentelemetry.io/docs/specs/otel/logs/) 适合理解日志和 traces、metrics 的关系。日志不是越多越好，真正有用的是带上 request id、user id 或 tenant id、环境、版本、任务 id 和错误上下文。

[Loki LogQL](https://grafana.com/docs/loki/latest/query/log_queries/) 适合查询结构化或半结构化日志。写日志时要考虑以后怎么查：支付失败、邮件发送失败、队列重试、权限拒绝、第三方 API 超时，都应该有稳定字段。

[Vector](https://github.com/vectordotdev/vector) 可以收集、转换和发送日志与指标。[Fluent Bit](https://github.com/fluent/fluent-bit) 适合轻量日志采集，常见于容器和 Kubernetes 环境。[Promtail](https://grafana.com/docs/loki/latest/send-data/promtail/) 适合把日志送到 Loki，但新项目也可以关注 Grafana Alloy 等更新路线。

Logtail/Better Stack、Papertrail、Loggly、Axiom、Mezmo、Coralogix 这类商业日志平台可以作为能力对照：它们通常提供日志搜索、保存策略、告警、团队权限、结构化字段和接入模板。这里不提供商业链接；一人公司要先控制日志字段和保存周期，避免把敏感数据长期留在日志里。

## 16.4 指标、告警和状态页

[Alertmanager](https://prometheus.io/docs/alerting/latest/configuration/) 负责处理 Prometheus 发来的告警，包括去重、分组、静默和路由。告警的目标不是把手机炸掉，而是只在需要人处理时提醒。

[Uptime Kuma](https://github.com/louislam/uptime-kuma) 适合自托管 uptime 监控和状态页。它能监控 HTTP、TCP、DNS、Ping、Docker 容器等，并支持多种通知方式。小项目第一天上线就应该有一个外部可用性检查。

[Healthchecks](https://github.com/healthchecks/healthchecks) 适合监控 cron、定时任务和后台任务。很多一人公司故障不是网站挂了，而是账单同步、邮件发送、备份、数据导入这类后台任务停了。

[Prometheus Blackbox Exporter](https://github.com/prometheus/blackbox_exporter) 适合从外部探测 HTTP、HTTPS、DNS、TCP 和 ICMP。它能补上“服务进程还活着，但用户访问失败”的盲区。

UptimeRobot、Pingdom、Better Stack、Statuspage、Instatus、Hyperping、Cronitor 这类商业监控和状态页平台可以作为能力对照：它们通常提供全球探测点、短信/电话告警、公开状态页、维护窗口和事故通知。这里不提供商业链接；如果你不想自托管监控，选一个托管 uptime 检查通常比没有强。

## 16.5 Traces 和性能排查

[Jaeger](https://www.jaegertracing.io/) 适合分布式追踪。单体应用一开始未必需要完整 tracing，但只要出现多个服务、队列、第三方 API、支付回调和后台任务，就会需要知道一次请求到底卡在哪里。

[Tempo](https://grafana.com/oss/tempo/) 是 Grafana 生态里的 tracing 后端，适合和 Grafana、Prometheus、Loki 一起使用。Grafana + Prometheus + Loki + Tempo 是完整开源观测组合，但一人公司不要为了“全家桶”增加运维负担；只有排查需求明显时再上。

[Pyroscope](https://github.com/grafana/pyroscope) 适合持续 profiling，用来找 CPU、内存或性能热点。[Parca](https://github.com/parca-dev/parca) 也是 continuous profiling 方向。它们更适合服务已经有一定负载或成本压力后再引入。

Honeycomb、Datadog APM、New Relic APM、Grafana Cloud Traces、Elastic APM 这类商业 APM 平台可以作为能力对照：它们通常提供 traces、service map、性能分析、错误关联、采样控制和团队协作。这里不提供商业链接。

## 16.6 功能开关和灰度发布

[OpenFeature](https://openfeature.dev/docs/reference/intro/) 是 vendor-agnostic 的 feature flag API。它适合避免把代码直接绑死在某个功能开关平台上。功能开关不是只用来 A/B 测试；它也可以隐藏未完成功能、分批开放、按客户启用、故障时快速降级。

[Unleash](https://github.com/Unleash/unleash) 是开源 feature management 平台，适合需要自托管 feature flag 的项目。[GrowthBook](https://github.com/growthbook/growthbook) 同时覆盖 feature flag 和实验分析，适合产品实验比较多的项目。[Flagsmith](https://github.com/Flagsmith/flagsmith) 提供开源和托管版本，适合按环境和用户群控制功能。

[Flipt](https://github.com/flipt-io/flipt) 是轻量 feature flag 和 authorization-ish 决策服务方向，适合想用 GitOps 或自托管方式管理开关的团队。[ConfigCat OpenFeature provider](https://openfeature.dev/ecosystem?instant_search%5BrefinementList%5D%5Btype%5D%5B0%5D=Provider) 这类生态 provider 可以让 OpenFeature 接不同后端。

LaunchDarkly、Statsig、Split、ConfigCat、DevCycle、Eppo 这类商业功能开关和实验平台可以作为能力对照：它们通常提供规则引擎、实验、审计、SDK、环境隔离、渐进发布和团队权限。这里不提供商业链接；如果只是一个人开发，先用简单开关，不要把所有配置都平台化。

## 16.7 事故记录和可靠性习惯

[Google SRE Book](https://sre.google/sre-book/table-of-contents/) 适合理解可靠性、错误预算和事故复盘。小项目不需要照搬大公司 SRE 流程，但应该有“发生了什么、影响谁、怎么恢复、怎么防止再发生”的记录。

[The Twelve-Factor App](https://12factor.net/) 对配置、日志、依赖、进程和环境有清晰原则，适合作为部署和运行习惯参考。它不是新框架，但对避免本地和生产环境混乱很有帮助。

[Incident.io Guide](https://incident.io/guide) 和 [Atlassian Incident Management guide](https://www.atlassian.com/incident-management) 可以作为事故流程参考。它们来自商业公司，但这里作为流程读物使用；真正落地时，不要把流程写得比团队还大。

PagerDuty、Opsgenie、Incident.io、Rootly、FireHydrant、Blameless 这类商业事故管理平台可以作为能力对照：它们通常提供值班、升级、事故频道、时间线、复盘、服务目录和 SLA 报告。这里不提供商业链接；一人公司最先需要的是简单、真实、能执行的事故记录。

## 16.8 一人公司的推荐组合

最小组合可以这样开始：Uptime Kuma 做外部可用性检查，应用日志保留在部署平台，Sentry 或自托管替代方案收错误，数据库每天备份，关键 cron 用 Healthchecks 盯住。

如果产品已经有多个服务，可以升级到 Prometheus + Grafana + Loki：Prometheus 看指标，Grafana 看 dashboard，Loki 查日志，Alertmanager 做告警。这套组合适合愿意承担一点运维成本、但想保留数据控制权的项目。

如果已经进入企业客户或高可用阶段，再考虑 OpenTelemetry + Grafana/Prometheus/Loki/Tempo，或使用托管 observability 平台。这个阶段要关注成本、数据保存周期、采样策略、敏感字段脱敏和告警噪音。

功能开关建议先从代码内配置或简单开源工具开始；当你需要按客户、套餐、地区、灰度比例和实验分组控制功能时，再引入 OpenFeature 或专门平台。

## 16.9 上线前检查

- 首页、登录、支付、核心 API、后台任务都有健康检查或错误记录。
- 生产环境能看到当前版本号和部署时间。
- 关键错误会通知到能处理的人。
- 支付、邮件、导入、备份这类后台任务有失败告警。
- 日志里没有 token、密码、支付敏感信息和隐私数据。
- 每个告警都能说明该怎么处理。
- 数据库备份能恢复，不只是“看起来有备份”。
- 新功能可以关闭或回滚，不需要紧急改代码才能止血。

可观测性做得好，不是 dashboard 多，而是出问题时你能在十分钟内知道影响范围、定位方向和临时止损办法。
