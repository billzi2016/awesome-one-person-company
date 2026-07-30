# 07. Backend Scaffolds

Backend scaffolds prevent rebuilding users, roles, menus, permissions, logs, code generation, and basic CRUD from scratch. They can save substantial time for administration, internal systems, and B2B SaaS. They also bring a project structure, permission model, database access, and sometimes a frontend admin together. If you cannot understand generated code, later AI edits will only pile on complexity.

## 07.1 Java and Spring Boot Rapid Development

Java scaffolds are often heavier, but suit permissions, auditing, workflows, administration, and long-term maintenance. They are for people familiar with Spring Boot and projects serving enterprise customers or internal systems. Check the JDK, Spring Boot version, frontend version, and license before adoption.

- [RuoYi-Vue](https://github.com/yangzongzhuan/RuoYi-Vue): A separated Spring Boot, Spring Security, JWT, Vue, and Element permission system with users, roles, menus, departments, dictionaries, logs, scheduled tasks, and code generation. Keep Spring Boot 2, 3, or 4 and Vue 2 or 3 branches distinct.

- [RuoYi-Vue documentation](https://doc.ruoyi.vip/ruoyi-vue/): Explains modules, deployment, permissions, and code generation. Read it to decide what to retain or remove and how generated code enters real business logic.

- [RuoYi-Vue-Plus](https://gitee.com/dromara/RuoYi-Vue-Plus): A Dromara-maintained enhanced RuoYi direction for projects wanting more engineering capability while accepting the RuoYi structure. Check license, dependencies, and differences from the original.

- [JHipster](https://www.jhipster.tech/): Generates modern web applications and microservice architectures with Spring Boot and multiple frontend and deployment options. It is powerful but heavy for a simple admin project.

- [JHipster application creation](https://www.jhipster.tech/creating-an-app/): Explains the generator's architecture questions about database, authentication, cache, testing, and frontend. Do not choose defaults casually because they become project structure and maintenance cost.

- [Jmix](https://www.jmix.io/framework/): A Spring-based business-application platform for administration, enterprise, B2B/B2G, and complex data management. It offers complete business-application capabilities but has more learning and structural cost than ordinary Spring Boot.

- [Jmix Admin Panels](https://www.jmix.io/admin-panels/): Suits generating admin interfaces from databases, domain models, or OpenAPI schemas. Confirm that a Java platform solution is needed rather than simple CRUD pages.

- [Spring Initializr](https://start.spring.io/): Generates a Spring Boot skeleton with selected Web, Security, Data, and Actuator dependencies. It is a clean foundation, not a business scaffold for users, roles, or admin pages.

- [Spring Boot](https://spring.io/projects/spring-boot): The Java backend foundation for maintainable complex business and enterprise integration. It is a base, not a ready-made administration template.

Commercial Java low-code and enterprise platforms may be compared by capability but are not linked: OutSystems, Mendix, Oracle APEX, and Salesforce Platform.

## 07.2 Django and Python Backends

Python scaffolds suit data applications, internal tools, AI backends, and administration. Django provides Admin, ORM, migrations, and a stable ecosystem; FastAPI provides clear APIs and strong typing. Choose according to whether administration or APIs matter more.

- [Django Admin](https://docs.djangoproject.com/en/stable/ref/contrib/admin/): Django's model administration for internal operations, early fixes, and CRUD. It is not a customer-facing interface, but removes many temporary admin pages.

- [Django-vue3-admin](https://django-vue-admin.com/): A Django and Vue 3 rapid-development platform with menus, roles, users, dictionaries, monitoring, code generation, and permissions. Review plugin and generated-code boundaries.

- [Django REST framework](https://www.django-rest-framework.org/): A Django API framework for REST APIs to web frontends, mobile clients, and third parties. It provides authentication, serialization, permissions, and pagination but not a complete admin frontend.

- [Django Ninja](https://django-ninja.dev/): Organizes Django APIs with type hints and OpenAPI-style definitions. It suits teams wanting a FastAPI-like API experience while retaining Django ORM and Admin. It remains an API layer; business permissions and administration follow Django design.

- [Cookiecutter Django](https://github.com/cookiecutter/cookiecutter-django): Generates a production-oriented Django structure with standardized directories, configuration, secure defaults, and deployment preparation. It is not a complete SaaS backend.

- [Wagtail](https://wagtail.org/): A Django CMS for content, marketing sites, publishing, and editor experience. It suits content-driven products, not general business administration or complex SaaS billing.

- [FastAPI](https://fastapi.tiangolo.com/): An API-first Python backend with generated OpenAPI documentation for AI tools, data services, internal APIs, and separated frontends. Administration, authentication, and migration conventions must be selected separately.

- [Full Stack FastAPI Template](https://github.com/fastapi/full-stack-fastapi-template): Combines FastAPI, React, SQLModel, PostgreSQL, Docker, and CI. It provides a fuller skeleton but requires maintaining frontend, backend, containers, and deployment.

Commercial Python/Django SaaS starters may be compared by capability but are not linked: SaaS Pegasus and DjangoBlaze.

## 07.3 Laravel, Rails, Phoenix, and Node Backends

These frameworks let you write the product from its business model rather than assemble a platform first. Laravel and Rails emphasize conventions and productivity; Phoenix realtime and concurrency; NestJS structured TypeScript backends. Familiarity matters more than popularity.

- [Laravel](https://laravel.com/): A PHP full-stack framework covering routes, ORM, queues, mail, tasks, authentication, and testing for traditional web applications, SaaS, and internal systems.

- [Laravel Breeze](https://laravel.com/docs/starter-kits#laravel-breeze): A lightweight authentication starter for login, registration, password reset, and basic frontend. Teams, subscriptions, and complex permissions remain to be added.

- [Laravel Jetstream](https://jetstream.laravel.com/): A fuller Laravel starting point with authentication and team capabilities. Check frontend stack and team model before adoption.

- [Ruby on Rails](https://rubyonrails.org/): A convention- and generator-driven framework for database-backed applications, CRUD, administration, portals, and traditional SaaS. Its productivity declines when conventions are ignored.

- [Rails Guides](https://guides.rubyonrails.org/): Official Rails learning and reference material for routing, Active Record, security, and testing. Understand conventions instead of only generating files.

- [Phoenix Framework](https://www.phoenixframework.org/): An Elixir web framework for realtime, concurrent connections, and event-driven products such as collaboration and chat. Its learning cost reflects the smaller Elixir ecosystem.

- [NestJS](https://nestjs.com/): A TypeScript backend framework with modules, controllers, services, dependency injection, and testing structure. It may be heavy for only a few endpoints.

- [AdonisJS](https://adonisjs.com/): A Node.js MVC framework with routes, ORM, authentication, validation, and testing. Confirm ecosystem and hosting fit.

- [RedwoodJS](https://redwoodjs.com/): A full-stack JavaScript/TypeScript framework organized around React, GraphQL, and a database. It suits projects willing to adopt its conventions as a whole.

Commercial Rails and Laravel starters may be compared by capability but are not linked: Jumpstart Pro, Laravel Spark, Wave, and Gravity.

## 07.4 Business Modules and Code Generation

Generators save repetitive CRUD but are not product managers. Design fields, permissions, workflows, audits, imports, exports, and errors yourself. Use generation for the skeleton, then separate core business code from template code.

- [MyBatis-Plus](https://baomidou.com/): Extends MyBatis for CRUD, pagination, and conditional queries in Java and Spring Boot systems. Keep generated code separate from business SQL and review complex queries.

- [MyBatis Generator](https://mybatis.org/generator/): Generates Java objects and mappers from database tables. Review generated code because table-design problems appear directly in it.

- [OpenAPI Generator](https://openapi-generator.tech/): Generates server skeletons, client SDKs, and documentation from API contracts. Review the contract first because generation reproduces its errors.

- [Prisma](https://www.prisma.io/): A TypeScript data-access tool with schema, migrations, and a type-safe client. It helps people and AI understand models, but complex SQL and migration strategy still need review.

- [Drizzle ORM](https://orm.drizzle.team/): A TypeScript ORM emphasizing SQL-like syntax and type safety. It suits Next.js, Node, and lightweight backends for teams preferring SQL-style code.

- [SQLAlchemy](https://www.sqlalchemy.org/): A mature Python ORM and SQL toolkit for FastAPI, scripts, data services, and complex queries. It is powerful but has a steeper learning curve.

- [Alembic](https://alembic.sqlalchemy.org/): A SQLAlchemy migration tool for versioned schema changes. Review migration scripts manually when AI changes models.

- [Liquibase](https://www.liquibase.com/community): Manages schema changes for Java, enterprise systems, and multiple environments. It manages changes, not database design.

- [Flyway](https://documentation.red-gate.com/fd/flyway-documentation-138346877.html): Uses versioned SQL scripts for explicit database migrations. Its clarity depends on accurate scripts.

Low-code, internal-tool, and generator platforms may be compared by capability but are not linked: Retool, Appsmith Cloud, ToolJet Cloud, Budibase Cloud, and Jet Admin.

## 07.5 Selection Order

For Java permissions and administration, RuoYi, Jmix, or JHipster can remove substantial groundwork. For Python data and admin products, Django Admin, Django-vue3-admin, DRF, or FastAPI are natural choices. For a traditional web SaaS, Laravel or Rails is often steadier than many small libraries. Do not choose a large scaffold merely for completeness: understandability, removability, editability, and long-term maintenance matter most.
