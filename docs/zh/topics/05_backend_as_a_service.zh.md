# 05. 后端即服务

Backend as a Service 的核心价值，是把认证、数据库 API、文件、实时订阅、函数和后台管理这些通用能力先搭起来。它适合一人公司快速验证产品，尤其适合前端能力强、但不想从零写后端基础设施的人。风险也很明显：越早依赖某个平台的权限、函数、实时和存储模型，后面迁移越贵。选 BaaS 时要先问清楚数据能不能导出、权限规则能不能审查、生产环境怎么备份、出了问题谁负责。

## 05.1 什么时候适合用 BaaS

BaaS 适合需求还在验证、数据模型不复杂、主要工作是把前端体验和用户流程跑起来的阶段。它能把登录、CRUD、文件上传、实时更新和后台管理的时间压下来。它不适合把核心业务规则全部藏在平台配置里；如果权限、计费、审计或合规是产品核心，就要更谨慎地决定哪些放进 BaaS，哪些留在自己的后端里。

- 原型阶段可以用 BaaS 快速跑通登录、数据表、文件和基本 API。这样能更快验证用户是否真的需要这个产品。限制是原型里的权限和数据结构不能随便带进生产环境，正式上线前必须重新审查。

- 内部工具和轻量后台适合用 BaaS 管理数据、表单、文件和简单权限。它能让一个人少写很多后台 CRUD。限制是业务流程一旦复杂，平台自动生成的 API 和权限规则可能不够表达真实需求。

- 面向客户的 SaaS 可以用 BaaS 起步，但要提前想好租户、组织、计费归属和数据隔离。BaaS 能省基础设施时间，不能替你设计多租户模型。早期偷懒会在企业客户、权限审计和迁移时还回来。

## 05.2 开源 BaaS 平台

开源 BaaS 的好处是能本地运行、看源码、保留一定迁移空间。它们适合想减少平台绑定，又希望快速获得认证、数据库 API、文件和后台能力的人。代价是你要自己处理部署、升级、备份、安全补丁和生产故障。

