# 02. AI 编程与规格驱动开发

AI 可以把写代码的速度拉高，也会把含糊的需求放大。一个人做项目时，最容易出问题的地方不是“模型不会写代码”，而是需求没写清、边界没说清、测试没跟上，最后改了一堆文件却不知道哪一处才是正确逻辑。本页收集的是让 AI 编程可控一点的工具：先写规格，再让代理改代码，然后用测试、安全和文档工具把结果留在仓库里。

## 02.1 规格、接口与变更记录

这一组工具适合在动手写代码前使用。它们不替你决定产品方向，但能把需求、接口、任务、变更原因和验收条件写成文件。对一人公司来说，这一步很值钱，因为你很可能同时是产品、开发、测试和维护者；规格写清楚，后面让代理改代码时才不会把一次小改动扩散成一堆不可追踪的变化。

- [Spec Kit](https://github.com/github/spec-kit)：Spec Kit 是一套围绕规格驱动开发的项目脚手架和工作流。它把一次功能开发拆成规格、计划、任务和实现几个文件，让 AI 代理先读清楚要做什么，再去动代码。它适合新功能和较完整的改动，不适合拿来替代真实的产品判断。

- [Spec Kit 文档](https://github.github.io/spec-kit/)：这份文档解释 Spec Kit 的目录、命令和工作流。第一次使用 Spec Kit 时，应先看这里，确认规格、计划和任务文件分别承担什么职责。否则很容易只复制文件名，却没有真正按 SDD 做事。

- [OpenSpec](https://github.com/Fission-AI/OpenSpec)：OpenSpec 把产品需求、技术变更和实现记录写进 Markdown 文件。它更像给现有项目加一套变更说明机制，适合已经有代码、但缺少可追踪规格的仓库。使用时要把每次改动的理由写清楚，不能只把它当成普通文档目录。

- [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD)：BMAD Method 用角色和流程把产品、架构、开发、测试这些工作拆开。一个人做项目时不一定真的需要多个角色，但可以借它检查自己有没有漏掉产品边界、架构决策和测试要求。它的问题是流程感较强，小改动不必强行套完整流程。

- [Architecture Decision Records](https://adr.github.io/)：ADR 用短文档记录一次架构决定、当时的背景、考虑过的方案和最终选择。它适合记录以后会影响维护成本的决定，比如换框架、改数据库、改变部署方式。不要把 ADR 写成会议纪要；只记录以后需要回看的决定。

- [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119)：RFC 2119 定义 MUST、SHOULD、MAY 这类规范词的含义。写规格时，如果某件事是必须做到、建议做到还是可选，用这些词能减少歧义。它适合接口、协议和验收条件，不适合普通介绍文案里乱用大写词。

- [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174)：RFC 8174 补充说明这些规范关键词只有在大写时才表达 RFC 2119 的特殊含义。写英文规格时，这能避免普通的 must 和 SHOULD 混在一起。中文规格也可以借这个规则，把“必须”“应该”“可以”分清。

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)：OpenAPI 用来描述 HTTP API 的路径、参数、请求体、响应和错误格式。它适合前后端分离、公开 API 或需要生成客户端的项目。对 AI 编程来说，OpenAPI 能让代理知道接口长什么样，而不是从旧代码里猜。

- [JSON Schema](https://json-schema.org/)：JSON Schema 用来约束 JSON 数据结构，比如字段类型、必填项、枚举值和嵌套格式。它适合配置文件、接口输入输出和结构化数据校验。写清 Schema 后，AI 改代码时更容易知道哪些字段不能乱改。

- [SchemaStore](https://www.schemastore.org/json/)：SchemaStore 收集了很多常见配置文件的 JSON Schema。编辑器可以用它提示字段、发现拼写错误和检查配置格式。它适合减少 YAML、JSON 配置里的低级错误，尤其适合一个人维护多种工具配置的项目。

- [Semantic Versioning](https://semver.org/)：语义化版本用 MAJOR、MINOR、PATCH 表达兼容性变化。它适合库、模板、工具和公开 API，因为用户能从版本号大概判断升级风险。内部小项目也可以用它，但前提是你真的愿意维护兼容性规则。

- [Model Context Protocol specification](https://spec.modelcontextprotocol.io/)：MCP 规定代理如何连接外部工具和数据源。它适合把文件系统、数据库、浏览器、文档系统等能力交给代理使用。对一人公司来说，MCP 的价值在于把重复操作做成工具，但每个工具的权限边界必须写清楚。

- [Open Agent Skills specification](https://openagentskills.dev/docs/specification)：Open Agent Skills 规定可复用 Agent Skill 的文件结构和元数据。它适合把一套固定工作方法封装成技能，让代理按同一套规则处理类似任务。技能不能替代审查，尤其不能让代理绕过项目规格。

- [Agent Skills with MCP](https://modelcontextprotocol.io/docs/develop/build-with-agent-skills)：这份说明讲的是如何把 Skills 作为按需加载的能力单元交给 MCP 使用。它适合把特定任务的流程、约束和工具调用组合起来。使用时要注意技能只应该扩大能力，不应该模糊权限。

## 02.2 开源编码代理

编码代理会读代码、修改文件、运行命令，有些还能长期跟踪任务。选工具时先看自己在哪里工作：终端、编辑器、本地仓库，还是远程任务环境。一个人做项目不需要同时装很多代理；先选一个能稳定遵守仓库规格、能清楚展示 diff、能让你审查每次改动的工具。

- [Aider](https://github.com/Aider-AI/aider)：Aider 是终端里的 AI 结对编程工具，会围绕 Git 仓库读取文件、生成补丁并提交改动。它适合习惯命令行的人，也适合一次只改少量文件的任务。使用时要把上下文文件选准，否则模型容易根据不完整代码做判断。

- [Cline](https://github.com/cline/cline)：Cline 是编辑器里的开源编码代理，可以读写文件、运行命令并展示执行过程。它适合边看代码边让代理完成局部实现和修复。因为它能动用工具，使用前要把允许执行的命令和修改范围说清楚。

- [Continue](https://github.com/continuedev/continue)：Continue 是面向 IDE 和命令行的开源代码助手。它适合补全、解释代码、查找上下文和做较小的修改。对一人项目来说，它更像日常开发助手，不一定适合无人看守的大范围重构。

- [Roo Code](https://github.com/RooCodeInc/Roo-Code)：Roo Code 支持配置不同模式、角色和工具调用方式。它适合把“实现、测试、文档、审查”这类工作分开处理。配置越复杂，越需要项目规格约束，否则角色分多了也只是把错误分散到更多步骤里。

- [OpenHands](https://github.com/All-Hands-AI/OpenHands)：OpenHands 更接近一个软件工程代理平台，可以处理代码修改、运行命令和调试任务。它适合比单次补丁更大的工程任务。使用时要给它清楚的仓库目标和验证方式，否则它可能把时间花在探索而不是交付上。

- [SWE-agent](https://github.com/SWE-agent/SWE-agent)：SWE-agent 让语言模型在软件工程任务中定位问题、修改代码并尝试验证。它适合缺陷修复、测试驱动的任务和评估代理能力。真实项目里使用时，应把它限制在明确 issue 或明确失败测试上。

- [Goose](https://github.com/block/goose)：Goose 是可扩展的开源代理，可以连接不同工具来处理本地开发任务。它适合把编码、文件操作和外部工具组合起来。一个人使用时要重点管理权限，因为工具越多，误操作的影响范围越大。

- [OpenCode](https://github.com/anomalyco/opencode)：OpenCode 是终端优先的编码代理。它适合不想离开命令行、希望代理直接围绕仓库工作的开发者。使用它时最好保持任务小而明确，让每次 diff 都能快速审查。

- [Plandex](https://github.com/plandex-ai/plandex)：Plandex 面向较大改动，会把计划和执行过程拆开管理。它适合跨多个文件的功能、重构或迁移。它不适合一句话就能说明的小修，因为计划成本可能比修改本身还高。

- [Open Interpreter](https://github.com/OpenInterpreter/open-interpreter)：Open Interpreter 让模型在本机执行代码和命令。它适合数据处理、脚本实验和需要边运行边观察结果的任务。因为它能执行本地命令，使用时必须先限定目录、输入输出和允许的操作。

- [AutoGen](https://github.com/microsoft/autogen)：AutoGen 是构建多代理工作流的开源框架。它适合研究或搭建多个代理协作的流程，比如一个代理写代码、另一个代理检查。对普通一人项目来说，它偏框架层，只有在确实需要多代理编排时再引入。

商业工具可作为对照，但不提供商业链接。Kiro 偏规格驱动和产品开发流程；Cursor 偏编辑器内 AI 编程体验；Claude Code 偏命令行代理和较大代码上下文；Codex 偏代码任务执行、补丁和仓库协作；GitHub Copilot 偏 IDE 补全、聊天和代码建议；Gemini CLI 偏终端里的模型调用和工程辅助。

## 02.3 代码质量与测试

AI 写出的代码能跑，不代表它没有破坏旧功能。一个人维护项目时，测试和静态检查就是第二双眼睛：格式工具减少无意义 diff，lint 和类型检查抓明显错误，单元测试和端到端测试确认功能还在。先把最常用的检查放进本地命令或提交前流程，再考虑更完整的矩阵。

- [Ruff](https://github.com/astral-sh/ruff)：Ruff 是 Python 的 lint 和格式化工具，速度快，适合在提交前跑。它能抓到很多风格、导入和常见代码问题。对于小型 Python 项目，可以先用 Ruff 统一格式和基础检查，再逐步加更严格的规则。

- [mypy](https://github.com/python/mypy)：mypy 是 Python 静态类型检查器。它适合函数边界清楚、模型和数据结构较多的项目，可以提前发现参数类型和返回值不一致的问题。它需要逐步引入，老项目一上来开太严容易产生大量噪音。

- [ESLint](https://eslint.org/)：ESLint 用来检查 JavaScript 和 TypeScript 代码里的问题。它适合前端项目、Node 项目和需要统一代码规则的仓库。AI 改 JS/TS 时，ESLint 能抓住未使用变量、错误依赖和一部分潜在 bug。

- [Biome](https://biomejs.dev/)：Biome 把 JavaScript 和 TypeScript 的格式化与 lint 放在一个工具里。它适合想减少工具数量、统一格式和基础检查的项目。选择 Biome 后，就要避免同时配置太多重叠的格式化工具。

- [Prettier](https://prettier.io/)：Prettier 负责自动格式化代码。它不判断业务逻辑，只把代码样式统一，减少代码审查时对空格、换行和缩进的争论。它适合和 ESLint、编辑器保存动作或 pre-commit 一起使用。

- [EditorConfig](https://editorconfig.org/)：EditorConfig 用一个配置文件约定缩进、换行和文件编码等基础格式。它适合多人协作，也适合一个人在不同编辑器之间切换。它解决的是最低层的格式一致性，不替代语言级格式化工具。

- [pre-commit](https://pre-commit.com/)：pre-commit 可以在提交前自动运行格式化、lint、密钥扫描等检查。它适合防止低级错误进入 Git 历史。不要把太慢的全量测试都塞进去，否则每次提交都会变得很难受。

- [pytest](https://docs.pytest.org/)：pytest 是 Python 测试框架，适合写单元测试、集成测试和回归测试。AI 改 Python 代码后，pytest 能确认旧行为有没有被破坏。测试要围绕真实行为写，不能为了通过而改低断言。

- [Hypothesis](https://hypothesis.readthedocs.io/)：Hypothesis 用属性测试的方法自动生成输入，寻找边界情况。它适合解析器、算法、数据转换和输入空间很大的函数。它不是普通单元测试的替代品，更适合补充那些手写样例覆盖不到的情况。

- [tox](https://tox.wiki/)：tox 用来在多个 Python 环境中运行测试。它适合库项目，或者需要同时支持多个 Python 版本的工具。单一应用如果只跑一个环境，tox 可能不是第一优先级。

- [Nox](https://nox.thea.codes/)：Nox 用 Python 写自动化会话，比如测试、格式化、构建文档。它适合希望用代码管理开发任务的项目。相比只写 shell 命令，Nox 更容易复用逻辑，但也需要维护脚本本身。

- [coverage.py](https://coverage.readthedocs.io/)：coverage.py 用来查看 Python 测试覆盖了哪些代码。它适合发现完全没被测试碰到的模块。覆盖率数字不能单独说明质量，但能提醒你哪些路径没有被任何测试执行。

- [Vitest](https://vitest.dev/)：Vitest 是 JavaScript 和 TypeScript 测试框架，常见于 Vite 生态项目。它适合前端组件、工具函数和 Node 逻辑测试。AI 改前端代码后，Vitest 可以先做快速回归检查。

- [Testing Library](https://testing-library.com/)：Testing Library 鼓励按用户能看到和能操作的方式测试界面。它适合组件测试，尤其适合避免测试实现细节。写这种测试时要关注按钮、文本、表单和交互结果，而不是组件内部变量。

- [Playwright](https://playwright.dev/)：Playwright 用真实浏览器跑端到端测试。它适合检查登录、表单、导航、支付前流程和关键用户路径。它比单元测试慢，所以应该覆盖关键流程，而不是把所有小逻辑都塞进浏览器测试。

- [Pact](https://docs.pact.io/)：Pact 用消费者驱动的契约测试检查服务之间的接口约定。它适合前后端、微服务或第三方接口集成。一个人项目如果只有单体应用，Pact 可能暂时用不上；一旦拆成多个服务，它的价值会明显增加。

- [Schemathesis](https://schemathesis.readthedocs.io/)：Schemathesis 根据 OpenAPI 或 GraphQL Schema 自动生成接口测试。它适合已经有接口契约的 API 项目，可以帮你发现边界输入和响应不一致。前提是接口规格要先写准，否则测试会沿着错误规格跑。

- [Locust](https://locust.io/)：Locust 用 Python 写负载测试脚本，模拟多个用户访问系统。它适合估算接口和页面在并发下的表现。小项目不用一开始就做复杂压测，但上线前至少要知道关键接口大概能承受多少请求。

商业测试工具可作为对照，但不提供商业链接。Cypress 偏前端端到端测试和组件测试体验；k6 偏脚本化负载测试、性能压测和云端结果分析。

## 02.4 安全与供应链门禁

AI 会更快地引入依赖、复制配置和生成工作流，也会更快地把安全问题带进仓库。一个人做项目时，先抓最容易出事的地方：依赖漏洞、误提交密钥、容器和工作流配置、许可证和软件物料清单。下面这些工具不保证项目安全，但能把很多明显风险提前暴露出来。

- [OWASP Top 10](https://owasp.org/Top10/)：OWASP Top 10 总结常见 Web 应用安全风险。它适合做安全检查清单，提醒你关注访问控制、注入、配置错误等问题。它不是具体测试工具，需要结合代码审查和自动化检查使用。

- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)：ASVS 是应用安全验证标准，把安全要求拆成可检查的条目。它适合对登录、权限、会话、输入验证和加密等功能做验收。小项目不用一次采用全部等级，但可以从关键功能对应条目开始。

- [OWASP SAMM](https://owaspsamm.org/)：SAMM 用来评估软件团队的安全成熟度。一个人项目可以把它当作长期改进参考，看看需求、开发、测试和运维里哪些安全工作还没有形成习惯。它不是日常扫描工具，不会直接告诉你某一行代码有没有漏洞。

- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)：Cheat Sheet Series 给出常见安全主题的实践说明。它适合在实现认证、文件上传、密码存储、日志等功能前查一遍。它的价值在于具体主题说明，而不是作为泛泛的安全入口。

- [OpenSSF Scorecard](https://github.com/ossf/scorecard)：OpenSSF Scorecard 会检查开源项目的一些安全健康指标，比如分支保护、依赖更新和安全策略。它适合公开仓库，用来发现项目治理层面的缺口。分数只是提示，不应该被当成安全结论。

- [OSPS Baseline](https://baseline.openssf.org/)：OSPS Baseline 提供开源项目安全控制的分级基线。它适合给公开项目设最低安全要求，比如漏洞报告、发布流程和依赖管理。一个人项目可以先采用最基础的部分，再随着项目重要性增加要求。

- [SLSA](https://slsa.dev/)：SLSA 关注软件构建和发布链路的完整性。它适合需要证明构建来源、减少供应链篡改风险的项目。早期项目不一定要追求高等级，但应该理解构建脚本、发布产物和源码之间的关系。

- [Sigstore](https://www.sigstore.dev/)：Sigstore 提供软件签名和验证相关工具。它适合给发布产物、容器镜像或构建证明增加可验证来源。它不能替代漏洞扫描，解决的是“这个东西是不是来自可信构建”的问题。

- [OSV](https://osv.dev/)：OSV 是开放漏洞数据库，收录多个生态的已知漏洞信息。它适合做依赖漏洞查询和自动化扫描的数据源。使用它时要结合实际依赖版本判断，不要看到漏洞名就直接下结论。

- [CycloneDX](https://cyclonedx.org/)：CycloneDX 是软件物料清单格式。它适合记录项目用了哪些依赖、组件和版本，方便后续漏洞追踪。它本身是格式标准，需要配合生成和扫描工具使用。

- [SPDX](https://spdx.dev/)：SPDX 用于许可证和软件物料清单信息表达。它适合处理开源许可证合规、依赖清单和发布材料。一个人项目如果要公开分发代码，SPDX 能减少后续不清楚依赖许可证的麻烦。

- [Syft](https://github.com/anchore/syft)：Syft 可以从代码、容器镜像或文件系统生成软件物料清单。它适合先把“项目里到底有什么依赖”列出来。生成 SBOM 之后，还需要用其他工具检查漏洞或许可证问题。

- [Grype](https://github.com/anchore/grype)：Grype 用来扫描软件物料清单或容器镜像里的已知漏洞。它适合和 Syft 搭配使用，也适合 CI 里做基础漏洞检查。扫描结果需要人工判断可利用性和修复优先级。

- [Trivy](https://github.com/aquasecurity/trivy)：Trivy 可以扫描依赖漏洞、容器镜像、配置和密钥。它适合想用一个工具覆盖多种基础安全检查的项目。范围开得越大，误报也可能越多，需要把规则和忽略项管理清楚。

- [Gitleaks](https://github.com/gitleaks/gitleaks)：Gitleaks 检查仓库历史和当前文件里是否有疑似密钥。它适合放在提交前或 CI 里，防止令牌、私钥和密码被提交。发现问题后不能只删文件，还要轮换已经泄露的凭据。

- [Bandit](https://bandit.readthedocs.io/)：Bandit 检查 Python 代码里的常见安全问题。它适合 Python Web、脚本和自动化项目。它能抓到一些危险用法，但不能理解所有业务权限逻辑，所以仍需要人工审查。

- [pip-audit](https://github.com/pypa/pip-audit)：pip-audit 检查 Python 依赖中的已知漏洞。它适合 Python 项目的依赖门禁，尤其适合配合 lock file 或 requirements 文件使用。它只处理依赖漏洞，不检查你自己写的业务代码。

- [Renovate](https://docs.renovatebot.com/)：Renovate 自动创建依赖更新 PR。它适合长期维护项目，避免依赖多年不动。一个人使用时要控制更新频率和分组方式，否则 PR 噪音会压过真正需要处理的工作。

- [zizmor](https://github.com/zizmorcore/zizmor)：zizmor 检查 GitHub Actions 工作流里的安全问题。它适合依赖 CI/CD 的仓库，尤其是公开项目。它能发现权限过宽、危险触发条件等问题，但工作流逻辑仍需要人工确认。

- [Checkov](https://www.checkov.io/)：Checkov 检查基础设施即代码里的安全和合规问题。它适合 Terraform、Kubernetes、云资源配置等仓库。没有基础设施代码的项目不必急着引入它。

## 02.5 提交、文档与交付

AI 代理改完代码之后，真正留下来的不是聊天记录，而是 Git 历史、文档、接口说明和发布流程。一个人项目更需要这些东西，因为几周后回头看代码时，你就是下一个维护者。下面这些工具帮助把“这次改了什么、为什么改、怎么使用、怎么发布”留在仓库里。

- [Conventional Commits](https://www.conventionalcommits.org/)：Conventional Commits 规定提交信息的基本格式，比如 feat、fix 和 breaking change。它适合需要自动生成 changelog、做版本发布或保持提交历史可读的项目。不要为了格式牺牲具体说明，提交信息仍然要写清楚实际改动。

- [commitlint](https://commitlint.js.org/)：commitlint 用来检查提交信息是否符合约定。它适合团队项目，也适合想让自己保持稳定提交格式的一人项目。它只检查格式，不会判断提交内容是不是合理。

- [Keep a Changelog](https://keepachangelog.com/)：Keep a Changelog 给出维护变更记录的写法。它适合面向用户发布版本的项目，让用户知道新增、修复、移除和破坏性变化。它不应该变成每次 commit 的流水账，只记录对使用者有意义的变化。

- [MkDocs](https://www.mkdocs.org/)：MkDocs 从 Markdown 构建文档站点。它适合把规格、教程、资源目录和项目说明发布成静态站点。内容仍然要自己写清楚，MkDocs 只是把 Markdown 变成可浏览页面。

- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/)：Material for MkDocs 是 MkDocs 的主题和功能扩展。它适合需要搜索、导航、代码块、标签和较完整阅读体验的文档站点。主题不能弥补内容混乱，页面结构仍要先设计好。

- [Starlight](https://starlight.astro.build/)：Starlight 是基于 Astro 的文档站点工具。它适合需要更强前端能力、组件化页面或和 Astro 项目放在一起的文档。只写普通 Markdown 文档时，MkDocs 往往更简单。

- [TypeDoc](https://typedoc.org/)：TypeDoc 从 TypeScript 源码生成 API 文档。它适合库、SDK 和需要公开函数、类、类型说明的项目。生成文档之前，源码注释和导出结构要先整理好，否则只会生成一堆读不懂的接口列表。

- [OpenAPI Generator](https://openapi-generator.tech/)：OpenAPI Generator 根据 OpenAPI 契约生成客户端、服务端骨架或文档。它适合接口已经稳定、需要多语言客户端或减少重复样板代码的项目。契约写错时，生成代码也会跟着错，所以它应该放在接口规格之后使用。

这些工具解决的是不同环节的问题。一个小项目先定规格格式、一个编码代理、测试框架和少量安全检查，再根据实际维护压力增加工具。
