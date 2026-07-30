# 05. Backend as a Service

Backend as a Service provides common capabilities such as authentication, database APIs, files, realtime subscriptions, functions, and administration. It suits fast product validation by a one-person company, especially when frontend work is strong but building backend infrastructure from scratch is undesirable. The risk is migration cost: the earlier a project depends on a platform's permissions, functions, realtime, and storage model, the more expensive migration becomes. Ask whether data can be exported, permissions can be reviewed, production can be backed up, and someone can respond to failures.

## 05.1 When BaaS Fits

BaaS suits validation, simple data models, and the stage where the main work is proving frontend experience and user flows. It shortens the path to login, CRUD, uploads, realtime updates, and administration. Do not hide all core business rules in platform configuration; keep permissions, billing, auditing, and compliance boundaries deliberate.

- Prototypes can use BaaS for login, tables, files, and basic APIs to test whether users need the product. Reassess prototype permissions and data structures before production.

- Internal tools and lightweight administration can use BaaS for data, forms, files, and simple permissions, reducing CRUD work. Complex workflows may outgrow generated APIs and rules.

- Customer-facing SaaS can start with BaaS, but must plan tenants, organizations, billing ownership, and isolation early. BaaS saves infrastructure time, not multi-tenant design.

## 05.2 Open-Source BaaS Platforms

Open-source BaaS can run locally, expose its source, and preserve some migration flexibility. The tradeoff is that deployment, upgrades, backups, patches, and production incidents become your responsibility.

