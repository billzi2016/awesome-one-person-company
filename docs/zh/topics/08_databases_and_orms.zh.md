# 08. 数据库与 ORM

数据库是 SaaS 最难迁移的部分。前端、框架和部署方式都可以换，核心数据一旦写乱，后面修复会很痛。一人公司选数据库时，不要只看性能榜单；先看数据模型是否清楚、备份能不能恢复、迁移能不能审查、ORM 生成的 SQL 能不能看懂。

## 08.1 主数据库

多数一人 SaaS 先用一个关系型数据库就够了。关系型数据库能表达用户、组织、订阅、订单、权限和业务对象之间的关系，也方便做事务和报表。早期不建议为了“以后可能很大”就同时引入多种数据库；复杂度会先到，规模未必会到。

- [PostgreSQL](https://www.postgresql.org/)：PostgreSQL 是成熟的开源关系型数据库，适合 SaaS 的用户、组织、权限、账单和业务数据。它支持事务、索引、JSON、全文搜索、扩展和丰富的备份工具。对一人公司来说，PostgreSQL 常常是默认稳妥选择；真正要注意的是 schema 设计、迁移和备份恢复，而不是只把服务跑起来。

- [PostgreSQL 文档](https://www.postgresql.org/docs/)：官方文档覆盖 SQL、索引、事务、复制、备份、性能和管理。遇到数据库行为不确定时，应该优先查这里，而不是靠博客片段。写公开教程或规格时，也应尽量引用官方文档里的概念。

- [MySQL](https://www.mysql.com/)：MySQL 是常见关系型数据库，许多传统 Web 应用、PHP/Laravel 项目和托管环境都支持。它适合已有 MySQL 经验、依赖其生态或需要兼容既有系统的项目。选 MySQL 还是 PostgreSQL，要看框架默认支持、团队经验和运维条件，不要只按流行度决定。

- [MariaDB](https://mariadb.org/)：MariaDB 是 MySQL 生态的重要开源分支，常用于自托管和 Linux 发行版环境。它适合希望使用 MySQL 兼容生态、同时关注开源治理的人。采用前要确认具体版本和 MySQL 兼容性，尤其是生产数据库和 ORM 支持。

- [SQLite](https://www.sqlite.org/)：SQLite 是嵌入式数据库，适合本地应用、小型后台、原型、单机部署和低运维项目。它部署简单，没有独立数据库服务。面向多人 SaaS 或高并发写入时，要先评估锁、备份和扩展限制。

- [DuckDB](https://duckdb.org/)：DuckDB 是面向分析场景的嵌入式数据库，适合本地分析、报表、数据导入和离线处理。它不应该被当成普通 Web SaaS 的主事务数据库。它的价值在于分析任务，而不是用户登录、订单和权限这类在线事务。

- [ClickHouse](https://clickhouse.com/)：ClickHouse 是列式数据库，适合日志、事件、指标和分析型查询。它适合产品分析、报表和大规模事件数据。它不是普通 SaaS 主库，通常应该和 PostgreSQL 这类事务数据库分工使用。

商业托管数据库可作为对照，但不提供商业链接。Neon 偏 serverless Postgres 和分支化工作流；Supabase Postgres 偏 Postgres 与认证、存储、实时能力组合；PlanetScale 偏 MySQL 兼容和分支化数据库开发；Turso 偏分布式 SQLite；MongoDB Atlas 偏托管文档数据库；Amazon RDS 偏 AWS 上的关系型数据库托管；Google Cloud SQL 偏 Google Cloud 上的关系型数据库；Azure Database 偏 Azure 企业环境里的托管数据库。

## 08.2 缓存、队列和搜索相关存储

缓存和搜索能提升体验，但也会增加数据一致性问题。早期项目先把主库查询、索引和页面缓存做好；只有在热点读、后台任务、实时状态或全文搜索需求明确后，再引入 Redis、搜索引擎或专门分析库。每多一个存储系统，就多一套备份、监控和故障恢复。

- [Redis](https://redis.io/)：Redis 常用于缓存、队列、限流、会话和临时状态。它适合热点读取、异步任务和短期数据。不要把 Redis 当成唯一事实来源，除非你已经清楚持久化、备份和恢复策略。

- [Valkey](https://valkey.io/)：Valkey 是 Redis 协议兼容方向的开源数据存储。它适合需要缓存或队列能力、同时关注开源治理的人。采用前要确认客户端、托管环境和部署方式是否支持。

- [Meilisearch](https://www.meilisearch.com/)：Meilisearch 是面向应用搜索的开源搜索引擎，适合文档、商品、项目和内容检索。它适合想快速给产品加搜索的人。使用时要维护索引同步，否则搜索结果会和主库不一致。

- [Typesense](https://typesense.org/)：Typesense 也是面向应用搜索的开源搜索引擎，适合低延迟检索和较简单的运维。它适合内容目录、产品列表和文档搜索。复杂日志分析或大规模搜索场景需要再评估。

- [Elasticsearch](https://www.elastic.co/elasticsearch)：Elasticsearch 适合全文搜索、日志和复杂查询。它能力强，运维也重。一个人项目只有在搜索复杂度、数据量或日志分析需求明确时才值得引入。

- [OpenSearch](https://opensearch.org/)：OpenSearch 是开源搜索和分析套件，常用于日志、指标和全文检索。它适合希望使用开源搜索栈的人。它和 Elasticsearch 一样，需要认真处理集群、索引、存储和升级。

## 08.3 TypeScript 和 JavaScript ORM

TypeScript 项目最容易在数据库层遇到两个问题：类型和真实 SQL 脱节，或者 ORM 抽象太多导致性能难查。一个人项目要选能让自己看懂查询和迁移的工具。AI 生成数据库代码时，schema、迁移和查询边界越清楚，越不容易写出危险 SQL。

- [Prisma](https://www.prisma.io/)：Prisma 用 schema 定义数据模型，并生成类型安全客户端。它适合 Next.js、Node 和 TypeScript SaaS，能让模型、查询和迁移更容易被 AI 和人共同理解。使用时要理解 Prisma schema、关系模式、迁移和生成客户端，不要把数据库设计完全交给工具。

- [Prisma Migrate](https://docs.prisma.io/docs/orm/prisma-migrate)：Prisma Migrate 从 Prisma schema 生成 SQL migration，并区分开发和生产迁移流程。它适合把数据库变更纳入版本控制。生产环境不要随便 reset，迁移脚本必须先审查。

- [Drizzle ORM](https://orm.drizzle.team/docs/overview)：Drizzle 是 TypeScript ORM，强调接近 SQL 的写法和类型安全。它适合想掌控 SQL、又希望类型推导帮忙的人。它比传统 ORM 更接近查询构造器，使用者需要愿意理解数据库本身。

- [TypeORM](https://typeorm.io/)：TypeORM 是 Node.js/TypeScript 生态常见 ORM，支持实体、关系、迁移和多种数据库。它适合传统 ORM 风格和 NestJS 等后端项目。采用前要确认团队是否接受 decorator、实体生命周期和 lazy relation 等模式。

- [Sequelize](https://sequelize.org/)：Sequelize 是 Node.js 生态老牌 ORM，支持多种 SQL 数据库。它适合已有 Sequelize 项目或团队熟悉其模型 API 的场景。新项目选择时，要和 Prisma、Drizzle、TypeORM 对比类型体验、迁移和查询可读性。

- [Knex.js](https://knexjs.org/)：Knex 是 SQL query builder，不是完整 ORM。它适合想写接近 SQL 的查询、但又希望有跨数据库构造器的人。它给你更多控制，也要求你自己管理模型结构和业务层。

- [Kysely](https://kysely.dev/)：Kysely 是 TypeScript SQL query builder，强调类型安全和接近 SQL 的写法。它适合想在类型和 SQL 可控性之间取平衡的项目。它不是 batteries-included ORM，迁移和模型组织要自己配。

## 08.4 Python、Django 和通用 ORM

Python 项目常见路线有两种：Django 自带 ORM，或者 SQLAlchemy/SQLModel 这类更通用的数据访问层。Django ORM 适合和 Admin、迁移、权限一起使用；SQLAlchemy 更适合 API 服务、数据处理和复杂查询。选哪一个，主要看后端框架和数据复杂度。

- [Django ORM](https://docs.djangoproject.com/en/stable/topics/db/models/)：Django ORM 用模型类描述数据库表，并和迁移、Admin、表单、权限等 Django 生态配合。它适合 Django 项目作为默认数据层。复杂查询和性能问题仍需要看实际 SQL，不要只停留在模型 API。

- [Django migrations](https://docs.djangoproject.com/en/stable/topics/migrations/)：Django migrations 管理模型变化和数据库 schema 变化。它适合把数据库变更纳入 Git 历史。AI 改模型后，迁移文件必须人工看一遍，尤其是删除字段、改类型和数据迁移。

- [SQLAlchemy](https://www.sqlalchemy.org/)：SQLAlchemy 是 Python 成熟的数据访问工具，既能做 ORM，也能写更接近 SQL 的表达式。它适合 FastAPI、脚本、数据服务和复杂查询。它能力强，学习成本也更高。

- [Alembic](https://alembic.sqlalchemy.org/)：Alembic 是 SQLAlchemy 常用数据库迁移工具。它适合管理 schema 版本、生成迁移脚本和执行升级降级。自动生成迁移只是起点，危险变更仍要人工改脚本。

- [SQLModel](https://sqlmodel.tiangolo.com/)：SQLModel 结合 SQLAlchemy 和 Pydantic 思路，适合 FastAPI 项目用类型定义模型和数据校验。它适合中小型 API 和学习成本较低的 Python 后端。复杂数据库能力仍然要回到 SQLAlchemy。

- [Peewee](https://docs.peewee-orm.com/)：Peewee 是轻量 Python ORM，适合小型应用、脚本和简单 Web 后端。它比 SQLAlchemy 更简单。大型项目或复杂关系场景要先评估长期维护能力。

## 08.5 迁移、备份和恢复

数据库工具最容易被忽略的不是 ORM，而是备份和恢复。没有恢复演练的备份，很多时候只是心理安慰。上线前至少要知道怎么导出、怎么恢复、恢复到哪里、需要多久、会丢多少数据。迁移脚本也要能回看，不能把生产数据库当成模型自动同步的试验场。

- [PostgreSQL Backup and Restore](https://www.postgresql.org/docs/16/backup.html)：PostgreSQL 文档把备份分为 SQL dump、文件系统级备份和连续归档三类。它适合设计不同规模下的备份方案。小项目可以先从 pg_dump 和恢复演练开始，数据重要后再考虑 PITR。

- [pg_dump](https://www.postgresql.org/docs/17/app-pgdump.html)：pg_dump 用来把 PostgreSQL 数据库导出成脚本或归档文件。它适合逻辑备份、迁移和小到中等规模恢复。它只备份单个数据库，集群级对象和角色需要额外处理。

- [SQLite Backup API](https://www.sqlite.org/backup.html)：SQLite Backup API 支持在线备份正在使用的数据库。它适合单机应用和嵌入式数据库做一致性备份。直接复制数据库文件并不总是安全，尤其在数据库正在写入时。

- [Flyway](https://documentation.red-gate.com/fd/flyway-documentation-138346877.html)：Flyway 用版本化 SQL 脚本管理数据库迁移。它适合希望迁移过程简单、显式、可审查的项目。缺点是每个迁移脚本都要自己写准确。

- [Liquibase Community](https://www.liquibase.com/community)：Liquibase 管理数据库 schema 变更，适合多环境、企业系统和需要变更追踪的项目。它适合 Java 和复杂发布流程。它不会替你判断字段设计是否正确，只负责变更执行和记录。

- [Atlas](https://atlasgo.io/)：Atlas 是数据库 schema 管理和迁移工具，适合想把数据库结构作为代码审查的一部分。它适合多语言项目和需要 schema diff 的场景。采用前要确认它和现有 ORM 迁移工具是否重复。

商业托管备份、数据库迁移和监控服务可作为对照，但不提供商业链接。Aiven 偏多种开源数据基础设施托管；Crunchy Bridge 偏托管 PostgreSQL；Neon 偏 Postgres 分支和 serverless 运维；PlanetScale 偏 MySQL 兼容数据库发布流程；Datadog Database Monitoring 偏统一监控里的数据库性能观察；pganalyze 偏 PostgreSQL 查询、索引和性能分析。

## 08.6 选择顺序

默认先选一个主数据库，很多 SaaS 直接从 PostgreSQL 开始就够了。TypeScript 项目再按团队习惯选 Prisma、Drizzle、Kysely 或 TypeORM；Django 项目优先用 Django ORM；FastAPI 和脚本项目可考虑 SQLAlchemy 或 SQLModel。缓存、搜索、分析库和多数据库架构都应该等需求明确后再加。任何数据库选择都必须同时写清备份、恢复和迁移策略，否则只是把风险推迟。
