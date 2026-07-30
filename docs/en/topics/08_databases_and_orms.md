# 08. Databases and ORMs

The database is often the hardest part of a SaaS to migrate. Frontends, frameworks, and deployment can change, but poorly structured core data is painful to repair. A one-person company should choose based on a clear data model, restorable backups, reviewable migrations, and SQL it can understand rather than performance rankings alone.

## 08.1 Primary Databases

One relational database is enough for most early one-person SaaS products. It can represent users, organizations, subscriptions, orders, permissions, and business objects while supporting transactions and reports. Do not introduce several databases for a hypothetical future scale; complexity arrives before scale does.

- [PostgreSQL](https://www.postgresql.org/): A mature open-source relational database for SaaS users, organizations, permissions, billing, and business data. It supports transactions, indexes, JSON, full-text search, extensions, and many backup tools. Schema design, migrations, and recovery matter more than merely starting the service.

- [PostgreSQL documentation](https://www.postgresql.org/docs/): Official coverage of SQL, indexes, transactions, replication, backups, performance, and administration. Prefer it when behavior is uncertain rather than relying on blog fragments.

- [MySQL](https://www.mysql.com/): A common relational database supported by traditional web applications, PHP/Laravel, and many hosts. Choose it for existing experience, ecosystem dependencies, or compatibility needs, not popularity alone.

- [MariaDB](https://mariadb.org/): An important open-source MySQL-family database used in self-hosting and Linux environments. Confirm exact versions and MySQL compatibility, especially with production databases and ORMs.

- [SQLite](https://www.sqlite.org/): An embedded database for local applications, small administration, prototypes, single-machine deployment, and low-operations projects. Evaluate locking, backups, and scaling for multi-user SaaS or high-concurrency writes.

- [DuckDB](https://duckdb.org/): An embedded analytical database for local analysis, reports, imports, and offline processing. It is not a normal online transaction database for users, orders, and permissions.

- [ClickHouse](https://clickhouse.com/): A columnar database for logs, events, metrics, analytics, and large event data. It normally complements rather than replaces a transactional database such as PostgreSQL.

Hosted databases may be compared by capability but are not linked: Neon, Supabase Postgres, PlanetScale, Turso, MongoDB Atlas, Amazon RDS, Google Cloud SQL, and Azure Database.

## 08.2 Cache, Queue, and Search Storage

Caches and search improve experience but add consistency problems. First optimize primary-database queries, indexes, and page caching; add Redis, a search engine, or an analytical store only for a clear need. Every additional storage system needs backups, monitoring, and recovery.

- [Redis](https://redis.io/): Commonly used for caching, queues, rate limiting, sessions, and temporary state. Do not make it the sole source of truth without a clear persistence, backup, and recovery strategy.

- [Valkey](https://valkey.io/): An open-source Redis-protocol-compatible data store for caching and queues. Check client, hosted-environment, and deployment support.

- [Meilisearch](https://www.meilisearch.com/): An open-source application search engine for documents, products, projects, and content. Maintain index synchronization or results will diverge from the primary database.

- [Typesense](https://typesense.org/): An open-source application search engine for low-latency retrieval and relatively simple operations. Reassess it for complex log analysis or very large search workloads.

- [Elasticsearch](https://www.elastic.co/elasticsearch): Suits full-text search, logs, and complex queries. Its operational cost is high, so introduce it only for a clear data, query, or logging need.

- [OpenSearch](https://opensearch.org/): An open-source search and analytics suite for logs, metrics, and full-text retrieval. Plan clusters, indexes, storage, and upgrades carefully.

## 08.3 TypeScript and JavaScript ORMs

TypeScript projects commonly struggle when types diverge from real SQL or ORM abstractions make performance hard to investigate. Choose tools whose queries and migrations you can read. Clear schemas, migrations, and query boundaries make AI-generated database code safer.

- [Prisma](https://www.prisma.io/): Defines a data model in a schema and generates a type-safe client. It suits Next.js, Node, and TypeScript SaaS, but database design should not be delegated entirely to the tool.

- [Prisma Migrate](https://docs.prisma.io/docs/orm/prisma-migrate): Generates SQL migrations from a Prisma schema and separates development and production migration flows. Never casually reset production; review migrations first.

- [Drizzle ORM](https://orm.drizzle.team/docs/overview): A TypeScript ORM emphasizing SQL-like syntax and type safety. It suits developers who want control over SQL and type inference, and requires understanding the database itself.

- [TypeORM](https://typeorm.io/): A common Node.js/TypeScript ORM with entities, relations, migrations, and multiple databases. Review decorators, entity lifecycles, and lazy relations before adopting.

- [Sequelize](https://sequelize.org/): An established Node.js ORM for multiple SQL databases. Compare its model API, typing, migrations, and query readability with Prisma, Drizzle, and TypeORM.

- [Knex.js](https://knexjs.org/): A SQL query builder rather than a complete ORM. It offers control and cross-database construction, while model structure and the business layer remain yours.

- [Kysely](https://kysely.dev/): A type-safe TypeScript SQL query builder with SQL-like syntax. It balances types and SQL control but is not a batteries-included ORM; migrations and models need separate organization.

## 08.4 Python, Django, and General-Purpose ORMs

Common Python paths are Django ORM or a general data layer such as SQLAlchemy or SQLModel. Django ORM works naturally with Admin, migrations, and permissions; SQLAlchemy suits API services, data processing, and complex queries. Choose according to the backend framework and data complexity.

- [Django ORM](https://docs.djangoproject.com/en/stable/topics/db/models/): Model classes for database tables integrated with migrations, Admin, forms, and permissions. Inspect actual SQL for complex queries and performance.

- [Django migrations](https://docs.djangoproject.com/en/stable/topics/migrations/): Version-controls model and schema changes. Review migrations manually after AI changes, especially field deletion, type changes, and data migrations.

- [SQLAlchemy](https://www.sqlalchemy.org/): A mature Python data-access tool offering both ORM and SQL-like expressions. It suits FastAPI, scripts, data services, and complex queries, with a higher learning cost.

- [Alembic](https://alembic.sqlalchemy.org/): A SQLAlchemy migration tool for schema versions and upgrade or downgrade scripts. Autogenerated migrations are only a starting point; review dangerous changes manually.

- [SQLModel](https://sqlmodel.tiangolo.com/): Combines SQLAlchemy and Pydantic ideas for typed models and validation in FastAPI projects. Complex database behavior still requires SQLAlchemy knowledge.

- [Peewee](https://docs.peewee-orm.com/): A lightweight Python ORM for small applications, scripts, and simple web backends. Evaluate long-term maintenance for large projects or complex relationships.

## 08.5 Migrations, Backups, and Recovery

Backups without a recovery exercise are often only reassurance. Before launch, know how to export and restore, where to restore, how long it takes, and how much data could be lost. Migrations must remain reviewable; production is not a place to experiment with automatic model synchronization.

- [PostgreSQL Backup and Restore](https://www.postgresql.org/docs/16/backup.html): Official guidance covering SQL dumps, filesystem backups, and continuous archiving. Small projects can start with `pg_dump` and a restore exercise before considering PITR.

- [pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html): Exports a PostgreSQL database to a script or archive for logical backups, migration, and small-to-medium recovery. Cluster-level objects and roles need separate handling.

- [SQLite Backup API](https://www.sqlite.org/backup.html): Supports online backups of an active SQLite database. Directly copying a database file is not always safe while writes are occurring.

- [Flyway](https://documentation.red-gate.com/fd/flyway-documentation-138346877.html): Versioned SQL scripts for simple, explicit, reviewable migration flows. Every script must be written accurately.

- [Liquibase Community](https://www.liquibase.com/community): Manages schema changes across environments and enterprise release processes. It tracks and executes changes but does not decide whether a field design is correct.

- [Atlas](https://atlasgo.io/): Database schema management and migration for treating schema as code and reviewing schema diffs. Confirm that it does not duplicate your ORM migration tool.

Hosted backup, migration, and database-monitoring services may be compared by capability but are not linked: Aiven, Crunchy Bridge, Neon, PlanetScale, Datadog Database Monitoring, and pganalyze.

## 08.6 Selection Order

Choose one primary database first; PostgreSQL is enough for many SaaS products. TypeScript projects can choose Prisma, Drizzle, Kysely, or TypeORM by team preference; Django projects should generally use Django ORM; FastAPI and scripts can consider SQLAlchemy or SQLModel. Add caches, search, analytics stores, and multiple databases only after the need is clear. Every database decision must also state backup, recovery, and migration strategy.
