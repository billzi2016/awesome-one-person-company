# 03. 全栈 SaaS 起步工具

一人公司做 SaaS，最耗时间的通常不是第一版业务功能，而是账号、权限、支付、后台、部署、日志、邮件和升级。全栈 starter 的价值在于把这些重复基础设施先放到一个能运行的仓库里，让你把精力放到真正的产品差异上。选择时不要只看技术栈流行不流行，要看自己能不能长期维护它、能不能看懂它的权限和数据模型、能不能承担它引入的服务成本。

## 03.1 完整 SaaS starter

这一类项目通常已经把认证、数据库、订阅、团队、后台或部署流程接在一起。它们适合从零开始做 Web SaaS，也适合用来学习一个完整产品骨架应该包含什么。风险也很直接：starter 不是你的业务，复制之后仍然要删掉不需要的模块、重写权限边界，并检查支付、邮件和部署配置是否符合自己的项目。

- [Next.js SaaS Starter](https://github.com/nextjs/saas-starter)：这是一个 Next.js、Postgres、Drizzle、Stripe 和 shadcn/ui 组合的 SaaS 起点。它适合想用 React/Next.js 快速搭出登录、团队、订阅和后台页面的人。使用前要先确认支付和环境变量流程，因为这类 starter 很容易在本地跑通、上线时卡在 webhook、密钥和数据库迁移上。

- [BoxyHQ SaaS Starter Kit](https://github.com/boxyhq/saas-starter-kit)：这个项目偏企业 SaaS 起步，围绕 Next.js、认证和企业功能组织代码。它适合需要团队、组织、权限和企业客户基础能力的产品。对一人公司来说，先确认这些企业功能是不是当前阶段真的需要，否则会把早期产品做得过重。

- [Full Stack FastAPI Template](https://github.com/fastapi/full-stack-fastapi-template)：这个模板把 FastAPI、React、SQLModel、PostgreSQL、Docker、GitHub Actions 和 HTTPS 部署放在一起。它适合 Python 开发者做 API 驱动的全栈产品，也适合需要清晰后端接口的项目。它的栈比较完整，开始前要接受 Docker、本地环境和前后端同时维护的复杂度。

- [Apptension SaaS Boilerplate](https://github.com/apptension/saas-boilerplate)：这个 starter 使用 React、Django 和 AWS，目标是提供一套完整 SaaS 基础。它适合想用 Django 后端、React 前端和云部署组合的人。它不是轻量模板，适合认真做产品骨架，不适合只想验证一个很小的页面。

- [Cookiecutter Django](https://github.com/cookiecutter/cookiecutter-django)：Cookiecutter Django 用问答方式生成生产取向的 Django 项目结构。它适合先搭一个稳一点的 Django 后端，再自己接前端、支付和业务模块。它不是完整 SaaS 产品，价值在于项目结构、配置、安全默认值和部署准备。

- [PHP-SaaS](https://github.com/php-saas/php-saas)：PHP-SaaS 是一个 Laravel 方向的 SaaS starter，包含认证、团队、组织、支付、测试和 CI 等基础。它适合熟悉 PHP/Laravel、想少写重复基础设施的人。项目仍处在演进中，采用前要看清版本状态和自己能否跟上后续变更。

- [Electrik](https://electrik.dev/)：Electrik 是 Laravel、Livewire、Tailwind CSS 和 Alpine.js 组合的开源 SaaS starter。它适合喜欢 Laravel 单体体验、希望少维护前后端分离复杂度的人。它能省掉大量通用页面和账户逻辑，但业务数据模型仍然要自己设计。

商业 SaaS starter 可作为对照，但不提供商业链接。MakerKit 偏 Next.js、认证、订阅和团队功能的完整 SaaS 骨架；SaaS Pegasus 偏 Django SaaS 起点；DjangoBlaze 偏 Django 和 Tailwind 组合；Stacktura 偏多技术栈模板选择；Boilerplate Stack 偏快速产品脚手架聚合；ShipFast 偏独立开发者快速上线；SaaS UI Pro 偏 React SaaS 界面和组件套件。

## 03.2 后台管理和快速开发平台

很多一人公司不是先做一个公开 SaaS，而是先做一个内部后台、客户管理、订单管理或运营工具。后台脚手架的优势是把菜单、用户、角色、权限、字典、日志和代码生成先放好，适合做业务管理系统。缺点是它们经常带着强框架结构，后期如果业务模型和权限体系不匹配，迁移成本会很高。

- [RuoYi-Vue](https://github.com/yangzongzhuan/RuoYi-Vue)：RuoYi-Vue 是 Spring Boot、Spring Security、JWT、Vue 和 Element 的前后端分离后台。它适合 Java 方向的一人项目快速搭出权限、菜单、角色、日志和代码生成。使用时要把生成代码和真实业务边界分开，不要让后台模板决定产品模型。

- [RuoYi 官方文档](https://doc.ruoyi.vip/ruoyi-vue/)：这份文档说明 RuoYi-Vue 的模块、前端版本和后端分支。采用 RuoYi 之前应先读文档，确认自己要的是 Vue 2、Vue 3、Spring Boot 2、3 还是 4。版本选错会影响 JDK、构建工具和后续升级。

- [Django-vue3-admin](https://django-vue-admin.com/)：Django-vue3-admin 是 Django 和 Vue 3 组合的快速开发平台，内置权限、菜单、角色、字典、监控和代码生成。它适合 Python/Django 开发者做管理后台或内部业务系统。它提供很多现成功能，但仍要检查插件、生成代码和自己业务逻辑之间的边界。

- [vue-element-admin](https://github.com/PanJiaChen/vue-element-admin)：vue-element-admin 是经典 Vue 后台前端模板，适合学习后台布局、权限路由和管理界面组织。它主要解决前端后台壳子问题，不提供完整后端业务。适合已有后端、只缺后台前端起点的项目。

- [Vben Admin](https://github.com/vbenjs/vue-vben-admin)：Vben Admin 是 Vue 方向的现代后台模板，适合构建权限管理、表格表单和运营后台。它适合需要较完整前端后台体验的人。采用前要确认技术栈版本和组件库习惯是否适合自己维护。

- [SoybeanAdmin](https://github.com/soybeanjs/soybean-admin)：SoybeanAdmin 是 Vue 3、Vite 和 TypeScript 方向的后台模板。它适合想用较新的 Vue 技术栈做管理端的人。它能帮你省掉布局、路由和组件组织时间，但后端权限和数据接口仍要自己接好。

- [Ant Design Pro](https://github.com/ant-design/ant-design-pro)：Ant Design Pro 是 React 方向的企业级后台前端模板。它适合需要仪表盘、表格、表单、权限页面和统一设计语言的管理系统。它偏前端工程和 UI 体系，不会替你设计后端租户、角色和业务权限。

- [Django Admin](https://docs.djangoproject.com/en/stable/ref/contrib/admin/)：Django Admin 是 Django 自带的后台管理能力。它适合快速管理内部数据、模型和基础运营内容。它不适合直接当成面向客户的产品界面，但对早期一人项目来说，能用它少写很多临时后台页面。

- [ActiveAdmin](https://activeadmin.info/)：ActiveAdmin 是 Rails 生态里的后台管理框架。它适合 Rails 项目快速搭内部管理页面。它能很快提供 CRUD 和过滤功能，但复杂业务流程仍然需要自己写页面和权限逻辑。

## 03.3 Web 应用框架和后端骨架

如果 starter 太重，可以直接选一个稳定框架做自己的骨架。框架选择不是信仰问题，而是维护问题：你熟不熟、社区资料够不够、部署方式是否简单、生态里有没有认证、队列、测试和后台工具。一个人项目最好少选自己完全不熟的组合。

- [Next.js](https://nextjs.org/)：Next.js 适合 React 方向的全栈 Web 应用，能同时处理页面、路由、服务端逻辑和部署。它适合内容站、仪表盘、SaaS 前端和部分后端逻辑放在一起的项目。复杂业务仍然要设计清楚数据边界，不能把所有逻辑都塞进页面层。

- [Nuxt](https://nuxt.com/)：Nuxt 是 Vue 方向的全栈框架，适合喜欢 Vue 生态的人做服务端渲染、静态站点和应用页面。它适合内容和应用混合的产品。采用前要确认自己更需要 Vue 的开发体验，还是 React/Next.js 生态里的模板和服务更多。

- [Django](https://www.djangoproject.com/)：Django 是 Python Web 框架，内置 ORM、迁移、认证基础和 Admin。它适合数据模型清楚、后台管理重要、需要稳妥后端的产品。前端很复杂时，可以搭配 Vue、React 或 HTMX，但要避免前后端边界混乱。

- [FastAPI](https://fastapi.tiangolo.com/)：FastAPI 适合 API 优先的 Python 后端，自动生成 OpenAPI 文档，类型提示体验好。它适合 AI 工具、数据服务、内部 API 和前后端分离项目。它不像 Django 那样自带完整后台和业务框架，很多工程约定要自己补齐。

- [Spring Boot](https://spring.io/projects/spring-boot)：Spring Boot 适合 Java/Kotlin 后端，生态成熟，适合权限、业务流程、企业集成和长期维护项目。它适合需要稳定后端和复杂业务的产品。对一人公司来说，它可能比轻量框架更重，除非你本来就熟悉 Java 生态。

- [Laravel](https://laravel.com/)：Laravel 是 PHP 生态里的全栈框架，认证、队列、任务、邮件、数据库和测试体验完整。它适合快速做传统 Web 应用和 SaaS 后端。采用时要接受 PHP/Laravel 的部署和生态习惯。

- [Ruby on Rails](https://rubyonrails.org/)：Rails 适合快速构建数据库驱动的 Web 应用，强调约定和生产力。它适合 CRUD 多、业务流程清楚、需要快速迭代的产品。它的效率来自遵守约定，如果项目大量偏离 Rails 习惯，维护成本会上升。

- [Phoenix Framework](https://www.phoenixframework.org/)：Phoenix 是 Elixir 生态的 Web 框架，适合实时功能、并发连接和长连接体验较多的应用。它适合聊天、协作、仪表盘和事件驱动产品。限制是 Elixir 生态相对小，学习成本要算进去。

- [NestJS](https://nestjs.com/)：NestJS 是 Node.js 后端框架，适合 TypeScript、模块化后端和团队化项目结构。它适合需要清晰模块、依赖注入和 API 层组织的产品。小项目如果只是几条接口，NestJS 可能显得过重。

- [Remix](https://remix.run/)：Remix 适合围绕 Web 标准、表单、加载器和服务端渲染组织应用。它适合重视路由数据流和渐进增强的项目。选择它时要确认自己的部署环境和生态需求是否匹配。

- [SvelteKit](https://svelte.dev/docs/kit/introduction)：SvelteKit 适合用 Svelte 构建全栈 Web 应用。它能让前端代码比较简洁，适合小团队或个人快速做交互页面。限制是生态规模和现成 SaaS 模板相对 React 少。

- [Astro](https://astro.build/)：Astro 适合内容站、文档站、营销页和混合少量交互的产品。它可以和 React、Vue、Svelte 等组件配合。它不适合把复杂后台应用全部塞进去，应用部分通常需要另配框架或 API。

## 03.4 认证、租户和账户模型

SaaS 最早就要想清楚账号模型：个人账号、团队账号、组织、项目、角色、邀请、账单归属到底怎么对应。商业认证平台可以省时间，但也会带来成本、迁移和数据边界问题。开源或自托管方案能提高控制力，但需要自己承担部署和安全维护。

- [Auth.js](https://authjs.dev/)：Auth.js 适合 JavaScript/TypeScript Web 应用处理登录、会话和第三方登录。它常见于 Next.js 项目，能减少自己写 OAuth 流程的工作。使用时要确认 session、数据库适配器和权限模型怎么接到自己的业务表。

- [Better Auth](https://www.better-auth.com/)：Better Auth 是 TypeScript 方向的认证库，目标是提供更灵活的认证基础。它适合想把认证逻辑放在自己应用里，而不是完全交给外部托管平台的人。采用前要看清生态成熟度、适配器和自己框架的集成成本。

- [Keycloak](https://www.keycloak.org/)：Keycloak 是开源身份与访问管理系统，支持单点登录、用户目录和身份协议。它适合企业客户、内部系统或需要自托管身份服务的项目。对早期一人 SaaS 来说，它可能偏重，除非身份管理本身就是关键需求。

- [Ory Kratos](https://www.ory.sh/kratos/)：Ory Kratos 关注身份、注册、登录和账户恢复等流程。它适合需要自托管身份基础设施、但不想从零写登录系统的项目。它不是一个简单组件库，接入前要理解自己的部署、会话和安全边界。

- [Casbin](https://casbin.org/)：Casbin 是权限控制库，可以表达 RBAC、ABAC 等访问控制模型。它适合权限规则复杂、角色和资源关系不断变化的系统。简单项目不必一开始引入，先把资源、角色和操作定义清楚更重要。

- [OpenFGA](https://openfga.dev/)：OpenFGA 用来表达细粒度授权关系，适合组织、团队、项目、文档这类复杂共享权限。它适合协作型 SaaS 或多租户产品。它解决权限判断问题，不替你设计产品中的租户和账单模型。

商业或托管身份平台可作为对照，但不提供商业链接。Clerk 偏 React/Next.js 登录组件和用户管理；Firebase Authentication 偏移动端和快速原型；Auth0 偏通用身份、社交登录和企业 SSO；Supabase Auth 偏 Postgres 生态里的认证；WorkOS 偏企业 SSO、SCIM 和 B2B 集成；Stytch 偏密码less、passkey 和多种登录方式。

## 03.5 数据库、存储和搜索

一人项目早期最怕为了“以后可能需要”引入太多基础设施。数据库先选自己能备份、迁移和查询的；缓存、队列、搜索和对象存储等到真的需要时再加。下面这些工具适合搭 SaaS 基础，但每多一个服务，就多一份监控、升级和故障处理责任。

- [PostgreSQL](https://www.postgresql.org/)：PostgreSQL 是常见的关系型数据库，适合 SaaS 的账户、账单、权限和业务数据。它生态成熟，迁移、备份和托管选择多。对一人公司来说，先把数据模型和备份策略做好，比过早追求复杂架构更重要。

- [MySQL](https://www.mysql.com/)：MySQL 是另一种常见关系型数据库，很多传统 Web 应用和托管环境都支持。它适合已有 MySQL 经验或依赖其生态的项目。选择 MySQL 或 PostgreSQL 时，不要只看热度，要看框架默认支持和自己维护经验。

- [SQLite](https://www.sqlite.org/)：SQLite 是嵌入式数据库，适合本地工具、早期原型、小型后台和单机应用。它部署简单，不需要单独数据库服务。多人 SaaS 或高并发写入场景通常需要更完整的数据库服务。

- [Redis](https://redis.io/)：Redis 常用于缓存、队列、限流和临时状态。它适合提高热点读取和后台任务处理能力。早期项目不要为了显得完整就引入 Redis，只有当缓存或队列需求清楚时再加。

- [Valkey](https://valkey.io/)：Valkey 是 Redis 协议兼容方向的开源数据存储。它适合需要缓存或队列能力、同时关注开源治理的人。使用前要确认托管、客户端和部署环境是否支持。

- [MinIO](https://min.io/)：MinIO 提供 S3 兼容对象存储。它适合自托管文件、图片、备份或私有部署场景。它能减少对托管对象存储的依赖，但你需要自己处理容量、备份和访问控制。

- [Meilisearch](https://www.meilisearch.com/)：Meilisearch 是面向应用搜索的开源搜索引擎。它适合给文档、商品、项目或用户内容加快速搜索。使用时要维护索引同步，否则用户看到的搜索结果会和数据库不一致。

- [Typesense](https://typesense.org/)：Typesense 也是面向应用搜索的开源搜索引擎，适合需要快速检索和较简单运维的项目。它适合产品目录、文档和内容搜索。复杂分析型搜索或大规模日志检索不一定是它的强项。

- [Elasticsearch](https://www.elastic.co/elasticsearch)：Elasticsearch 适合日志、全文搜索和复杂查询场景。它功能强，但运维成本也高。一个人项目只有在数据量、查询复杂度或日志分析需求明确时才值得引入。

商业或托管数据平台可作为对照，但不提供商业链接。Firebase 偏快速原型、实时数据和移动生态；Supabase 偏 Postgres、认证和实时能力；Neon 偏 serverless Postgres；PlanetScale 偏 MySQL 兼容和分支化数据库工作流；Turso 偏分布式 SQLite；MongoDB Atlas 偏托管文档数据库；Algolia 偏托管搜索；Cloudflare R2 偏对象存储和低出口成本；Amazon S3 偏成熟对象存储生态。

## 03.6 支付、订阅和计量

支付不是接一个按钮就结束。SaaS 还要处理订阅状态、试用、取消、退款、发票、税务、webhook、账单归属和权限变化。商业支付平台不可避免会被提到，但这里不放链接；能链接的优先是开源计量、账单和许可证相关项目。

- [Lago](https://github.com/getlago/lago)：Lago 是开源计费平台，适合用量计费、订阅和发票等场景。它适合想把计费逻辑放在自己可控系统里的人。接入前要确认它和自己的支付、会计、税务流程怎么分工。

- [Kill Bill](https://github.com/killbill/killbill)：Kill Bill 是开源订阅计费平台，适合复杂账单、订阅和发票场景。它更偏完整计费系统，不是轻量按钮。早期一人 SaaS 如果只是简单订阅，直接引入可能过重。

- [OpenMeter](https://github.com/openmeterio/openmeter)：OpenMeter 用来做使用量计量，适合按 API 调用、事件、token、存储或席位以外的指标计费。它解决“怎么量”的问题，不直接替你完成收款。适合用量定价已经比较明确的产品。

- [Moesif API Monetization](https://www.moesif.com/docs/api-monetization/overview/)：这份文档讲 API 商业化和用量计费的常见概念。它适合理解 API 产品如何记录用量、同步账单和处理套餐。具体平台是否采用，要看你的 API 是否真的适合按量收费。

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)：OpenAPI 在支付和计量里也有用，因为 webhook、计费用 API 和内部账单接口都需要契约。把接口写清楚，后续改套餐、改事件、改字段时不容易破坏调用方。它不能替代账单系统，只是接口边界。

商业支付和收款平台可作为对照，但不提供商业链接。Stripe 偏开发者 API、订阅和支付生态；Paddle 偏 merchant of record 和软件销售税务处理；Lemon Squeezy 偏数字产品和简单软件销售；Chargebee 偏订阅计费运营；Recurly 偏复杂订阅生命周期；PayPal 偏用户熟悉度和钱包支付；Adyen 偏大型商户、多地区收单和企业支付。

## 03.7 部署、自托管和运维

一人项目要优先选择自己能恢复的部署方式。部署工具再方便，也要知道配置在哪里、数据库怎么备份、日志怎么看、证书怎么续、失败时怎么回滚。早期可以用托管平台省时间；如果选择自托管，就必须把更新、监控和安全补丁算进长期成本。

- [Docker Compose](https://docs.docker.com/compose/)：Docker Compose 适合把应用、数据库、缓存和本地依赖放在一个开发环境里。它能减少“我这里能跑”的问题，也方便以后搬到服务器。生产环境能不能继续用 Compose，要看项目规模和运维能力。

- [Kubernetes](https://kubernetes.io/)：Kubernetes 是容器编排平台，适合服务数量多、需要滚动发布、自动恢复和统一调度的系统。它是很多云上托管 Kubernetes 服务的基础。对一人项目来说，Kubernetes 很强，也很重；只有当部署复杂度、扩展需求或客户环境要求真的需要它时，再把它放进主路径。

- [Coolify](https://coolify.io/)：Coolify 是开源自托管平台，适合在自己的服务器上部署应用、数据库和服务。它适合想减少云平台绑定、又不想手写所有部署脚本的人。自托管不等于免费，服务器、安全和备份仍然归你负责。

- [Dokploy](https://dokploy.com/)：Dokploy 是面向自托管部署的开源平台，可以管理应用、数据库和 Docker 服务。它适合想在 VPS 上较快部署多个小项目的人。使用前要确认备份、升级和故障恢复流程，而不是只看面板能不能点出来。

- [CapRover](https://caprover.com/)：CapRover 提供类似 PaaS 的自托管部署体验。它适合把 Node、Docker 和常见服务部署到自己的服务器上。它能降低部署门槛，但服务器维护、域名、证书和安全更新仍然需要自己管。

- [Dokku](https://dokku.com/)：Dokku 是轻量 PaaS，可以用 Git push 的方式部署应用。它适合单机服务器上的小型应用和原型。它比完整 Kubernetes 简单很多，但也要求你理解服务器、插件和备份。

- [Fly.io LiteFS](https://fly.io/docs/litefs/)：LiteFS 用于 SQLite 复制场景，适合某些轻量应用把 SQLite 带到多区域部署。它适合特定架构，不是通用数据库方案。采用前要确认写入模型和故障切换是否适合你的应用。

- [Caddy](https://caddyserver.com/)：Caddy 是 Web 服务器和反向代理，自动 HTTPS 体验好。它适合小型部署、反向代理和静态文件服务。使用时要把域名、反代规则和安全头写清楚。

- [Traefik](https://traefik.io/traefik/)：Traefik 常用于容器环境下的反向代理和服务发现。它适合 Docker 或微服务较多的部署。配置灵活也意味着复杂度更高，小项目不一定需要。

- [Nginx](https://nginx.org/)：Nginx 是常见 Web 服务器和反向代理。它适合静态资源、反向代理、负载均衡和传统部署。它稳定，但配置细节多，复制配置前要看懂每一段的作用。

商业云平台和托管运行时可作为对照，但不提供商业链接。Vercel 偏 Next.js 和前端部署；Netlify 偏静态站、Jamstack 和表单/函数生态；Render 偏 Web 服务、后台 worker 和数据库的一体托管；Railway 偏快速原型和服务编排；Fly.io 偏全球运行和轻量应用部署；DigitalOcean 偏 VPS、托管数据库和简单云资源；AWS 偏服务覆盖面和成熟企业生态；Google Cloud 偏数据、AI 和托管 Kubernetes；Google Kubernetes Engine 偏生产 Kubernetes 集群；Azure 偏企业客户和 Microsoft 生态；Cloudflare Workers 偏边缘函数和全球低延迟。

## 03.8 选择顺序

一人公司选全栈起点时，先选自己能维护的主框架，再补认证、数据库、后台、支付和部署。能用一个稳定 starter 覆盖 70% 基础工作时，可以直接从 starter 开始；如果 starter 太重，就选框架加少量明确工具。最差的做法是同时接入多个模板、多个认证系统和多个部署方式，最后业务还没写，基础设施已经互相打架。
