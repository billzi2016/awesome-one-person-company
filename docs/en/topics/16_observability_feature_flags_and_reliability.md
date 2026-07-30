# 16. Observability, Feature Flags, and Reliability

The greatest fear for a one-person company is that users are already affected while the owner does not know. Observability should answer whether the service is alive, where it slowed down, which release introduced an error, which customers are affected, and whether a problematic feature can be disabled.

## 16.1 Define What to Observe

[OpenTelemetry](https://opentelemetry.io/docs/what-is-opentelemetry/) is a vendor-neutral framework for generating, exporting, and collecting traces, metrics, and logs. It can reduce rewrites when changing observability platforms.

[Prometheus](https://prometheus.io/docs/introduction/overview/) stores time-series metrics and supports labels and alerting. At minimum track request volume, error rate, latency, queue length, database connections, failed jobs, and failed payment webhooks.

[Grafana](https://prometheus.io/docs/visualization/grafana/) turns metrics and logs into dashboards for release checks and incident investigation. Prometheus collects metrics; Grafana displays and explores them.

[Grafana Loki](https://grafana.com/docs/loki/latest/get-started/overview/) aggregates logs by labels rather than indexing every line. Small projects can start with platform logs and add Loki when volume, service count, or investigation needs grow.

Datadog, New Relic, Grafana Cloud, Honeycomb, Elastic Cloud, and Splunk Observability may be compared by capability but are not linked. Hosted platforms reduce operations while increasing cost and dependency.

## 16.2 Error Tracking and Crash Diagnosis

[Sentry self-hosted](https://develop.sentry.dev/self-hosted/) aggregates errors, stack traces, releases, and issues. The key questions are which version failed, how many users were affected, and whether a new release fixed it.

[GlitchTip](https://gitlab.com/glitchtip/glitchtip) is an open-source Sentry-compatible error tracker for self-hosting and constrained budgets.

[Bugsink](https://github.com/bugsink/bugsink) is a lightweight error-tracking option for small projects that need production exceptions without a full observability stack.

Sentry, Bugsnag, Rollbar, Airbrake, and Raygun may be compared by capability but are not linked. Connect one error tracker before users have to send screenshots.

## 16.3 Logs: Less Noise, More Context

[OpenTelemetry Logs](https://opentelemetry.io/docs/specs/otel/logs/) explains the relationship between logs, traces, and metrics. Useful logs include request ID, user or tenant ID, environment, version, task ID, and error context, without secrets or sensitive data.

[Loki LogQL](https://grafana.com/docs/loki/latest/query/log_queries/) queries structured or semi-structured logs. Give payment failures, mail failures, queue retries, denied permissions, and third-party timeouts stable fields.

[Vector](https://github.com/vectordotdev/vector) collects, transforms, and sends logs and metrics. [Fluent Bit](https://github.com/fluent/fluent-bit) is a lightweight collector common in containers and Kubernetes. [Promtail](https://grafana.com/docs/loki/latest/send-data/promtail/) sends logs to Loki; new projects may also evaluate Grafana Alloy.

Logtail/Better Stack, Papertrail, Loggly, Axiom, Mezmo, and Coralogix may be compared by capability but are not linked. Control fields and retention so sensitive data does not remain in logs unnecessarily.

## 16.4 Metrics, Alerts, and Status Pages

[Alertmanager](https://prometheus.io/docs/alerting/latest/configuration/) deduplicates, groups, silences, and routes Prometheus alerts. Alerts should request human action rather than create constant noise.

[Uptime Kuma](https://github.com/louislam/uptime-kuma) provides self-hosted uptime monitoring and status pages for HTTP, TCP, DNS, ping, and Docker services. An external availability check should exist from the first production day.

[Healthchecks](https://github.com/healthchecks/healthchecks) monitors cron, scheduled jobs, and background tasks. Many incidents are failed billing sync, email, backup, or import jobs rather than a down website.

[Prometheus Blackbox Exporter](https://github.com/prometheus/blackbox_exporter) probes HTTP, HTTPS, DNS, TCP, and ICMP from outside the service, covering “the process is alive but users cannot reach it.”

UptimeRobot, Pingdom, Better Stack, Statuspage, Instatus, Hyperping, and Cronitor may be compared by capability but are not linked. A hosted uptime check is better than none if self-hosting is undesirable.

## 16.5 Traces and Performance Investigation

[Jaeger](https://www.jaegertracing.io/) provides distributed tracing. A monolith may not need it initially, but multiple services, queues, third-party APIs, payment callbacks, and background jobs make request-path visibility valuable.

[Tempo](https://grafana.com/oss/tempo/) is Grafana's tracing backend and can work with Grafana, Prometheus, and Loki. Add a complete open-source stack only when investigation needs justify its operations.

[Pyroscope](https://github.com/grafana/pyroscope) and [Parca](https://github.com/parca-dev/parca) provide continuous profiling for CPU, memory, and performance hotspots. They suit services with meaningful load or cost pressure.

Honeycomb, Datadog APM, New Relic APM, Grafana Cloud Traces, and Elastic APM may be compared by capability but are not linked.

## 16.6 Feature Flags and Gradual Rollouts

[OpenFeature](https://openfeature.dev/docs/reference/intro/) is a vendor-neutral feature-flag API. Flags can hide unfinished work, enable features by customer, roll out gradually, or provide an emergency kill switch, not only run A/B tests.

[Unleash](https://github.com/Unleash/unleash) is an open-source feature-management platform for self-hosting. [GrowthBook](https://github.com/growthbook/growthbook) combines flags and experiment analysis. [Flagsmith](https://github.com/Flagsmith/flagsmith) offers open-source and hosted options for environment and audience control.

[Flipt](https://github.com/flipt-io/flipt) is a lightweight self-hosted feature-flag and decision service. [ConfigCat OpenFeature provider](https://openfeature.dev/ecosystem?instant_search%5BrefinementList%5D%5Btype%5D%5B0%5D=Provider) represents providers that connect OpenFeature to backends.

LaunchDarkly, Statsig, Split, ConfigCat, DevCycle, and Eppo may be compared by capability but are not linked. Solo developers should start with simple flags rather than platformizing every configuration.

## 16.7 Incident Records and Reliability Habits

[Google SRE Book](https://sre.google/sre-book/table-of-contents/) explains reliability, error budgets, and incident reviews. Small projects need not copy large-company SRE, but should record what happened, who was affected, how it was restored, and how recurrence will be prevented.

[The Twelve-Factor App](https://12factor.net/) provides principles for configuration, logs, dependencies, processes, and environments. [Incident.io Guide](https://incident.io/guide) and the [Atlassian Incident Management guide](https://www.atlassian.com/incident-management) provide process references; keep the process smaller than the team.

PagerDuty, Opsgenie, Incident.io, Rootly, FireHydrant, and Blameless may be compared by capability but are not linked. A one-person company first needs simple incident records it can actually execute.

## 16.8 Recommended Combinations for a One-Person Company

Start with Uptime Kuma for external availability, platform logs, Sentry or a self-hosted alternative for errors, daily database backups, and Healthchecks for critical cron jobs.

With multiple services, consider Prometheus + Grafana + Loki: Prometheus for metrics, Grafana for dashboards, Loki for logs, and Alertmanager for alerts. At enterprise or high-availability scale, consider OpenTelemetry plus Grafana/Prometheus/Loki/Tempo or a hosted observability platform. Control cost, retention, sampling, redaction, and alert noise.

Start feature flags in code or with a simple open-source tool. Add OpenFeature or a dedicated platform when controls by customer, plan, region, rollout percentage, or experiment group become necessary.

## 16.9 Pre-Launch Checks

- The homepage, login, payment, core API, and background jobs have health checks or error records.
- Production exposes the current version and deployment time.
- Critical errors notify someone who can respond.
- Payment, email, import, and backup jobs alert on failure.
- Logs contain no tokens, passwords, payment secrets, or private data.
- Every alert explains the response.
- Database backups can be restored.
- New features can be disabled or rolled back without emergency code changes.

Good observability is not the number of dashboards. It is knowing the impact, investigation direction, and temporary mitigation within minutes of a failure.
