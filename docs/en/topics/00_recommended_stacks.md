# 00. Recommended Stacks

Recommended stacks appear in Chapter 0 so readers can see executable paths first and then enter the later specialized topics as needed. These are not the only answers, but starting points for choosing a stack as a one-person company: get the business running first, then decide which modules need to become heavier, more stable, or more controllable.

Every stack follows the same logic: what projects it suits, what work it eliminates, its main limitations, and when to replace it. Commercial platforms are listed by name and characteristics only, without commercial links.

## 00.1 Vue + Django: Dependable SaaS and Business Backends

Vue + Django suits admin systems, B2B SaaS, data entry, approvals, reports, customer portals, internal tools, and business management systems. Vue handles frontend interaction and admin interfaces, while Django handles authentication, permissions, the ORM, administration, APIs, and business logic. It is clear, mature, and well documented, making it suitable for long-term maintenance by a one-person company.

This combination removes much foundational work. Django Admin can initially serve as the internal administration backend, Django ORM can quickly establish data models, Django REST Framework or Ninja can provide APIs, and Vue, Nuxt, Element Plus, Naive UI, or Ant Design Vue can provide the management interface.

The limitation is that separating frontend and backend adds another API to maintain, and permissions and serialization must be designed carefully. For a simple content site or very lightweight tool, Vue + Django may be too heavy. If the product later needs complex enterprise permissions, auditing, queues, and reporting, it becomes more stable.

Alternatives: replace the frontend with Nuxt or React; replace the backend with FastAPI; prefer PostgreSQL for the database; start with Django's built-in accounts for identity and later compare hosted identity platforms such as Clerk, Auth0, and WorkOS by name.

## 00.2 Spring Boot + Vue: Enterprise Systems and the Java Ecosystem

Spring Boot + Vue suits enterprise internal systems, administration backends with complex permissions, B2B products, government or industry customers, workflow approvals, reports, and projects that need the Java ecosystem. It is heavier than Django, but it offers mature paths for enterprise development, permissions, auditing, integrations, and long-term maintenance.

This combination can build on mature components such as RuoYi-style administration systems, Spring Security, MyBatis-Plus, Sa-Token, and Vue admin templates. When working alone, do not import an entire enterprise architecture. Keep only users, roles, menus, permissions, auditing, dictionaries, files, tasks, and core business modules at first.

The limitations are plentiful boilerplate and configuration, slow startup, and the risk that excessive layering turns a small project into a large-company project. Prefer it only when the customer, industry, or team background clearly favors Java.

Alternatives: use Kotlin + Spring on the backend or React on the frontend; begin with lightweight RBAC and add organizations, auditing, and SSO only when enterprise customers appear.

## 00.3 Next.js + Hosted Identity: Content-Driven SaaS and Developer Tools

Next.js + a hosted identity platform suits landing pages, documentation, blogs, developer tools, dashboards, subscription products, AI tools, and content-driven SaaS. Next.js can keep content, pages, API routes, and the frontend experience in one project, which is useful for launching quickly.

This combination removes the split between a content site and a product site. The home page, documentation, pricing page, authenticated dashboard, simple APIs, and webhook endpoints can initially live in one project. Identity platforms can be compared by name: Clerk, Auth0, WorkOS, Firebase Auth, and Supabase Auth. Names only; no commercial links.

The limitation is that as business logic grows, the backend can become crowded into the frontend project. Set boundaries early for payments, queues, long-running tasks, permissions, database migrations, and administration, or the project will become difficult to maintain.

Alternatives: use PostgreSQL + Prisma or Drizzle for the database; compare Trigger.dev, Inngest, and Temporal by name for background jobs; compare Vercel, Netlify, Render, and Fly.io by name for deployment, or self-host.

## 00.4 BaaS-First: Fastest Prototypes and Low-Code Administration

BaaS-first suits validation, MVPs, internal tools, community products, lightweight SaaS, mobile app backends, and projects whose data model is not yet stable. Solutions such as Supabase, Appwrite, PocketBase, Nhost, Firebase, and Convex can quickly provide databases, authentication, files, realtime capabilities, functions, and admin interfaces. Commercial platforms are listed by name only, without commercial links.

What this removes is the cost of getting a backend started. You can get login, tables, file uploads, permissions, and APIs running first, and focus on the user problem and core flow.

The limitation is the migration boundary. If database permissions, business logic, serverless functions, file paths, realtime subscriptions, and the authentication model are all hard-coded into the platform, changing stacks later will be painful.

Alternatives: use PocketBase for a single-file deployment early on; prefer Supabase when the PostgreSQL ecosystem is needed; compare Firebase by name for a mobile and Google-platform ecosystem; consider Appwrite or Nhost when self-hosted control matters.

## 00.5 Self-Hosted Administration: RuoYi / Django Admin / Directus / Strapi

Self-hosted administration suits content management, business management, data review, customer records, order handling, operational configuration, and internal tools. It is not a product differentiator, but it lets one person write much less CRUD code.

Django Admin suits internal administration in Django projects. RuoYi-style administration suits Java + Vue enterprise management systems. Directus suits database-first content and data administration. Strapi, Payload, and Keystone suit headless CMS and content models.

The limitation is that administration easily becomes a “universal entry point,” leaving business rules scattered across forms, hooks, scripts, and manual workflows. Keep critical business logic in clear backend modules; let the admin layer handle operations and review.

Alternatives: use a CMS when content dominates; a business backend when workflows dominate; Directus when data dominates; and Spring Boot + Vue when enterprise permissions dominate.

## 00.6 AI Products: Next.js + Python/FastAPI + Queues