- [Appwrite](https://github.com/appwrite/appwrite): Open-source BaaS for authentication, databases, storage, functions, messaging, and realtime. Verify its data model, permissions, and deployment for long-term maintenance.

- [PocketBase](https://github.com/pocketbase/pocketbase): A single-file Go realtime backend with SQLite, users, files, subscriptions, Admin UI, and REST-style APIs. It suits small projects, internal tools, prototypes, and lightweight self-hosting; evaluate its pre-1.0 compatibility and production limits.

- [Nhost](https://github.com/nhost/nhost): An open-source Firebase alternative using PostgreSQL and Hasura for GraphQL, authentication, storage, and functions. Understand the Hasura permission model before relying on it.

- [Parse Platform](https://github.com/parse-community/parse-server): An open-source BaaS backend for object storage, users, permissions, cloud functions, and mobile SDKs. Review ecosystem activity, deployment, and commitment to its data model.

- [Conduit](https://getconduit.dev/): A self-hosted modular BaaS covering authentication, database, storage, realtime chat, and communications. Modularity does not remove self-hosting and configuration costs.

- [Solobase](https://solobase.lomtechnology.com/): A self-hosted Supabase alternative with authentication, PostgreSQL APIs, file storage, and realtime. Review maturity, community, and migration risk.

Hosted BaaS platforms may be compared by capability but are not linked: Firebase, Supabase, Backendless, Convex, AWS Amplify, and 8base.

## 05.3 Database APIs and Headless CMS

Some projects need only a database, content model, or operations backend exposed as an API rather than a complete BaaS. These tools suit content management, internal operations, customer portals, and lightweight business systems. Permissions, data models, and publishing workflows still need explicit design.

- [Directus](https://github.com/directus/directus): Connects to SQL databases and generates REST, GraphQL, and administration interfaces from tables. Review its BSL license and additional usage terms before commercial use.

- [Directus API documentation](https://docs.directus.io/reference/introduction): Explains REST and GraphQL APIs around database structure. Treat generated interfaces as dependent on schema and permissions, not as permanent contracts.

- [Strapi](https://strapi.io/): An open-source headless CMS for visual content types and REST or GraphQL APIs. It suits content products, marketing sites, knowledge bases, and directories, not every business rule.

- [Strapi documentation](https://docs.strapi.io/): Covers installation, Content-Type Builder, Admin Panel, APIs, and plugins. Complex business logic may still require custom controllers, services, or an external backend.

- [Hasura GraphQL Engine](https://github.com/hasura/graphql-engine): Turns PostgreSQL and other data sources into realtime GraphQL APIs with permissions and events. Write and test permission rules carefully.

- [PostGraphile](https://www.graphile.org/postgraphile/): Generates GraphQL APIs from PostgreSQL schemas. It suits projects treating database design as the backend contract and requires disciplined schema, permission, and migration maintenance.

- [NocoDB](https://github.com/nocodb/nocodb): Turns databases into spreadsheet-like collaborative interfaces with APIs. It suits internal data, operations tables, lightweight CRM, and prototypes; complex workflows need separate implementation.

- [Directus MCP Server](https://docs.directus.io/guides/extensions/mcp.html): Lets agents access Directus data through a controlled interface. Restrict permissions so an agent receives no more data than the task requires.

## 05.4 Realtime, Functions, and Background Jobs

BaaS platforms often provide subscriptions, serverless functions, webhooks, and scheduled jobs for chat, notifications, state updates, file processing, and integrations. Debugging becomes difficult when logic is scattered across platform functions, database triggers, and frontend code. Record event sources, retry behavior, and log locations.

- [Socket.IO](https://socket.io/): Realtime bidirectional communication for chat, collaboration, notifications, and low-latency interaction. Plan connections, reconnection, authentication, and scaling.

- [Mercure](https://mercure.rocks/): A Server-Sent Events protocol and hub for pushing resource updates, notifications, and status changes. It is suited to server-to-client streaming.

- [GraphQL Subscriptions](https://graphql.org/learn/subscriptions/): Puts realtime events into a GraphQL model for projects already using GraphQL. It adds connection and permission complexity.

- [Temporal](https://temporal.io/): Workflow and long-running-task orchestration with reliable retries and durable state. It suits payment post-processing, imports, approvals, and multi-step automation, but is heavier than a basic queue.

- [Hatchet](https://github.com/hatchet-dev/hatchet): Open-source background-task and workflow system for asynchronous tasks, retries, scheduling, and visualization. Confirm the need for a separate platform first.

- [Trigger.dev](https://github.com/triggerdotdev/trigger.dev): Open-source background-task platform for long-running, scheduled, and external-API workflows. It improves observability but adds another runtime platform.

Realtime and function platforms may be compared by capability but are not linked: Firebase Realtime Database, Firestore, Supabase Realtime, Convex Functions, Cloudflare Workers, and Vercel Functions.

## 05.5 Files, Object Storage, and Media

File uploads are often underestimated. Define where files live, who can access them, how temporary links are generated, how deletion and backup work, and how virus scanning and copyright risk are handled. Platform storage can save early time, but ownership and migration paths must remain clear.

- [MinIO](https://min.io/): S3-compatible object storage for self-hosted files, images, backups, and private deployments. You manage capacity, permissions, backups, and public-access rules.

- [SeaweedFS](https://github.com/seaweedfs/seaweedfs): Distributed storage for many files and object or filesystem interfaces. It is infrastructure rather than a lightweight upload component.

- [tus](https://tus.io/): A resumable upload protocol for large files and unreliable networks. It solves upload reliability, not permissions, scanning, or storage lifecycle.

- [Uppy](https://uppy.io/): A frontend upload library with multiple sources, progress, resumability, and plugins. Backend authentication, storage, and file security remain necessary.

Object-storage and media platforms may be compared by capability but are not linked: Amazon S3, Cloudflare R2, Google Cloud Storage, Azure Blob Storage, UploadThing, Cloudinary, and Mux.

## 05.6 Selection Order

For a frontend product under validation, start with a hosted or lightweight open-source BaaS for login, data, and files. If the data model will be a core asset, prefer exportable data, inspectable permissions, and self-hosting or migration options. If you already have a backend, use Directus, Strapi, Hasura, or NocoDB only for a local content, admin, or API need rather than adding another BaaS wholesale. BaaS saves infrastructure time, not architecture judgment.