- [Appwrite](https://github.com/appwrite/appwrite)：Appwrite 是开源 BaaS，提供认证、数据库、存储、函数、消息和实时能力。它适合 Web、移动端和快速原型，尤其适合不想从零拼认证和文件系统的项目。采用前要确认它的数据模型、权限规则和部署方式是否适合长期维护。

- [PocketBase](https://github.com/pocketbase/pocketbase)：PocketBase 是一个 Go 写的单文件实时后端，内置 SQLite、用户管理、文件、实时订阅、Admin UI 和 REST 风格 API。它非常适合小项目、内部工具、原型和自托管轻量应用。限制是它仍在 v1.0 前的活跃开发阶段，长期兼容性和复杂生产场景要谨慎评估。

- [Nhost](https://github.com/nhost/nhost)：Nhost 是开源 Firebase 替代方向的平台，基于 PostgreSQL 和 Hasura 提供 GraphQL、认证、存储和函数能力。它适合喜欢 GraphQL、SQL 和较完整后端平台的人。使用时要理解 Hasura 权限模型，否则很容易把权限写得看似能跑、实际难审查。

- [Parse Platform](https://github.com/parse-community/parse-server)：Parse Server 是开源 BaaS 后端，适合需要对象存储、用户、权限、云函数和移动端 SDK 的项目。它对移动应用和快速原型仍有价值。采用前要看清生态活跃度、部署方式和自己是否愿意沿用 Parse 的数据模型。

- [Conduit](https://getconduit.dev/)：Conduit 是自托管模块化 BaaS，覆盖认证、数据库、存储、实时聊天和通信等模块。它适合想在自己服务器上组装后端能力的人。它的优势是模块化，限制是仍要承担自托管运维和模块间配置复杂度。

- [Solobase](https://solobase.lomtechnology.com/)：Solobase 定位为自托管 Supabase 替代，提供认证、PostgreSQL API、文件存储和实时能力。它适合想要类似 Supabase 的开发体验、但希望放在自己服务器上的项目。采用前要重点看项目成熟度、社区规模和迁移风险。

商业或托管 BaaS 可作为对照，但不提供商业链接。Firebase 偏移动端、实时数据和快速原型；Supabase 偏 Postgres、认证、存储和实时能力；Backendless 偏可视化后端、数据库和移动应用后端；Convex 偏实时应用后端和函数式数据模型；AWS Amplify 偏 AWS 生态里的前后端集成；8base 偏 GraphQL 后端和低代码后台。

## 05.3 数据库即 API 和 Headless CMS

有些项目不需要完整 BaaS，只需要把数据库、内容模型或后台数据快速变成 API。这类工具适合内容管理、内部运营、客户门户和轻量业务系统。它们能节省后台和 API 时间，但权限、数据模型和发布流程仍然要认真设计。

- [Directus](https://github.com/directus/directus)：Directus 可以连接 SQL 数据库，并基于表结构生成 REST、GraphQL API 和后台界面。它适合已有数据库、需要内容管理或运营后台的项目。要注意它使用 BSL 许可证和额外使用授权，正式商用前必须确认自己的收入、资金和使用条件是否符合许可要求。

- [Directus API 文档](https://docs.directus.io/reference/introduction)：这份文档说明 Directus 的 REST 和 GraphQL API 如何围绕数据库结构生成。它适合接入前理解认证、权限和接口形态。Directus 的 API 会随你的 schema 和权限变化，不能把示例接口直接当成固定公共契约。

- [Strapi](https://strapi.io/)：Strapi 是开源 Headless CMS，可以用可视化方式建内容类型，并生成 REST 和 GraphQL API。它适合内容驱动产品、营销站、知识库、目录和需要编辑后台的项目。它是 CMS 和内容框架，不应该被误用成所有业务逻辑的通用后端。

- [Strapi 文档](https://docs.strapi.io/)：Strapi 文档覆盖安装、Content-Type Builder、Admin Panel、API 和插件扩展。采用 Strapi 前应先看文档，确认内容模型、权限和部署方式。它能快速建 API，但复杂业务仍然要写自定义控制器、服务或外部后端。

- [Hasura GraphQL Engine](https://github.com/hasura/graphql-engine)：Hasura 可以把 PostgreSQL 等数据源变成实时 GraphQL API，并提供权限规则和事件能力。它适合 GraphQL 优先、数据模型比较清楚的产品。权限规则必须认真写和测试，否则自动 API 会把错误暴露得更快。

- [PostGraphile](https://www.graphile.org/postgraphile/)：PostGraphile 根据 PostgreSQL schema 自动生成 GraphQL API。它适合把数据库设计作为后端契约中心的项目。它要求你愿意认真维护数据库 schema、权限和迁移，而不是把数据库当成随便改的表格。

- [NocoDB](https://github.com/nocodb/nocodb)：NocoDB 把数据库变成类似电子表格的协作界面，并提供 API 能力。它适合内部数据管理、运营表、轻量 CRM 和原型。它很适合把表格结构化，但复杂业务流程仍然需要单独实现。

- [Directus MCP Server](https://docs.directus.io/guides/extensions/mcp.html)：Directus 的 MCP 能让代理通过受控接口访问 Directus 数据。它适合把内容后台接入 AI 工作流。使用时要特别注意权限范围，避免代理拿到超过任务需要的数据。

## 05.4 实时、函数和后台任务

很多 BaaS 都会提供实时订阅、serverless functions、webhook 和定时任务。它们很适合聊天、通知、状态更新、文件处理和第三方集成。问题是这些逻辑一旦分散在平台函数、数据库触发器和前端代码里，调试会变难；一人项目要把事件来源、失败重试和日志位置写清楚。

- [Socket.IO](https://socket.io/)：Socket.IO 用于实时双向通信，适合聊天、协作状态、通知和低延迟交互。它不是 BaaS，但常用于补齐实时能力。自建实时服务时要考虑连接数、断线重连、鉴权和横向扩展。

- [Mercure](https://mercure.rocks/)：Mercure 是基于 Server-Sent Events 的实时更新协议和 hub。它适合向浏览器推送资源更新、通知和状态变化。相比 WebSocket，它更适合服务端到客户端的单向实时推送。

- [GraphQL Subscriptions](https://graphql.org/learn/subscriptions/)：GraphQL Subscriptions 用来把实时事件放进 GraphQL 模型。它适合已经使用 GraphQL 的项目，让客户端按订阅接收变化。它会增加服务端连接和权限复杂度，不应该为了“实时”两个字随便引入。

- [Temporal](https://temporal.io/)：Temporal 是工作流和长任务编排平台，适合需要可靠重试、状态持久化和跨服务流程的任务。它适合支付后处理、邮件队列、导入导出、审批流和多步骤自动化。它比普通队列重，只有当任务失败恢复真的重要时才值得引入。

- [Hatchet](https://github.com/hatchet-dev/hatchet)：Hatchet 是开源后台任务和工作流系统，适合把异步任务、重试、调度和工作流可视化管理起来。它适合需要比简单 cron 更可靠的项目。采用前要确认自己是否真的需要独立任务平台，而不是先用框架自带队列。

- [Trigger.dev](https://github.com/triggerdotdev/trigger.dev)：Trigger.dev 是开源后台任务平台，适合把长任务、定时任务和外部 API 集成写成可追踪流程。它适合 AI 任务、webhook 后处理和重复自动化。它能改善可观测性，但也会引入一个新的运行平台。

商业函数和实时平台可作为对照，但不提供商业链接。Firebase Realtime Database 偏实时同步和移动应用；Firestore 偏文档数据库和离线同步；Supabase Realtime 偏 Postgres 变更订阅；Convex Functions 偏实时后端函数；Cloudflare Workers 偏边缘函数和低延迟 API；Vercel Functions 偏前端项目旁边的 serverless API。

## 05.5 文件、对象存储和媒体

BaaS 往往把文件上传当成基础能力，但文件系统最容易被低估。你要知道文件放在哪里、谁能访问、怎么生成临时链接、怎么删除、怎么备份、怎么处理病毒扫描和版权风险。早期可以用平台存储省时间，但数据所有权和迁移路径要先想清楚。

- [MinIO](https://min.io/)：MinIO 是 S3 兼容对象存储，适合自托管文件、图片、备份和私有部署。它可以和很多 SDK、上传工具和后端服务配合。自托管 MinIO 时，容量、权限、备份和公开访问规则都要自己负责。

- [SeaweedFS](https://github.com/seaweedfs/seaweedfs)：SeaweedFS 是分布式存储系统，适合文件数量多、需要对象存储或文件系统接口的场景。它偏基础设施，不是轻量上传组件。一个人项目只有在文件规模或私有部署要求明确时才考虑。

- [tus](https://tus.io/)：tus 是可恢复文件上传协议，适合大文件、移动网络和容易中断的上传场景。它解决的是上传可靠性问题，不负责文件权限、扫描和存储生命周期。需要大文件上传时，比自己手写断点续传更稳。

- [Uppy](https://uppy.io/)：Uppy 是前端文件上传库，支持多来源选择、进度、断点续传和插件。它适合需要较完整上传体验的 Web 应用。它只处理上传体验，后端仍要负责鉴权、存储和文件安全。

商业对象存储和媒体平台可作为对照，但不提供商业链接。Amazon S3 偏成熟对象存储生态；Cloudflare R2 偏低出口成本和边缘生态；Google Cloud Storage 偏 Google Cloud 数据和计算集成；Azure Blob Storage 偏 Azure 企业环境；UploadThing 偏开发者友好的文件上传；Cloudinary 偏图片管理和转换；Mux 偏视频处理、播放和分析。

## 05.6 选择顺序

如果只是验证一个前端产品，先用托管 BaaS 或轻量开源 BaaS 跑通登录、数据和文件。如果产品的数据模型会成为核心资产，优先选能导出数据、能看懂权限规则、能自托管或迁移的方案。如果已经有自己的后端，不要为了赶潮流再塞一个 BaaS；可以只用 Directus、Strapi、Hasura 或 NocoDB 解决内容、后台或自动 API 的局部问题。BaaS 省的是基础设施时间，不是架构判断。
