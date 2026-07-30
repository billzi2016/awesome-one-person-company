# 07. 后端脚手架

后端脚手架解决的是“别从用户、角色、菜单、权限、日志、代码生成和基础 CRUD 重新造轮子”。一人公司做后台、内部系统或 B2B SaaS 时，这类工具能省很多时间。它们也会把项目结构、权限模型、数据库访问和前端后台一起带进来；如果你看不懂生成的代码，后面 AI 再改，只会把复杂度堆得更高。

## 07.1 Java 和 Spring Boot 快速开发

Java 生态的脚手架通常更重，但也更适合权限、审计、流程、后台管理和长期维护。它适合熟悉 Spring Boot、需要企业客户或内部系统的人。一个人项目采用这类框架时，要先确认 JDK、Spring Boot 版本、前端版本和许可证，别只因为“功能全”就把整个企业后台搬进来。

- [RuoYi-Vue](https://github.com/yangzongzhuan/RuoYi-Vue)：RuoYi-Vue 是 Spring Boot、Spring Security、JWT、Vue 和 Element 组合的前后端分离权限管理系统。它适合 Java 一人项目快速获得用户、角色、菜单、部门、字典、日志、定时任务和代码生成能力。使用时要先选清 Spring Boot 2、3、4 和 Vue 2、Vue 3 版本，不要让版本分支混在一起。

- [RuoYi-Vue 文档](https://doc.ruoyi.vip/ruoyi-vue/)：这份文档解释 RuoYi-Vue 的模块、部署、权限和代码生成。真正采用 RuoYi 前应该先读文档，而不是只复制仓库。它能帮你判断哪些模块保留、哪些模块删除，以及生成代码怎么接进真实业务。

- [RuoYi-Vue-Plus](https://gitee.com/dromara/RuoYi-Vue-Plus)：RuoYi-Vue-Plus 是 Dromara 社区维护的 RuoYi 增强方向项目，常见于希望在 RuoYi 基础上获得更多工程化能力的人。它适合已经接受 RuoYi 结构、但需要更现代或更完整后端能力的项目。采用前要看清它的许可证、版本依赖和与原版 RuoYi 的差异。

- [JHipster](https://www.jhipster.tech/)：JHipster 是生成现代 Web 应用和微服务架构的平台，支持 Spring Boot，也支持多种前端和部署选项。它适合想一次生成较完整全栈应用、并且能接受生成器工作流的人。它很强，但也很重；一人项目如果只是做一个简单后台，JHipster 可能超过实际需要。

- [JHipster 创建应用文档](https://www.jhipster.tech/creating-an-app/)：这份文档说明如何通过问答生成应用。它适合采用前理解 JHipster 会问哪些架构问题，比如数据库、认证、缓存、测试和前端选择。不要随手选默认值，因为这些选择会进入项目结构和后续维护成本。

- [Jmix](https://www.jmix.io/framework/)：Jmix 是基于 Spring 的业务应用开发平台，适合后台、企业应用、B2B/B2G 系统和复杂数据管理。它适合 Java/Kotlin 开发者用一个技术栈完成数据模型、业务逻辑和 UI。它的优势是业务应用能力完整，限制是学习成本和平台结构都比普通 Spring Boot 项目更高。

- [Jmix Admin Panels](https://www.jmix.io/admin-panels/)：Jmix 的 Admin Panels 方向适合从数据库、领域模型或 OpenAPI schema 生成管理界面。它适合内部系统、运营后台和企业数据管理。采用前要确认你要的是 Java 平台级方案，而不是简单 CRUD 页面。

- [Spring Initializr](https://start.spring.io/)：Spring Initializr 用来生成 Spring Boot 项目骨架。它适合从干净的 Spring 项目开始，按需选择 Web、Security、Data、Actuator 等依赖。它不是业务脚手架，不会给你生成用户、角色和后台页面。

- [Spring Boot](https://spring.io/projects/spring-boot)：Spring Boot 是 Java 后端的基础框架，适合长期维护、复杂业务和企业集成。它适合有 Java 经验的人做稳定后端。它不是快速后台模板，本身更像底座，权限、后台和业务模块需要自己组合。

商业 Java 低代码或企业平台可作为对照，但不提供商业链接。OutSystems 偏企业低代码应用交付；Mendix 偏业务应用建模和企业流程；Oracle APEX 偏 Oracle 数据库上的 Web 应用；Salesforce Platform 偏 CRM 生态里的业务对象、流程和应用扩展。

## 07.2 Django 和 Python 后台

Python 方向的后端脚手架适合数据应用、内部工具、AI 产品后台和需要快速建管理端的项目。Django 的优势是 Admin、ORM、迁移和生态稳定；FastAPI 的优势是 API 清晰、类型体验好。选 Python 方案时，要看后台管理和 API 哪个更重要。

- [Django Admin](https://docs.djangoproject.com/en/stable/ref/contrib/admin/)：Django Admin 是 Django 自带的模型后台。它适合内部管理、早期运营、数据修正和快速 CRUD。它不适合直接当成面向客户的产品界面，但能让一人项目少写很多临时后台页面。

- [Django-vue3-admin](https://django-vue-admin.com/)：Django-vue3-admin 是 Django 和 Vue 3 组合的快速开发平台，内置菜单、角色、用户、字典、监控、代码生成和权限控制。它适合 Python 开发者快速搭管理系统。采用前要看清插件市场、生成代码和业务逻辑边界，避免项目完全被模板结构绑住。

- [Django REST framework](https://www.django-rest-framework.org/)：DRF 是 Django 生态常用 API 框架，适合给 Web 前端、移动端或第三方系统提供 REST API。它适合已有 Django 数据模型、需要认证、序列化、权限和分页的人。它不生成完整后台前端，但能把后端 API 做得更稳。

- [Django Ninja](https://django-ninja.dev/)：Django Ninja 用类型提示和 OpenAPI 风格组织 Django API。它适合喜欢 FastAPI 开发体验、但又想保留 Django ORM 和 Admin 的项目。采用时要明确它负责 API 层，后台和业务权限仍然按 Django 体系设计。

- [Cookiecutter Django](https://github.com/cookiecutter/cookiecutter-django)：Cookiecutter Django 用问答生成生产取向的 Django 项目结构。它适合从标准化目录、配置、安全默认值和部署准备开始。它不是完整 SaaS 后台，需要自己补业务模块、支付和组织权限。

- [Wagtail](https://wagtail.org/)：Wagtail 是基于 Django 的 CMS，适合内容管理、营销站、出版流程和需要编辑体验的项目。它适合内容驱动产品或需要非技术人员维护页面的业务。它不是通用业务后台，复杂 SaaS 权限和计费仍要单独设计。

- [FastAPI](https://fastapi.tiangolo.com/)：FastAPI 适合 API 优先的 Python 后端，自动生成 OpenAPI 文档。它适合 AI 工具、数据服务、内部 API 和前后端分离产品。它没有 Django 那样完整的 Admin 和业务结构，后台、认证和迁移约定要自己选。

- [Full Stack FastAPI Template](https://github.com/fastapi/full-stack-fastapi-template)：这个模板把 FastAPI、React、SQLModel、PostgreSQL、Docker 和 CI 放在一起。它适合 Python 开发者从完整全栈骨架开始。它比单独 FastAPI 重，采用前要确认自己愿意维护前后端、容器和部署配置。

商业 Python/Django SaaS starter 可作为对照，但不提供商业链接。SaaS Pegasus 偏 Django SaaS 的账户、订阅和项目骨架；DjangoBlaze 偏 Django、Tailwind 和快速 SaaS 起步。

## 07.3 Laravel、Rails、Phoenix 和 Node 后端

这些框架适合从业务模型直接写产品，而不是先搭一堆平台。Laravel 和 Rails 的优势是约定多、效率高；Phoenix 适合实时和并发；NestJS 适合 TypeScript 后端结构化。一个人选择时，熟悉度比“哪个更火”重要。

- [Laravel](https://laravel.com/)：Laravel 是 PHP 生态的全栈框架，覆盖路由、ORM、队列、邮件、任务、认证和测试。它适合传统 Web 应用、SaaS 后端和内部系统。它的生态完整，但要接受 PHP/Laravel 的部署和项目组织方式。

- [Laravel Breeze](https://laravel.com/docs/starter-kits#laravel-breeze)：Laravel Breeze 是轻量认证 starter，适合快速获得登录、注册、密码重置和基础前端。它适合想从简单账户系统开始的 Laravel 项目。它不是完整 SaaS starter，团队、订阅和复杂权限要自己补。

- [Laravel Jetstream](https://jetstream.laravel.com/)：Jetstream 提供更完整的 Laravel 应用起点，包括认证、团队等能力。它适合需要团队功能、账户管理和较完整应用骨架的人。采用前要确认前端栈和团队模型是否符合自己的产品。

- [Ruby on Rails](https://rubyonrails.org/)：Rails 适合快速构建数据库驱动的 Web 应用，强调约定和生成器。它适合 CRUD、后台、客户门户和传统 SaaS。它的效率来自遵守 Rails 约定，过度偏离会降低收益。

- [Rails Guides](https://guides.rubyonrails.org/)：Rails Guides 是 Rails 官方学习和参考入口。采用 Rails 前先读 routing、Active Record、security 和 testing 相关章节，能少踩很多坑。不要只靠生成器创建文件而不理解约定。

- [Phoenix Framework](https://www.phoenixframework.org/)：Phoenix 是 Elixir 生态的 Web 框架，适合实时功能、并发连接和事件驱动产品。它适合协作工具、聊天、仪表盘和需要稳定长连接的产品。限制是 Elixir 生态学习成本较高。

- [NestJS](https://nestjs.com/)：NestJS 是 TypeScript 后端框架，提供模块、控制器、服务、依赖注入和测试结构。它适合 Node.js 后端、API 服务和需要结构化工程的团队或个人项目。小项目如果只有少量接口，NestJS 可能显得过重。

- [AdonisJS](https://adonisjs.com/)：AdonisJS 是 Node.js 生态的 MVC 框架，提供路由、ORM、认证、验证和测试等能力。它适合想用 TypeScript/Node 做传统后端的人。采用前要确认生态和托管方式是否匹配自己的项目。

- [RedwoodJS](https://redwoodjs.com/)：RedwoodJS 是全栈 JavaScript/TypeScript 框架，围绕 React、GraphQL 和数据库组织应用。它适合想用一个框架处理前后端和数据层的人。它的工作流有自己的约定，适合接受框架整体方式的项目。

商业 Rails/Laravel starter 可作为对照，但不提供商业链接。Jumpstart Pro 偏 Rails SaaS 起步；Laravel Spark 偏 Laravel 订阅和账单；Wave 偏 Laravel SaaS 基础应用；Gravity 偏 Rails 产品脚手架。

## 07.4 业务模块和代码生成

代码生成能省重复 CRUD，但生成器不是产品经理。字段、权限、流程、审计、导入导出和异常处理都要自己设计。一个人项目可以用生成器先把骨架跑起来，但要尽快把核心业务代码从模板代码里分离出来。

- [MyBatis-Plus](https://baomidou.com/)：MyBatis-Plus 是 MyBatis 的增强工具，常用于 Java 后端快速写 CRUD、分页和条件查询。它适合 Spring Boot 后台和企业系统。使用时要控制自动生成和业务 SQL 的边界，复杂查询仍要认真审查。

- [MyBatis Generator](https://mybatis.org/generator/)：MyBatis Generator 根据数据库表生成 Java 对象和 mapper。它适合老式 Java 项目或需要从现有表结构快速起步的场景。生成后不能不看代码，表结构问题会直接反映到代码里。

- [OpenAPI Generator](https://openapi-generator.tech/)：OpenAPI Generator 可以从接口契约生成服务端骨架、客户端 SDK 或文档。它适合 API 契约先行的项目。契约写错时，生成代码也会跟着错，所以要先审接口规格。

- [Prisma](https://www.prisma.io/)：Prisma 是 TypeScript 生态的数据访问工具，提供 schema、迁移和类型安全客户端。它适合 Node/TypeScript 后端和全栈项目。它能让 AI 更容易理解数据模型，但复杂 SQL 和迁移策略仍要人工把关。

- [Drizzle ORM](https://orm.drizzle.team/)：Drizzle 是 TypeScript ORM，强调 SQL 风格和类型安全。它适合 Next.js、Node 和轻量后端。采用时要确认团队是否更喜欢接近 SQL 的写法，而不是 Active Record 风格。

- [SQLAlchemy](https://www.sqlalchemy.org/)：SQLAlchemy 是 Python 生态成熟 ORM 和 SQL toolkit。它适合 FastAPI、脚本、数据服务和复杂查询。它能力强，但学习曲线比简单 ORM 更高。

- [Alembic](https://alembic.sqlalchemy.org/)：Alembic 是 SQLAlchemy 生态常用数据库迁移工具。它适合管理 schema 变更和版本化迁移。用 AI 改数据模型时，迁移脚本必须人工审查，否则生产数据库风险很大。

- [Liquibase](https://www.liquibase.com/community)：Liquibase 管理数据库 schema 变更，适合 Java、企业系统和多环境发布。它适合需要可审查、可回滚数据库变更的项目。它不能替代数据库设计，只是变更管理工具。

- [Flyway](https://documentation.red-gate.com/fd/flyway-documentation-138346877.html)：Flyway 用版本化 SQL 脚本管理数据库迁移。它适合简单直接的数据库变更流程。它的优点是清晰，缺点是所有迁移脚本都要自己写准确。

商业低代码、内部工具和生成器可作为对照，但不提供商业链接。Retool 偏内部工具和数据后台；Appsmith Cloud 偏开源低代码的托管版本；ToolJet Cloud 偏内部应用和工作流；Budibase Cloud 偏表单、审批和内部系统；Jet Admin 偏数据库和 API 上的管理后台。

## 07.5 选择顺序

如果你熟 Java、要做权限和后台，RuoYi、Jmix 或 JHipster 能省很多基础工作。如果你熟 Python、产品偏数据和后台，Django Admin、Django-vue3-admin、DRF 或 FastAPI 更自然。如果你要快速做传统 Web SaaS，Laravel 或 Rails 往往比拼一堆小库更稳。不要为了“全”引入大型脚手架；能看懂、能删、能改、能长期维护，才是一人公司最重要的后端选择标准。