AI products suit text processing, code generation, image or document processing, internal agents, workflow assistants, information analysis, and automation services. The frontend can use Next.js, the backend can use FastAPI, long-running tasks can use a queue, and results can be stored in PostgreSQL or object storage.

This separates the frontend from the AI backend. Short requests go through the API, long tasks enter a queue, files go to object storage, state is stored in the database, and the frontend polls or subscribes to task status.

The limitations are cost and failure handling. AI APIs can time out, fail, become more expensive, or slow down, and user input can be messy. Retries, cancellation, logging, spending limits, content-length limits, and result replay are required.

Alternatives for queues include Celery, RQ, Dramatiq, BullMQ, Temporal, Inngest, and Trigger.dev by name; list model gateways and commercial model platforms by name only, without links.

## 00.7 Data Products: PostgreSQL + DuckDB + Metabase

Data products suit reporting, industry directories, data cleaning, CSV or Excel analysis, lightweight BI, internal data services, and paid data dashboards. PostgreSQL stores business data, DuckDB handles local files and analytical queries, and Metabase provides dashboards.

This avoids introducing a data warehouse too early. In the early stage, a database, scheduled imports, a small amount of SQL, and dashboards can solve 80% of the problem.

The limitations are data sources, field definitions, permissions, and update frequency. A data product cannot be filled with content that merely “looks real.” Every source, field meaning, update time, and limitation must be documented.

Alternatives: compare BigQuery, Snowflake, Redshift, and Databricks by name as data volume grows; add dbt Core when transformation workflows stabilize; consider Airbyte or Meltano when data synchronization is needed.

## 00.8 Content and SEO Products: Astro / MkDocs / Docusaurus + Lightweight Analytics

Content-driven products suit resource directories, courses, documentation, industry knowledge bases, template libraries, tool collections, research hubs, and Awesome lists. Astro suits content sites and landing pages, MkDocs suits documentation directories, and Docusaurus suits product documentation and versioned material.

This avoids complex application development. First establish structure, pages, keywords, summaries, internal links, an update cadence, and a subscription entry point; then decide whether login, payments, and a dashboard are needed.

The limitations are content quality and maintenance. SEO is not keyword stuffing: every page must answer a real question. Resource directories in particular must guard against junk, advertising, and unsourced data.

Alternatives: compare Listmonk, Ghost, Beehiiv, and Substack by name for newsletters; compare Plausible, Umami, Matomo, and PostHog for analytics.

## 00.9 Marketplace: Medusa / Saleor + Stripe Connect by Name

Marketplaces suit matching supply and demand, seller onboarding, product or service directories, orders, payment splitting, reviews, disputes, and platform rules. They are harder than ordinary SaaS because both buyer and seller problems must be solved.

Medusa, Saleor, Vendure, and Spree can provide commerce foundations. Commercial platforms such as Stripe Connect, Sharetribe, Shopify, and Mirakl may be compared by capability, but without links.

The limitations are compliance and operational pressure. Splits, refunds, taxes, disputes, fraud, content moderation, seller quality, and customer support all become real costs. A one-person marketplace should begin with a very narrow vertical and manual review.

Alternatives: if you only sell your own digital products, ordinary payments and file delivery are enough; if you only match leads, start with forms, a CRM, and manual matching rather than building a complete marketplace.

## 00.10 Observability Stack: Grafana + Prometheus + Loki

This observability stack suits projects that are already live, have customers, run background jobs, process payments, or contain multiple services. Prometheus collects metrics, Grafana displays dashboards, Loki searches logs, Alertmanager handles alerts, Healthchecks watches scheduled jobs, and Uptime Kuma performs external availability checks.

This avoids blind investigation during incidents. You can see request volume, error rates, latency, failed jobs, failed payment webhooks, database problems, and service availability.

The limitation is maintenance cost. A small project does not need everything at the start. Begin with uptime, error tracking, logs, and backups, then add metrics, dashboards, and traces gradually.

Alternatives for hosted observability include Datadog, New Relic, Grafana Cloud, Honeycomb, Sentry, and Better Stack by name only, without links.

## 00.11 U.S. Funding Projects: Technical Innovation + the SBIR/STTR Path

If a project has clear R&D innovation, fit with a U.S. agency mission, a technical validation plan, and a commercialization path, SBIR/STTR may be worth considering. The technology stack should not become complex merely to make a proposal look impressive; Phase I needs clear validation objectives, an experiment plan, a prototype, and risk assessment.

A suitable engineering combination usually includes specifications, a runnable demo, experiment records, data sources, version control, an SBOM, license notes, deployment instructions, and reproducible experiments. AI-assisted coding can accelerate a prototype, but it cannot invent data, results, or funding eligibility.

The limitation is application cost. SBIR/STTR is not suited to ordinary SaaS wrappers, content sites, consulting services, or businesses without an R&D component.

Alternatives when funding fit is weak include customer pre-sales, paid pilots, adjacent small procurement contracts, or a public launch.

## 00.12 How to Choose

For the fastest validation, choose a BaaS-first or content/SEO stack. For long-term B2B SaaS, choose Vue + Django or Next.js with clear backend boundaries. For enterprise Java customers, choose Spring Boot + Vue. For an AI product, choose Next.js + Python/FastAPI + queues. For a data product, choose PostgreSQL + DuckDB + Metabase. For a marketplace, begin with a narrow use case and manual review rather than pursuing platform completeness immediately.

Do not choose a stack only by popularity. Whether one person can maintain, deploy, troubleshoot, migrate, and control the cost matters more than whether it looks advanced.
