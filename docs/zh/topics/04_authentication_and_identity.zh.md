# 04. 身份认证与账户模型

身份系统决定用户怎么进入产品，也决定谁能看什么、改什么、替谁操作。很多 SaaS 后期返工，不是因为登录页难写，而是早期没想清楚个人账号、团队、组织、角色、邀请、账单归属和数据隔离之间的关系。一人公司可以用托管平台省时间，但账户模型最好自己先画清楚；否则换供应商、做企业客户或加团队功能时，成本会一下子上来。

## 04.1 先定账户模型

认证工具只能回答“这个人是谁”，不能自动回答“这个人代表谁、能操作哪些资源、费用记在谁名下”。一人 SaaS 最少要先决定用户、组织、项目、角色、邀请和订阅之间怎么对应。个人工具可以从单用户账号开始；协作型产品最好从第一天就把组织或 workspace 留出来；面向企业客户时，还要考虑 SSO、目录同步、审计日志和离职后的账号回收。

- 个人账号模型适合笔记、个人自动化、开发者工具和单人仪表盘。它实现简单，登录后资源都归属用户本人。限制是后面加团队协作时，数据归属和账单归属都要重构。

- 团队或 workspace 模型适合协作工具、B2B SaaS、客户门户和多人后台。它把用户和业务资源隔开，用户可以加入多个组织，每个组织有自己的成员、角色、订阅和数据。早期实现会复杂一些，但比后期从个人账号迁移到组织模型更稳。

- 企业账号模型适合卖给公司、学校、机构或需要集中管理用户的客户。它通常需要单点登录、目录同步、管理员控制、审计和权限分层。一个人做这类产品时，要特别小心支持成本，因为身份问题一旦出错，客户会马上找你。

## 04.2 开放标准和协议

这些标准不是必须全部实现，但它们是判断身份系统是否可迁移、可集成、可解释的基础。自己写登录可以很快，自己写一套兼容 OAuth、OIDC、SAML、SCIM、WebAuthn 的系统则完全是另一件事。对一人项目来说，标准的价值是减少绑定和沟通成本：客户、代理、后台和第三方集成都能按已有协议工作。

