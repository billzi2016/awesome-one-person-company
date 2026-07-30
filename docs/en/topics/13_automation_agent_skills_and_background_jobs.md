# 13. Automation, Agent Skills, and Background Jobs

A one-person company is easily consumed by repeated small tasks: syncing customers, handling webhooks, sending email,
generating reports, importing and exporting, organizing content, and triggering AI jobs. Automation saves time but can hide
process logic in many places. Keep repository-owned automation in the repository; platform-owned flows need versions, logs,
retries, and permission boundaries.

## 13.1 Agent Skills and Tool-Based Workflows

Agent Skills package a fixed method for an AI agent to use when writing specifications, reviewing content, handling citations,
generating reports, or performing engineering tasks. Instructions, scripts, and resources must remain reviewable; a skill is
not a substitute for governance.

- [Open Agent Skills specification](https://openagentskills.dev/docs/specification): Defines a portable Agent Skill file format. Keep each skill narrow; do not let one skill combine writing, publishing, deletion, and external operations.

- [Build with Agent Skills](https://modelcontextprotocol.io/docs/develop/build-with-agent-skills): MCP guidance for using Skills to build MCP servers, including server design, tool patterns, authentication, and packaging. Skills should support discovery rather than bypass specifications.

- [Agent Skills](https://learn.microsoft.com/en-us/agent-framework/agents/skills): Describes portable packages of instructions, scripts, and resources loaded on demand. It helps reduce context use and encapsulate recurring reviews and domain rules.

- [Model Context Protocol](https://modelcontextprotocol.io/): Connects agents with tools and data sources such as databases, files, browsers, internal APIs, and business systems. Define permissions, inputs, outputs, and dangerous operations.

- [MCP specification](https://spec.modelcontextprotocol.io/): Reference for implementing and reviewing MCP servers, including resources, tools, prompts, and transports. Handle errors, permissions, and data exposure explicitly.

- [AGENTS.md pattern](https://agents.md/): A repository-level convention for coding-agent instructions covering builds, tests, commits, style, and security. It complements rather than replaces project specifications.

Agent platforms may be compared by capability but are not linked: OpenAI Workspace Agents, Claude Code skills, GitHub Copilot
agents, Zapier Agents, and Relevance AI.

## 13.2 Internal Automation and Low-Code Flows

Internal automation turns recurring work such as onboarding, invoice reminders, data sync, reports, and support routing into
repeatable tasks. Record credentials, triggers, failures, and versions; avoid hiding critical logic in a visual editor.

- [n8n](https://github.com/n8n-io/n8n): Open-source workflows connecting APIs, databases, mail, forms, and third parties. Suitable for operations, low-frequency integrations, and prototypes, not opaque core business logic.

- [Activepieces](https://www.activepieces.com/docs/overview/welcome): Open-source automation using pieces to connect applications and support AI-related flows. Review piece permissions, logs, and versions.

- [Windmill](https://www.windmill.dev/): Scripts, flows, apps, and workers in TypeScript, Python, Bash, and other languages, with Git synchronization. It is stronger than cron and requires worker, resource, and permission maintenance.

- [Windmill Workflows as Code](https://www.windmill.dev/docs/core_concepts/workflows_as_code): Code workflows with checkpoints, parallelism, and retries. Define task inputs, outputs, and recovery.

- [Node-RED](https://nodered.org/): Low-code flows for IoT, automation, HTTP, and messaging. Visual convenience needs version and test management as flows grow.

- [Huginn](https://github.com/huginn/huginn): Open-source agents for monitoring pages, RSS, events, and notifications. It suits personal automation and information collection rather than general SaaS jobs.

Automation platforms may be compared by capability but are not linked: Zapier, Make, Pipedream, Workato, Tray.io, and IFTTT.

## 13.3 Queues, Workers, and Background Jobs

Background jobs handle email, external APIs, files, images, CRM sync, and AI work that should not block a user request. The
key questions are how failures recover, whether retries are safe, and where task logs live. Every task should be safely
retryable or explicitly non-retryable.

- [Celery](https://docs.celeryq.dev/): A common Python distributed task queue for Django, Flask, and FastAPI, including asynchronous and scheduled jobs. It is capable but configuration-heavy.

- [RQ](https://python-rq.org/): A lightweight Redis-backed Python task queue for email, exports, and simple jobs. It is easier than Celery for early projects.

- [Dramatiq](https://dramatiq.io/): A Python background-task library with retries and middleware. It suits projects wanting more structure than RQ without a full workflow platform.

- [Huey](https://huey.readthedocs.io/): A lightweight Python task queue for background jobs, periodic tasks, and retries. It suits small applications.

- [BullMQ](https://docs.bullmq.io/): A Node.js Redis-backed queue for retries, delayed jobs, priorities, rate limits, and workers. It suits TypeScript and Node backends.

- [Graphile Worker](https://worker.graphile.org/): PostgreSQL-backed job queue for applications already centered on PostgreSQL. It keeps jobs near transactional data but requires careful database operations.

- [Solid Queue](https://github.com/rails/solid_queue): A database-backed Rails job backend. It suits Rails applications wanting fewer external services.

- [Sidekiq](https://sidekiq.org/): A Redis-backed Ruby background-job system. It suits Rails and Ruby projects with substantial asynchronous work.

- [GoodJob](https://github.com/bensheldon/good_job): A PostgreSQL-backed Active Job backend for Rails. It suits smaller Rails deployments wanting database-backed jobs.

- [Oban](https://hexdocs.pm/oban/): A PostgreSQL-backed Elixir job system for retries, scheduling, uniqueness, and reliable jobs. It suits Phoenix and Elixir applications.

- [Temporal](https://temporal.io/): Durable workflows with retries and state for long-running, failure-sensitive processes. It is heavier than an ordinary job queue.

- [Hatchet](https://github.com/hatchet-dev/hatchet): Open-source background jobs and workflows with retries, scheduling, and visibility. Confirm the need for a separate platform.
- [Trigger.dev](https://github.com/triggerdotdev/trigger.dev): Developer-oriented background tasks for long-running, scheduled, and AI work. It adds a runtime platform while improving visibility.

- [Prefect](https://www.prefect.io/): Workflow orchestration for Python and data tasks. It is suited to observable data workflows more than ordinary request jobs.

- [Dagster](https://docs.dagster.io/): Data-asset and pipeline orchestration. It suits data products, reports, and ETL; ordinary SaaS jobs may not need it.

Workflow platforms may be compared by capability but are not linked: Temporal Cloud, Prefect Cloud, Dagster+, Astronomer,
Kestra Enterprise, and Cloudflare Workflows.

## 13.4 Scheduled Jobs and Run Checks

Scheduled jobs fail through duplicates, missed runs, time zones, daylight saving time, overlapping long tasks, and silent
errors. Start with cron when appropriate, but add locks, logs, alerts, and a manual rerun path.

- [Cron](https://man7.org/linux/man-pages/man5/crontab.5.html): Traditional scheduler for simple server scripts. Add logs, locks, retries, and alerts in production.

- [systemd timers](https://www.freedesktop.org/software/systemd/man/latest/systemd.timer.html): System-managed scheduled services for Linux servers. They suit a single-server environment, not cluster scheduling.

- [Kubernetes CronJob](https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/): Creates Jobs on a schedule inside Kubernetes. Do not introduce Kubernetes only for scheduling.

- [GitHub Actions scheduled workflows](https://docs.github.com/en/actions/using-workflows/events-that-trigger-workflows#schedule): Cron-triggered workflows for repository maintenance, documentation, and low-frequency automation, not high-frequency reliable business work.

- [Healthchecks.io](https://github.com/healthchecks/healthchecks): Open-source heartbeat monitoring for scheduled jobs. It detects missed, late, or failed runs but does not execute tasks.

Scheduling platforms may be compared by capability but are not linked: Cronitor, Healthchecks.io hosted, GitHub Actions hosted
runners, Vercel Cron Jobs, and Cloudflare Cron Triggers.

## 13.5 Selection Order

Classify jobs as short queue tasks, long workflows, or low-frequency schedules. Python projects can start with RQ, Dramatiq,
or Celery; Node projects with BullMQ; Rails with Solid Queue, Sidekiq, or GoodJob. Consider Temporal, Hatchet, or Trigger.dev
only for durable long flows. Agent Skills and MCP can package fixed methods and tool calls, but permissions must be repository
rules.

