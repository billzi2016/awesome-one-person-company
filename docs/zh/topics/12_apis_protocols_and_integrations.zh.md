# 12. API、协议与集成

API 是一人公司把产品接到外部世界的方式。公开 API、内部 API、Webhook、OAuth 授权、第三方集成、自动化平台和代理工具调用，本质上都在问同一个问题：谁可以用什么方式调用你的系统，调用失败时怎么恢复，字段变更后谁会受影响。API 一旦被客户或自动化流程依赖，就不能再像内部函数一样随便改。

## 12.1 API 规格和数据契约

先写契约，再写实现，能减少前后端、SDK、文档和 AI 代理之间的误解。规格不是为了显得正式，而是为了让请求、响应、错误、版本和鉴权都能被审查。一个人做项目时，API 规格还能帮你几个月后看懂自己为什么这样设计。

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)：OpenAPI 用来描述 HTTP API 的路径、方法、参数、请求体、响应和认证方式。它适合 REST API、客户集成、SDK 生成和接口文档。写 OpenAPI 时要把错误响应和权限失败也写进去，不要只写成功路径。

- [JSON Schema](https://json-schema.org/)：JSON Schema 用来约束 JSON 数据结构。它适合接口 payload、配置文件、Webhook 事件和结构化数据校验。它不能表达所有业务规则，但能减少字段类型、必填项和枚举值上的歧义。

- [AsyncAPI](https://www.asyncapi.com/)：AsyncAPI 用来描述事件驱动和异步 API，比如消息队列、事件流和发布订阅。它适合 webhook、Kafka、MQTT、NATS 和长任务事件。事件系统最容易变成口头约定，AsyncAPI 能把事件名称、payload 和消费者关系写下来。

- [GraphQL](https://graphql.org/)：GraphQL 用 schema 描述查询和变更，客户端可以按需请求字段。它适合数据关系复杂、前端需要灵活查询的产品。它也会带来权限、性能和 N+1 查询问题，需要配合复杂度限制和审查。

- [gRPC](https://grpc.io/)：gRPC 使用 Protocol Buffers 定义服务和消息，适合内部服务、高性能 RPC 和多语言后端。它适合微服务、基础设施和强类型接口。面向浏览器或第三方开发者时，REST/OpenAPI 往往更容易接入。

- [Protocol Buffers](https://protobuf.dev/)：Protocol Buffers 是结构化数据序列化格式，常和 gRPC 一起使用。它适合跨语言服务和需要稳定消息格式的系统。字段编号和兼容性规则要谨慎维护，不能像 JSON 一样随手改字段。

- [OpenAPI Generator](https://openapi-generator.tech/)：OpenAPI Generator 可以从 OpenAPI 契约生成客户端、服务端骨架和文档。它适合减少重复 SDK 和样板代码。契约写错时，生成物也会错，所以它应该放在接口审查之后使用。

- [Redocly CLI](https://redocly.com/docs/cli/)：Redocly CLI 可以 lint、bundle 和检查 OpenAPI 文档。它适合把 API 文档纳入 CI。对一人项目来说，它能避免接口文档长期漂移，但规则需要按实际项目调整。

商业 API 文档和协作平台可作为对照，但不提供商业链接。Stoplight 偏 API 设计、文档和协作；ReadMe 偏开发者文档和 API onboarding；Postman 偏 API 调试、collection 和团队协作；SwaggerHub 偏 OpenAPI 设计和治理；Mintlify 偏开发者文档站体验。

## 12.2 Webhook 和事件集成

Webhook 是最常见的系统集成方式，也是最容易出错的方式。发送方要签名、重试、记录事件；接收方要验证签名、处理幂等、保存原始事件并能重放。不能只写一个 POST endpoint 就算完成了集成。

- [Standard Webhooks](https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md)：Standard Webhooks 定义 webhook 签名、时间戳和 idempotency header 的通用做法。它适合设计自己的 webhook 发送和接收规则。即使不完全采用，也应该借它检查签名验证、重放防护和重复事件处理。

- [CloudEvents](https://cloudevents.io/)：CloudEvents 提供统一事件格式，适合跨系统传递事件。它适合 webhook、消息队列、审计日志和用量计费事件。采用时要先定义业务事件类型，不能只把所有事件都叫 update。

- [Webhooks.fyi](https://webhooks.fyi/)：Webhooks.fyi 汇总 webhook 设计、签名、重试、幂等和开发者体验资料。它适合在公开 webhook 前检查设计。一个人项目可以先照着它列出最小 webhook 规范，避免后期客户集成很难维护。

- [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110)：RFC 9110 是 HTTP 语义基础，适合查方法、状态码、幂等性和缓存语义。设计 API 和 webhook 时，HTTP 方法和业务后果要一致。把会创建账单的操作做成可重复 GET，会给后续集成埋雷。

- [RFC 7807 Problem Details](https://www.rfc-editor.org/rfc/rfc7807)：Problem Details 定义 HTTP API 错误响应格式。它适合统一错误码、错误消息和调试信息。客户集成 API 时，清楚的错误结构比“请求失败”有用得多。

- [Svix webhook guides](https://www.svix.com/resources/webhook-best-practices/)：这类 webhook 实践资料适合理解重试、签名、事件类型和端点管理。具体平台可不采用，但设计思路可以参考。正式页面仍应优先写自己的事件契约。

商业 webhook 和事件平台可作为对照，但不提供商业链接。Svix 偏 webhook 发送、签名、重试和消费者门户；Hookdeck 偏 webhook 接收、调试和事件网关；ngrok 偏本地开发调试和公网隧道；Pipedream 偏事件触发自动化和集成脚本。

## 12.3 认证授权和 API 安全

API 不是登录之后就安全。公开 API 要处理 token、scope、速率限制、撤销、审计和客户隔离；内部 API 也要处理服务间身份和最小权限。AI 代理接入工具时，这些边界更重要，因为代理会以机器速度调用接口。

- [OAuth 2.0](https://www.rfc-editor.org/rfc/rfc6749)：OAuth 2.0 用于授权第三方应用访问资源。它适合外部集成、客户授权和 API 访问控制。它本身不等于用户登录协议，登录场景通常还要看 OpenID Connect。

- [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)：OIDC 在 OAuth 2.0 之上处理用户身份。它适合单点登录、第三方身份提供方和企业客户集成。接入时要处理 redirect URI、client secret、token 生命周期和退出登录。

- [JWT](https://www.rfc-editor.org/rfc/rfc7519)：JWT 常用于访问令牌和身份声明。它适合跨服务传递有限声明。过期、撤销、密钥轮换和权限变化都要设计清楚，不能把长期权限永久塞进 token。

- [API Keys](https://cloud.google.com/docs/authentication/api-keys)：API key 常用于简单服务端到服务端调用。它容易发放，也容易泄露。适合低风险或早期集成，高权限操作最好用更细的 scope、签名或 OAuth。

- [OWASP API Security Top 10](https://owasp.org/API-Security/)：OWASP API Security Top 10 总结常见 API 安全风险。它适合设计 API 审查清单，尤其是对象级授权、认证错误、资源消耗和批量分配。API 上线前至少要对照一次。

- [OpenFGA](https://openfga.dev/)：OpenFGA 用关系模型处理细粒度授权。它适合组织、项目、文档和共享资源复杂的 API。它解决权限判断，不替代认证和 API 网关。

商业 API 安全和访问控制平台可作为对照，但不提供商业链接。Okta 偏企业身份和 API 登录；Auth0 偏应用身份和 OAuth/OIDC；WorkOS 偏 B2B SSO、SCIM 和企业集成；Aserto 偏云原生授权；Permit.io 偏应用权限和策略管理。

## 12.4 API Gateway 和管理平台

当 API 从一个后端变成多个服务，或者需要统一鉴权、限流、日志、路由和开发者入口时，就会用到 API Gateway。早期项目不一定需要 gateway，但公开 API、AI API 或多服务系统很快会需要一个统一入口。gateway 不能修复糟糕的接口设计，只能把流量治理放到入口层。

- [Kong Gateway](https://github.com/Kong/kong)：Kong 是开源 API 和 AI Gateway，支持路由、负载均衡、认证、插件和 Kubernetes。它适合微服务、API 入口和需要插件扩展的系统。它功能强，采用前要明确是否真的需要 gateway，而不是简单反向代理。

- [Kong Docs](https://docs.konghq.com/)：Kong 文档覆盖 Gateway、插件、decK、Ingress Controller 和服务网格等内容。采用 Kong 前应先看核心概念，确认 service、route、consumer、plugin 的关系。配置漂移要用声明式配置或 Git 管理。

- [Tyk Gateway](https://github.com/TykTechnologies/tyk)：Tyk 是开源 API Gateway，支持 REST、GraphQL、TCP 和 gRPC。它适合需要认证、限流、配额、分析和多协议入口的项目。它可以自托管，但控制面、仪表盘和企业能力要看版本边界。

- [Gravitee API Management](https://github.com/gravitee-io/gravitee-api-management)：Gravitee 是开源 API Management 平台，强调 API 生命周期、管理、发布和安全。它适合同步 API 和异步 API 都需要治理的系统。它比单纯 gateway 更偏管理平台，采用前要确认是否需要开发者门户和治理能力。

- [Gravitee 文档](https://documentation.gravitee.io/apim)：这份文档解释 Gravitee APIM 的核心概念、策略、gateway 和生命周期管理。它适合评估是否要把 API 作为产品来管理。普通内部服务不一定需要这么完整的平台。

- [KrakenD](https://www.krakend.io/)：KrakenD 是高性能 API Gateway，适合聚合多个后端 API、做协议转换和统一入口。它适合需要把多个服务组合成前端友好 API 的场景。采用时要注意配置复杂度和调试方式。

- [Apache APISIX](https://apisix.apache.org/)：Apache APISIX 是开源云原生 API Gateway，支持动态路由、插件、限流和可观测性。它适合需要高性能 gateway 和云原生部署的项目。它依赖较完整的运维和配置管理。

- [Envoy Proxy](https://www.envoyproxy.io/)：Envoy 是云原生代理，常用于 service mesh、API gateway 和边缘代理。它适合复杂流量治理和服务间通信。它更偏基础设施组件，一人项目除非有明确需求，否则不必直接上 Envoy。

商业 API 管理平台可作为对照，但不提供商业链接。Apigee 偏大型企业 API 管理和治理；MuleSoft 偏企业集成和 API 生命周期；Kong Konnect 偏托管 Kong 控制面；Tyk Cloud 偏托管 API gateway 管理；Gravitee Cloud 偏托管 APIM 和开发者门户；Azure API Management 偏 Azure 企业 API 管理；AWS API Gateway 偏 AWS serverless 和托管 API 入口。

## 12.5 集成、自动化和工作流

一人公司常常需要把支付、CRM、邮件、表单、数据库、GitHub 和内部后台串起来。自动化平台可以少写 glue code，但它们也会把业务流程拆散到外部系统里。能放进仓库的流程尽量放进仓库；必须放平台里的流程，也要有导出、版本控制和错误日志。

- [n8n](https://github.com/n8n-io/n8n)：n8n 是开源工作流自动化工具，适合把 API、数据库、表单、邮件和第三方服务串起来。它适合内部自动化和低频业务流程。核心产品逻辑不要完全藏在 n8n 节点里，否则后期审查和测试会困难。

- [Activepieces](https://github.com/activepieces/activepieces)：Activepieces 是开源自动化平台，适合用可视化流程连接应用和内部系统。它适合营销、运营、通知和简单后台任务。使用时要关注凭据权限和流程版本管理。

- [Windmill](https://www.windmill.dev/)：Windmill 支持脚本、工作流、应用和 Git 同步，适合把内部自动化写成 TypeScript、Python 等代码。它适合希望自动化仍然接近代码仓库的人。采用前要确定哪些流程进入 Windmill，哪些仍留在应用后端。

- [Windmill Workflows as Code](https://www.windmill.dev/docs/core_concepts/workflows_as_code)：这份文档说明 Windmill 如何用代码表达工作流、checkpoint、重试和并行。它适合把流程逻辑从可视化拖拽拉回代码审查。复杂工作流仍要有日志和失败恢复。

- [Temporal](https://temporal.io/)：Temporal 适合长任务、可靠重试和跨服务流程编排。它适合支付后处理、发票、邮件、导入导出和多步骤集成。它比普通队列重，只有当失败恢复和状态持久化真的重要时再引入。

- [Inngest](https://www.inngest.com/)：Inngest 是事件驱动和后台工作流平台，适合把产品事件转成异步任务。它适合 serverless 和 Web 应用里的事件流程。采用时要把事件名称、重试和幂等写清楚。

商业集成和自动化平台可作为对照，但不提供商业链接。Zapier 偏大量 SaaS 集成和非技术自动化；Make 偏可视化流程和复杂分支；Pipedream 偏开发者脚本和事件触发；Workato 偏企业集成和治理；Tray.io 偏企业自动化和数据流；IFTTT 偏个人和简单消费级自动化。

## 12.6 选择顺序

先把内部 API 写清楚，再决定是否公开。公开 API 至少要有 OpenAPI、认证、速率限制、错误格式、版本策略和 webhook 说明。服务数量少时，不必急着上 API gateway；但当你需要统一鉴权、限流、日志和开发者入口时，Kong、Tyk、Gravitee 或 APISIX 才有价值。集成流程能写在应用里就写在应用里，只有当重复集成很多、跨系统流程明显时，再引入 n8n、Windmill、Temporal 或其他自动化平台。