- [OAuth 2.0](https://www.rfc-editor.org/rfc/rfc6749)：OAuth 2.0 主要解决授权问题，让一个应用在用户授权后访问另一个系统的资源。它适合第三方集成、API 授权和“连接某个外部账号”的场景。它不是登录协议本身，如果要做用户登录，通常还要看 OpenID Connect。

- [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html)：OpenID Connect 建在 OAuth 2.0 之上，用 ID Token 和用户信息端点处理登录身份。它适合“用某个身份提供方登录”的场景，也适合企业 SSO。采用 OIDC 时要理解 client、redirect URI、scope、token 生命周期和退出登录。

- [SAML 2.0](https://docs.oasis-open.org/security/saml/v2.0/)：SAML 2.0 常见于企业单点登录，很多大客户仍然会要求支持。它适合 B2B SaaS 进入企业采购流程时使用。它比普通社交登录更重，配置证书、元数据和断言映射时要非常谨慎。

- [SCIM](https://www.rfc-editor.org/rfc/rfc7644)：SCIM 用来在身份目录和应用之间同步用户与组。它适合企业客户自动开通、停用和更新成员账号。没有 SCIM 时，客户离职或部门变化常常要人工处理，长期支持成本会增加。

- [IANA SCIM schema registry](https://www.iana.org/assignments/scim/scim.xhtml)：这个注册表列出 SCIM 的核心 schema 和扩展 URI。它适合实现 SCIM 或检查字段语义时使用。写企业目录同步时，不要随便自造字段含义，先看标准里已有的资源定义。

- [WebAuthn](https://www.w3.org/TR/webauthn-3/)：WebAuthn 是浏览器中的公钥认证标准，可用于 passkey 和硬件安全密钥。它适合降低密码泄露风险，也适合给高权限账号加更强认证。实现时要处理设备丢失、恢复流程和浏览器兼容性。

- [FIDO Alliance passkeys](https://fidoalliance.org/passkeys/)：Passkeys 让用户用设备、生物识别或安全密钥完成登录，背后使用公钥认证。它适合减少密码和短信验证码带来的风险。早期项目可以先了解概念，真正上线时要把恢复、换设备和多设备同步讲清楚。

- [TOTP](https://www.rfc-editor.org/rfc/rfc6238)：TOTP 是常见的一次性验证码算法，许多认证器应用都支持。它适合给管理员、后台和高风险操作增加第二因素。它仍然需要备份码和恢复流程，否则用户丢设备时会被锁死。

- [JWT](https://www.rfc-editor.org/rfc/rfc7519)：JWT 是一种紧凑的声明格式，常用于访问令牌和 ID Token。它适合跨服务传递身份声明，但不应该把大量权限和长期状态都塞进去。签名、过期时间、撤销和密钥轮换必须一起考虑。

- [JOSE](https://www.rfc-editor.org/rfc/rfc7515)：JOSE 相关标准定义 JSON Web Signature 等令牌签名和加密机制。它适合实现或调试 JWT、OIDC 和 OAuth 相关系统时查看。大多数项目不需要手写 JOSE 逻辑，但需要知道令牌为什么可信。

## 04.3 开源身份系统

开源身份系统适合想掌握用户数据、降低平台绑定或需要私有部署的人。它们能省掉大量认证流程，但会把部署、安全更新、备份和故障处理交回给你。一人公司选这类系统时，要看自己能不能长期维护，而不是只看功能表。

- [Keycloak](https://www.keycloak.org/)：Keycloak 是开源身份与访问管理系统，提供单点登录、身份代理、社交登录、用户目录和管理控制台。它适合企业 SSO、内部系统和多应用统一登录。它功能完整，也比较重；如果只是一个早期单体 SaaS，先评估自己是否真的需要独立身份服务器。

- [Ory Kratos](https://www.ory.com/kratos/)：Ory Kratos 是 headless 身份和用户管理系统，处理注册、登录、多因素认证、账号恢复、资料管理和会话。它适合想自己控制前端 UI、但不想从零写认证流程的项目。它只处理身份管理，OAuth/OIDC、授权和网关能力通常要和 Ory 其他组件组合。

- [Ory Hydra](https://www.ory.sh/docs/hydra/)：Ory Hydra 是 OAuth 2.0 和 OpenID Connect 服务器。它适合需要把自己的系统变成身份提供方，或给第三方应用发放标准令牌的项目。它不负责用户注册和密码流程，通常要接在已有身份系统之后。

- [Ory Keto](https://www.ory.sh/docs/keto/)：Ory Keto 是细粒度授权服务，灵感来自 Zanzibar 风格的关系权限模型。它适合组织、项目、文档、团队成员之间关系复杂的 SaaS。它解决“谁能访问什么”，不解决“用户怎么登录”。

- [Ory Oathkeeper](https://www.ory.sh/docs/oathkeeper/)：Ory Oathkeeper 是身份和访问代理，可以在请求进入服务前做认证、授权和请求变换。它适合把多个内部服务放在统一身份门禁之后。它会改变请求链路，接入前要把路由、错误处理和调试方式设计清楚。

- [Zitadel](https://github.com/zitadel/zitadel)：Zitadel 是开源身份平台，覆盖登录、组织、多租户和身份协议。它适合需要较完整身份平台、同时希望自托管或保留迁移空间的项目。采用前要看清部署模型和自己的企业功能需求，不要因为功能全就过早引入。

- [SuperTokens](https://github.com/supertokens/supertokens-core)：SuperTokens 是开源认证方案，提供会话、登录方式和后端核心服务。它适合想快速接入认证、又希望保留一定自托管控制的人。它更偏认证流程，不会替你设计复杂组织权限。

- [Authentik](https://github.com/goauthentik/authentik)：Authentik 是开源身份提供方，适合自托管 SSO、内部应用统一登录和身份代理。它对内部工具和多应用环境很有用。面向普通消费者 SaaS 时，先确认用户体验和运维成本是否合适。

- [Authelia](https://github.com/authelia/authelia)：Authelia 常用于自托管应用前面的认证和二次验证代理。它适合保护内部面板、管理工具和私人服务。它不是完整 SaaS 用户系统，不适合直接拿来做产品内的账户、组织和计费模型。

- [Logto](https://github.com/logto-io/logto)：Logto 是开源身份基础设施，面向开发者产品和 SaaS 登录体验。它适合想用较现代的登录、组织和应用管理能力的项目。采用前要确认开源版本、托管版本和自己需要的企业功能边界。

商业或托管身份平台可作为对照，但不提供商业链接。Clerk 偏前端组件、用户资料和组织管理；Firebase Authentication 偏移动端和快速原型；Auth0 偏通用身份、社交登录和企业 SSO；WorkOS 偏 B2B SaaS 的 SSO、SCIM 和企业集成；Stytch 偏密码less、passkey 和多种登录方式；AWS Cognito 偏 AWS 生态内的用户池和身份池；Microsoft Entra ID 偏企业目录和 Microsoft 生态；Okta 偏企业身份、SSO 和访问治理。

## 04.4 权限、角色和细粒度授权

权限系统不要等用户多了再补。最小也要先分清 owner、admin、member、viewer 这类角色，哪些操作属于组织级别，哪些操作属于资源级别。复杂协作产品还要考虑“这个人通过哪个组织、哪个项目、哪个共享链接获得权限”。权限写在代码里最省事，也最容易变成后期返工。

- [Casbin](https://casbin.org/)：Casbin 是开源授权库，支持 RBAC、ABAC 等多种访问控制模型，并有多语言实现。它适合想把权限规则从业务代码里拆出来的项目。使用时要先设计好资源、动作和角色，否则只是把混乱权限搬进配置文件。

- [OpenFGA](https://openfga.dev/)：OpenFGA 用关系模型表达细粒度授权，适合团队、组织、项目、文件、评论这类层级复杂的资源。它适合协作型 SaaS 和多租户产品。它需要先建模，不能靠运行时随手加关系来补产品设计。

- [Open Policy Agent](https://www.openpolicyagent.org/)：OPA 用策略语言 Rego 处理授权和策略决策。它适合基础设施、API 网关、平台工程和需要统一策略判断的系统。对普通应用权限来说，OPA 可能偏重，只有策略跨多个服务时才更明显。

- [OPAL](https://github.com/permitio/opal)：OPAL 用来把策略和数据分发到授权点，常和 OPA 一起使用。它适合权限数据变化频繁、又希望本地快速决策的系统。它解决策略分发问题，不替代权限模型设计。

- [Cerbos](https://github.com/cerbos/cerbos)：Cerbos 是开源授权层，可以把访问规则写成策略文件，由服务统一判断。它适合想把业务代码和权限策略分离的应用。采用时要管理好策略版本和测试，否则策略变化本身也会成为风险。

- [SpiceDB](https://github.com/authzed/spicedb)：SpiceDB 是基于 Zanzibar 思路的权限数据库，适合大规模或复杂关系授权。它适合共享文档、组织层级和资源关系复杂的系统。它比简单 RBAC 成本高，早期项目只有在权限关系确实复杂时再考虑。

- [Oso](https://github.com/osohq/oso)：Oso 是面向应用权限的授权库，适合把授权规则和业务模型结合起来。它适合需要比简单角色更灵活、但还不想部署独立授权服务的项目。使用时要把权限规则测试写上，否则规则变化很难审查。

商业授权平台可作为对照，但不提供商业链接。Permit.io 偏应用权限、策略和开发者集成；AuthZed 偏 Zanzibar 风格关系授权；Aserto 偏云原生授权和目录关系；Styra 偏 OPA 策略管理和企业治理。

## 04.5 会话、安全和账号恢复

登录只是开始。真正容易出事故的是会话过期、token 泄露、密码重置、二次验证、管理员冒充用户、账号删除和离职回收。一个人做项目时，先把高风险账号和高风险操作保护好，不要一开始就追求所有登录方式。

- [Django authentication system](https://docs.djangoproject.com/en/stable/topics/auth/)：Django 自带认证系统，覆盖用户、组、权限、会话和密码管理。它适合 Django 项目先把基础登录和后台权限跑起来。复杂组织和多租户权限仍然要在业务模型里单独设计。

- [Django Allauth](https://github.com/pennersr/django-allauth)：Django Allauth 处理本地账号、社交登录、邮箱验证等流程。它适合 Django SaaS 快速接入多种登录方式。使用时要确认注册、邮箱验证和账号合并流程是否符合自己的产品。

- [Devise](https://github.com/heartcombo/devise)：Devise 是 Rails 常用认证库，提供注册、登录、找回密码、确认邮箱和锁定等模块。它适合 Rails 项目快速搭认证。它不负责复杂企业 SSO 和组织权限，需要配合其他设计。

- [Passport.js](https://www.passportjs.org/)：Passport 是 Node.js 生态的认证中间件，支持很多策略。它适合已有 Express 或 Node 后端、需要接多种登录方式的人。它比较底层，账号生命周期、会话和权限仍然要自己组织。

- [Spring Security](https://spring.io/projects/spring-security)：Spring Security 是 Spring 生态的认证和授权框架。它适合 Java/Spring Boot 后端处理登录、权限、OAuth2 和资源服务器。它能力强，但配置也容易变复杂，一人项目要尽量保持规则可读。

- [Laravel authentication](https://laravel.com/docs/authentication)：Laravel 提供认证、会话和密码相关能力，并有 Breeze、Jetstream 等起步方案。它适合 Laravel 项目快速建立登录、注册和账号基础。选择 starter 时要看清它带来的前端栈和团队功能是否真的需要。

- [ASP.NET Core Identity](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/identity)：ASP.NET Core Identity 处理用户、密码、角色、声明和令牌等能力。它适合 .NET 项目构建账户系统。使用时要提前规划角色、claim 和外部登录之间的关系。

- [Hanko](https://github.com/teamhanko/hanko)：Hanko 是开源 passkey 和认证组件。它适合想把 passkey 登录作为重点体验的项目。采用前要确保账号恢复、旧设备、不同浏览器和用户教育都能处理。

- [Pomerium](https://github.com/pomerium/pomerium)：Pomerium 是基于身份的访问代理，常用于保护内部应用和服务。它适合后台、管理面板和内部工具。它不是产品内账户系统，更像放在服务入口前的身份门禁。

## 04.6 企业 SSO、目录同步和账号生命周期

面向企业客户时，身份需求会从“能登录”变成“管理员能控制”。客户会关心谁能访问、离职后是否自动停用、能不能接公司身份目录、能不能审计敏感操作。一人公司如果要卖给企业，最好提前知道这些能力的成本，不要等合同快签时才发现要重构账户系统。

- [OpenID Connect Federation](https://openid.net/specs/openid-connect-federation-1_0.html)：OIDC Federation 用来描述身份提供方、客户端和信任链之间的联邦关系。它适合更复杂的身份生态，不是早期 SaaS 必需项。了解它能帮助理解企业身份集成为什么不能只靠一个登录按钮。

- [SAML metadata](https://docs.oasis-open.org/security/saml/v2.0/saml-metadata-2.0-os.pdf)：SAML metadata 描述身份提供方和服务提供方之间的端点、证书和能力。企业 SSO 配置经常围绕 metadata 文件进行。处理它时要注意证书轮换和环境隔离。

- [SCIM core schema](https://www.rfc-editor.org/rfc/rfc7643)：SCIM core schema 定义用户、组和企业用户扩展等资源结构。它适合实现企业目录同步时查字段。客户目录里的人名、邮箱、部门和状态变化都应该按明确字段处理，不能靠自由文本凑。

- [System for Cross-domain Identity Management protocol](https://www.rfc-editor.org/rfc/rfc7644)：SCIM protocol 定义创建、查询、更新和删除身份资源的接口。它适合实现自动开通和停用用户。实现后要重点测试停用、重命名、组变更和重复请求。

- [Audit Event specification](https://openid.net/specs/openid-risc-profile-1_0.html)：身份相关事件可以用于通知会话撤销、账号状态变化或风险事件。它适合需要安全事件联动的系统。早期项目不一定要完整实现，但至少要有自己的审计日志和账号事件记录。

商业企业身份和目录平台可作为对照，但不提供商业链接。Okta 偏企业 SSO 和身份生命周期；Microsoft Entra ID 偏 Microsoft 365 和企业目录；Google Workspace 偏 Google 账号、组织和办公套件目录；JumpCloud 偏设备、目录和跨平台身份管理；Rippling 偏 HR、设备和员工生命周期联动。

## 04.7 一人项目的选择顺序

如果产品还在验证阶段，先用一个成熟框架或托管身份平台把登录跑起来，但账户表、组织表和资源归属要自己设计清楚。如果产品要做团队协作，尽早引入组织和成员关系，不要等用户要求共享时再补。如果产品面向企业，先评估 SSO、SCIM、审计日志和权限模型的维护成本，再决定是否接受这类客户。身份系统越早乱，后面越难改。
