# 03. Full-Stack SaaS Starters

For a one-person company building SaaS, the most time-consuming work is often not the first business feature but accounts, permissions, payments, administration,
deployment, logs, email, and upgrades. A full-stack starter puts this repeated infrastructure into a runnable repository so you can focus on product differentiation. Do
not choose only by popularity. Consider whether you can maintain it, understand its permissions and data model, and afford the services it introduces.

## 03.1 Complete SaaS Starters

These projects usually combine authentication, a database, subscriptions, teams, administration, or deployment. They suit starting a web SaaS from scratch and learning
what a complete product skeleton contains. A starter is not your business: remove unnecessary modules, rewrite permission boundaries, and check payment, email, and
deployment configuration.

- [Next.js SaaS Starter](https://github.com/nextjs/saas-starter): A Next.js, Postgres, Drizzle, Stripe, and shadcn/ui SaaS starting point. It suits people who want login,
teams, subscriptions, and admin pages quickly. Verify payment and environment-variable flows first; webhooks, secrets, and migrations often fail only at deployment.  -
[BoxyHQ SaaS Starter Kit](https://github.com/boxyhq/saas-starter-kit): An enterprise-oriented starter organized around Next.js, authentication, and enterprise features.
It suits products needing teams, organizations, permissions, and an enterprise customer foundation. Confirm that these features are truly needed now or the early product
may become too heavy.  - [Full Stack FastAPI Template](https://github.com/fastapi/full-stack-fastapi-template): Combines FastAPI, React, SQLModel, PostgreSQL, Docker,
GitHub Actions, and HTTPS deployment. It suits Python developers building API-driven full-stack products. Accept the complexity of Docker, local environments, and
maintaining both frontend and backend.  - [Apptension SaaS Boilerplate](https://github.com/apptension/saas-boilerplate): A React, Django, and AWS SaaS foundation. It
suits people choosing Django backend, React frontend, and cloud deployment together. It is not lightweight and is better for a serious product skeleton than a tiny page
experiment.  - [Cookiecutter Django](https://github.com/cookiecutter/cookiecutter-django): Generates a production-oriented Django structure through questions. It suits
establishing a dependable Django backend before adding a frontend, payments, and business modules. It is not a complete SaaS product; its value is structure,
configuration, secure defaults, and deployment preparation.  - [PHP-SaaS](https://github.com/php-saas/php-saas): A Laravel-oriented SaaS starter with authentication,
teams, organizations, payments, tests, and CI. It suits PHP/Laravel developers who want less repeated infrastructure. Check its version state and whether you can follow
future changes.  - [Electrik](https://electrik.dev/): An open-source SaaS starter built with Laravel, Livewire, Tailwind CSS, and Alpine.js. It suits people who prefer a
Laravel monolith and want less frontend/backend separation. It saves common pages and account logic, but the business data model remains yours to design.

Commercial SaaS starters may be compared by capability but are not linked. MakerKit focuses on a complete Next.js, authentication, subscription, and team skeleton; SaaS
Pegasus on a Django SaaS foundation; DjangoBlaze on Django and Tailwind; Stacktura on multi-stack templates; Boilerplate Stack on an aggregation of product scaffolds;
ShipFast on rapid launch for independent developers; SaaS UI Pro on React SaaS interfaces and components.

## 03.2 Administration and Rapid-Development Platforms

Many one-person companies begin with an internal admin, customer manager, order manager, or operations tool rather than a public SaaS. Admin scaffolds provide menus,
users, roles, permissions, dictionaries, logs, and code generation. Their drawback is strong framework structure: migration becomes expensive when the business model and
permission system do not fit.

- [RuoYi-Vue](https://github.com/yangzongzhuan/RuoYi-Vue): A separated Spring Boot, Spring Security, JWT, Vue, and Element administration backend. It suits Java projects
needing permissions, menus, roles, logs, and code generation quickly. Keep generated code separate from real business boundaries.  - [RuoYi
documentation](https://doc.ruoyi.vip/ruoyi-vue/): Explains RuoYi-Vue modules, frontend versions, and backend branches. Read it to choose among Vue 2 or 3 and Spring Boot
2, 3, or 4; the choice affects the JDK, build tools, and upgrades.  - [Django-vue3-admin](https://django-vue-admin.com/): A Django and Vue 3 rapid-development platform
with permissions, menus, roles, dictionaries, monitoring, and code generation. It suits Python/Django admin and internal systems, but generated code and plugins still
need boundary review.  - [vue-element-admin](https://github.com/PanJiaChen/vue-element-admin): A classic Vue admin frontend template for layouts, permission routes, and
administration interfaces. It mainly solves the frontend shell and does not provide complete backend business logic.  - [Vben
Admin](https://github.com/vbenjs/vue-vben-admin): A modern Vue admin template for permission management, tables, forms, and operations backends. Check its stack version
and component-library conventions before committing to maintenance.  - [SoybeanAdmin](https://github.com/soybeanjs/soybean-admin): A Vue 3, Vite, and TypeScript admin
template. It saves time on layout, routing, and component organization, but backend permissions and data APIs remain your responsibility.  - [Ant Design
Pro](https://github.com/ant-design/ant-design-pro): An enterprise React admin frontend template for dashboards, tables, forms, permission pages, and a unified design
language. It does not design tenant, role, or business permissions on the backend.  - [Django Admin](https://docs.djangoproject.com/en/stable/ref/contrib/admin/):
Django's built-in administration capability. It suits internal data, models, and basic operations. It is not a customer-facing product interface, but can eliminate many
temporary admin pages early.  - [ActiveAdmin](https://activeadmin.info/): A Rails administration framework for quickly building internal pages, CRUD, and filters. Complex
workflows and permission logic still require custom work.

## 03.3 Web Frameworks and Backend Foundations

When a starter is too heavy, choose a stable framework as your own foundation. The decision is about maintenance: familiarity, community material, simple deployment, and
available authentication, queue, testing, and admin tools. A solo project should avoid combinations that are entirely unfamiliar.

- [Next.js](https://nextjs.org/): A React full-stack web framework for pages, routes, server logic, and deployment. It suits content sites, dashboards, SaaS frontends,
and projects keeping some backend logic nearby. Define data boundaries clearly instead of putting everything in page layers.  - [Nuxt](https://nuxt.com/): A Vue
full-stack framework for server rendering, static sites, and application pages. It suits products mixing content and applications. Compare the Vue experience with the
templates and services available in the React/Next.js ecosystem.  - [Django](https://www.djangoproject.com/): A Python framework with an ORM, migrations, authentication
foundations, and Admin. It suits clear data models and products where dependable backend administration matters. Use Vue, React, or HTMX for complex frontends while
keeping boundaries clear.  - [FastAPI](https://fastapi.tiangolo.com/): An API-first Python backend with generated OpenAPI documentation and strong type-hint support. It
suits AI tools, data services, internal APIs, and separated frontends. Unlike Django, it does not provide a complete admin and business framework.  - [Spring
Boot](https://spring.io/projects/spring-boot): A mature Java/Kotlin backend ecosystem for permissions, workflows, enterprise integrations, and long-term maintenance. It
can be heavy for a one-person company unless you already know Java.  - [Laravel](https://laravel.com/): A PHP full-stack framework with strong authentication, queues,
tasks, mail, database, and testing experiences. It suits traditional web applications and SaaS backends, provided you accept PHP/Laravel deployment conventions.  - [Ruby
on Rails](https://rubyonrails.org/): A convention-driven framework for database-backed web applications. It suits CRUD-heavy products with clear workflows and rapid
iteration. Its productivity depends on following conventions; extensive divergence raises maintenance cost.  - [Phoenix Framework](https://www.phoenixframework.org/): An
Elixir web framework for realtime features, concurrent connections, and long-lived connections. It suits chat, collaboration, dashboards, and event-driven products, with
a smaller ecosystem and learning cost.  - [NestJS](https://nestjs.com/): A Node.js backend framework for TypeScript, modular design, dependency injection, and organized
API layers. It may be too heavy for a small project with only a few endpoints.  - [Remix](https://remix.run/): A framework organized around web standards, forms, loaders,
and server rendering. Confirm that its deployment environment and ecosystem fit your needs.  - [SvelteKit](https://svelte.dev/docs/kit/introduction): A full-stack
framework for Svelte. It can keep frontend code concise and suits small teams or solo builders, but has fewer React-scale SaaS templates.  -
[Astro](https://astro.build/): A framework for content sites, documentation, marketing pages, and limited interaction. It works with React, Vue, and Svelte components,
but complex admin applications usually need another framework or API.

## 03.4 Authentication, Tenancy, and Account Models

Define the account model early: how do personal accounts, teams, organizations, projects, roles, invitations, and billing ownership relate? Commercial identity platforms
save time but add cost, migration, and data-boundary concerns. Open-source or self-hosted choices increase control but require deployment and security maintenance.

- [Auth.js](https://authjs.dev/): Authentication, sessions, and third-party login for JavaScript/TypeScript applications, common in Next.js. Confirm how sessions,
database adapters, and permissions connect to business tables.  - [Better Auth](https://www.better-auth.com/): A TypeScript authentication library for flexible
application-owned authentication. Review ecosystem maturity, adapters, and framework integration cost before adopting it.  - [Keycloak](https://www.keycloak.org/):
Open-source identity and access management with SSO, user directories, and identity protocols. It suits enterprise customers and internal systems, but may be too heavy
for an early SaaS.  - [Ory Kratos](https://www.ory.sh/kratos/): Identity, registration, login, and account recovery infrastructure. It suits self-hosted identity needs,
but requires understanding deployment, sessions, and security boundaries.  - [Casbin](https://casbin.org/): An authorization library supporting models such as RBAC and
ABAC. It suits changing and complex role-resource relationships; simple projects should first define resources, roles, and operations clearly.  -
[OpenFGA](https://openfga.dev/): Expresses fine-grained authorization relationships for organizations, teams, projects, and documents. It suits collaborative SaaS and
multi-tenant products, but solves authorization decisions rather than tenant or billing design.

Hosted identity platforms may be compared by capability but are not linked. Clerk focuses on React/Next.js login components and user management; Firebase Authentication
on mobile and rapid prototypes; Auth0 on general identity, social login, and enterprise SSO; Supabase Auth on authentication in the Postgres ecosystem; WorkOS on
enterprise SSO, SCIM, and B2B integration; Stytch on passwordless, passkeys, and multiple login methods.

## 03.5 Databases, Storage, and Search

Early solo projects should not add infrastructure merely for hypothetical future needs. Choose a database you can back up, migrate, and query; add caches, queues, search,
and object storage when the need is real. Every additional service adds monitoring, upgrades, and failure handling.

- [PostgreSQL](https://www.postgresql.org/): A mature relational database for SaaS accounts, billing, permissions, and business data, with many migration, backup, and
hosting options.  - [MySQL](https://www.mysql.com/): A common relational database supported by traditional web applications and hosted environments. Choose it or
PostgreSQL based on framework defaults and your maintenance experience, not popularity.  - [SQLite](https://www.sqlite.org/): An embedded database for local tools,
prototypes, small admin applications, and single-machine apps. Multi-user SaaS or high-concurrency writes generally need a full database service.  -
[Redis](https://redis.io/): Commonly used for caching, queues, rate limiting, and temporary state. Add it when those needs are clear rather than as decoration.  -
[Valkey](https://valkey.io/): An open-source, Redis-protocol-compatible data store. Check hosted support, clients, and deployment environments before adopting it.  -
[MinIO](https://min.io/): S3-compatible object storage for self-hosted files, images, backups, and private deployments. You own capacity, backup, and access control.  -
[Meilisearch](https://www.meilisearch.com/): An open-source application search engine for documents, products, projects, and user content. Maintain index synchronization
or results will diverge from the database.  - [Typesense](https://typesense.org/): An open-source application search engine for fast retrieval and relatively simple
operations. It suits catalogs, documentation, and content search, not necessarily complex analytics or large log search.  -
[Elasticsearch](https://www.elastic.co/elasticsearch): Suits logs, full-text search, and complex queries. It is powerful but operationally expensive, so introduce it only
for a clear scale or query need.

Hosted data platforms may be compared by capability but are not linked: Firebase, Supabase, Neon, PlanetScale, Turso, MongoDB Atlas, Algolia, Cloudflare R2, and Amazon
S3.

## 03.6 Payments, Subscriptions, and Metering

Payments are not finished when a button works. SaaS also needs subscription state, trials, cancellations, refunds, invoices, taxes, webhooks, billing ownership, and
permission changes. Commercial payment platforms are named for comparison but not linked; linked resources prioritize open-source metering, billing, and licensing
projects.

- [Lago](https://github.com/getlago/lago): An open-source billing platform for usage billing, subscriptions, and invoices. Define how it divides responsibility with
payment, accounting, and tax systems.  - [Kill Bill](https://github.com/killbill/killbill): An open-source subscription billing platform for complex billing and invoices.
It is a complete system and may be too heavy for a simple early subscription SaaS.  - [OpenMeter](https://github.com/openmeterio/openmeter): Measures usage for APIs,
events, tokens, storage, or other non-seat metrics. It answers “how much was used,” not how to collect payment, and suits products with clear usage pricing.  - [Moesif
API Monetization](https://www.moesif.com/docs/api-monetization/overview/): Documentation on API monetization and usage billing concepts, useful for understanding usage
records, billing synchronization, and plans. Adopt a platform only when the API is genuinely suited to usage pricing.  - [OpenAPI
Specification](https://spec.openapis.org/oas/latest.html): Useful for webhook, metering, and internal billing contracts. It defines boundaries but does not replace a
billing system.

Commercial payment platforms may be compared by capability but are not linked: Stripe, Paddle, Lemon Squeezy, Chargebee, Recurly, PayPal, and Adyen.

## 03.7 Deployment, Self-Hosting, and Operations

Choose a deployment method you can recover. Know where configuration lives, how databases are backed up, how logs are viewed, how certificates renew, and how failures
roll back. Hosted platforms save early time; self-hosting adds updates, monitoring, and security patches to the long-term cost.

- [Docker Compose](https://docs.docker.com/compose/): Runs an application, database, cache, and local dependencies as one development environment. Production use depends
on project size and operational ability.  - [Kubernetes](https://kubernetes.io/): Container orchestration for many services, rolling releases, recovery, and scheduling.
It is powerful and heavy for a one-person project; add it only for real complexity, scale, or customer requirements.  - [Coolify](https://coolify.io/): An open-source
self-hosted platform for applications, databases, and services. Self-hosting is not free: servers, security, and backups remain yours.  - [Dokploy](https://dokploy.com/):
An open-source self-hosted deployment platform for applications, databases, and Docker services. Verify backup, upgrade, and recovery workflows rather than only the
dashboard.  - [CapRover](https://caprover.com/): A self-hosted PaaS-like deployment experience for Node, Docker, and common services. You still maintain the server,
domains, certificates, and security updates.  - [Dokku](https://dokku.com/): A lightweight PaaS that deploys applications with Git push. It suits small single-server
applications and prototypes, but requires understanding servers, plugins, and backups.  - [Fly.io LiteFS](https://fly.io/docs/litefs/): SQLite replication for selected
multi-region architectures. It is not a general database solution; verify the write model and failover behavior.  - [Caddy](https://caddyserver.com/): A web server and
reverse proxy with convenient automatic HTTPS. Define domains, proxy rules, and security headers explicitly.  - [Traefik](https://traefik.io/traefik/): A reverse proxy
and service-discovery tool for container environments. Its flexibility adds complexity, so small projects may not need it.  - [Nginx](https://nginx.org/): A common web
server and reverse proxy for static assets, proxying, load balancing, and traditional deployments. Understand each configuration line before copying it.

Cloud platforms and hosted runtimes may be compared by capability but are not linked: Vercel, Netlify, Render, Railway, Fly.io, DigitalOcean, AWS, Google Cloud, Google
Kubernetes Engine, Azure, and Cloudflare Workers.

## 03.8 Selection Order

Choose the main framework you can maintain, then add authentication, database, administration, payments, and deployment. When a stable starter covers about 70% of the
foundation, start there; if it is too heavy, choose a framework and a few explicit tools. The worst approach is combining multiple templates, authentication systems, and
deployment methods before the business exists, leaving infrastructure fighting itself.

