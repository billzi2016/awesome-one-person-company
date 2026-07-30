# 02. AI Coding and Spec-Driven Development

AI can increase coding speed, but it also amplifies vague requirements. In a one-person project, the most common failure is not that “the model cannot code”; it is that the requirements and boundaries were unclear and testing did not keep up. Many files are changed, but nobody knows which behavior is correct. This page collects tools that make AI coding more controllable: write specifications first, let an agent change the code, then keep the result in the repository with testing, security, and documentation tools.

## 02.1 Specifications, Interfaces, and Change Records

Use this group before writing code. These tools do not decide product direction for you, but they turn requirements, interfaces, tasks, reasons for change, and acceptance conditions into files. This is especially valuable for a one-person company because you may be the product manager, developer, tester, and maintainer at the same time. Clear specifications prevent a small change from spreading into a set of untraceable changes when an agent edits the code.

- [Spec Kit](https://github.com/github/spec-kit): Spec Kit is a project scaffold and workflow centered on spec-driven development. It separates a feature into specification, plan, task, and implementation files so an AI agent can understand the goal before touching code. It suits new features and substantial changes, but does not replace real product judgment.

- [Spec Kit documentation](https://github.github.io/spec-kit/): This documentation explains Spec Kit's directories, commands, and workflow. Read it before using Spec Kit to understand the distinct roles of specification, plan, and task files. Otherwise it is easy to copy the filenames without actually practicing SDD.

- [OpenSpec](https://github.com/Fission-AI/OpenSpec): OpenSpec records product requirements, technical changes, and implementation notes in Markdown files. It is useful for adding a change-description mechanism to an existing repository that has code but lacks traceable specifications. Record the reason for every change; do not treat it as an ordinary documentation directory.

- [BMAD Method](https://github.com/bmad-code-org/BMAD-METHOD): BMAD Method separates product, architecture, development, and testing work through roles and workflows. A solo builder may not need multiple real roles, but can use it to check for missed product boundaries, architecture decisions, and testing requirements. Its process is relatively heavy, so small changes should not be forced through the full workflow.

- [Architecture Decision Records](https://adr.github.io/): ADRs record an architecture decision, its context, alternatives considered, and final choice in a short document. They suit decisions that will affect future maintenance costs, such as changing frameworks, databases, or deployment methods. Do not turn an ADR into meeting minutes; record only decisions worth revisiting.

- [RFC 2119](https://www.rfc-editor.org/rfc/rfc2119): RFC 2119 defines normative terms such as MUST, SHOULD, and MAY. Using them in specifications to distinguish requirements, recommendations, and options reduces ambiguity. They suit interfaces, protocols, and acceptance criteria, not casual product copy.

- [RFC 8174](https://www.rfc-editor.org/rfc/rfc8174): RFC 8174 clarifies that these normative keywords have their special RFC 2119 meaning only when written in uppercase. In English specifications, this prevents ordinary “must” from being confused with MUST or SHOULD. The same distinction can help Chinese specifications separate “must,” “should,” and “may.”

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html): OpenAPI describes HTTP API paths, parameters, request bodies, responses, and error formats. It suits separated frontends and backends, public APIs, and projects that need generated clients. For AI coding, it tells an agent what an interface looks like instead of making it guess from old code.

- [JSON Schema](https://json-schema.org/): JSON Schema constrains JSON data structures, including field types, required fields, enumerations, and nested formats. It suits configuration files, API inputs and outputs, and structured-data validation. A clear schema makes it easier for an AI to know which fields it must not change casually.

- [SchemaStore](https://www.schemastore.org/json/): SchemaStore collects JSON Schemas for many common configuration files. Editors can use them for field completion, typo detection, and format checks. It reduces basic YAML and JSON configuration errors, especially in projects where one person maintains many tool configurations.

- [Semantic Versioning](https://semver.org/): Semantic Versioning uses MAJOR, MINOR, and PATCH to express compatibility changes. It suits libraries, templates, tools, and public APIs because users can estimate upgrade risk from the version number. Small internal projects can use it too, provided you are willing to maintain compatibility rules.

- [Model Context Protocol specification](https://spec.modelcontextprotocol.io/): MCP defines how agents connect to external tools and data sources. It suits giving agents access to filesystems, databases, browsers, and documentation systems. For a one-person company, its value is turning repeated work into tools, but every tool's permission boundary must be explicit.

- [Open Agent Skills specification](https://openagentskills.dev/docs/specification): Open Agent Skills defines the file structure and metadata of reusable Agent Skills. It suits packaging a fixed working method so an agent handles similar tasks consistently. A skill does not replace review and must not let an agent bypass project specifications.

- [Agent Skills with MCP](https://modelcontextprotocol.io/docs/develop/build-with-agent-skills): This guide explains how to provide Skills to MCP as capabilities loaded on demand. It suits combining a specific task's process, constraints, and tool calls. A skill should expand capability without blurring permissions.

## 02.2 Open-Source Coding Agents

Coding agents read code, edit files, and run commands; some can track tasks over time. First choose according to where you work: terminal, editor, local repository, or remote task environment. A one-person project does not need many agents installed at once. Start with one that reliably follows repository specifications, shows a clear diff, and lets you review every change.

- [Aider](https://github.com/Aider-AI/aider): Aider is a terminal-based AI pair-programming tool that reads a Git repository, generates patches, and applies changes around it. It suits command-line users and tasks that change only a few files at a time. Select context files carefully or the model may reason from incomplete code.

- [Cline](https://github.com/cline/cline): Cline is an open-source coding agent inside an editor. It can read and write files, run commands, and show its execution. It suits local implementation and fixes while you inspect the code. Because it can use tools, define allowed commands and modification scope first.

- [Continue](https://github.com/continuedev/continue): Continue is an open-source coding assistant for IDEs and the command line. It suits completion, code explanation, context lookup, and small changes. For a one-person project it is more of a daily development assistant than an unattended large-refactoring tool.

- [Roo Code](https://github.com/RooCodeInc/Roo-Code): Roo Code supports configuring different modes, roles, and tool-use patterns. It suits separating implementation, testing, documentation, and review. The more complex the configuration, the more it needs project specifications; otherwise multiple roles only spread errors across more steps.

- [OpenHands](https://github.com/All-Hands-AI/OpenHands): OpenHands is closer to a software-engineering agent platform and can handle code changes, commands, and debugging. It suits engineering tasks larger than a single patch. Give it a clear repository goal and verification method or it may spend its time exploring instead of delivering.

- [SWE-agent](https://github.com/SWE-agent/SWE-agent): SWE-agent lets a language model locate problems, modify code, and attempt verification during software-engineering tasks. It suits bug fixes, test-driven work, and agent evaluation. In real projects, constrain it to a specific issue or failing test.

- [Goose](https://github.com/block/goose): Goose is an extensible open-source agent that connects different tools for local development tasks. It suits combining coding, file operations, and external tools. Manage permissions carefully because more tools increase the impact of a mistake.

- [OpenCode](https://github.com/anomalyco/opencode): OpenCode is a terminal-first coding agent. It suits developers who want to stay in the command line while an agent works around the repository. Keep tasks small and explicit so every diff can be reviewed quickly.

- [Plandex](https://github.com/plandex-ai/plandex): Plandex manages larger changes by separating planning and execution. It suits cross-file features, refactoring, and migrations. It is not suitable for a small fix that can be explained in one sentence, because planning may cost more than the change.

- [Open Interpreter](https://github.com/OpenInterpreter/open-interpreter): Open Interpreter lets a model execute code and commands locally. It suits data processing, script experiments, and tasks where results need to be observed while running. Limit directories, inputs, outputs, and allowed operations before use.

- [AutoGen](https://github.com/microsoft/autogen): AutoGen is an open-source framework for building multi-agent workflows. It suits research or workflows where agents collaborate, such as one agent writing code and another checking it. It is a framework-level dependency for ordinary solo projects and should be added only when multi-agent orchestration is genuinely needed.

Commercial tools can be compared by capability but are not linked. Kiro focuses on specification-driven product workflows; Cursor on in-editor AI coding; Claude Code on command-line agents and large code context; Codex on code-task execution, patches, and repository collaboration; GitHub Copilot on IDE completion, chat, and code suggestions; Gemini CLI on terminal model access and engineering assistance.

## 02.3 Code Quality and Testing

Code that runs is not necessarily code that preserved old behavior. For a solo maintainer, tests and static checks are a second pair of eyes: formatters reduce meaningless diffs, lint and type checks catch obvious errors, and unit and end-to-end tests confirm that functionality remains. Put the most common checks into local commands or a pre-commit flow before building a larger test matrix.

- [Ruff](https://github.com/astral-sh/ruff): Ruff is a fast Python linting and formatting tool suitable for pre-commit checks. It catches many style, import, and common code problems. A small Python project can start with Ruff's formatting and basic checks, then add stricter rules gradually.

- [mypy](https://github.com/python/mypy): mypy is a static type checker for Python. It suits projects with clear function boundaries and many models or data structures, finding inconsistent parameter and return types early. Introduce it gradually; enabling strict checking immediately on a legacy project can create excessive noise.

- [ESLint](https://eslint.org/): ESLint checks JavaScript and TypeScript code. It suits frontend and Node projects that need consistent code rules. When AI changes JS or TS, ESLint can catch unused variables, incorrect dependencies, and some potential bugs.

- [Biome](https://biomejs.dev/): Biome combines JavaScript and TypeScript formatting and linting in one tool. It suits projects that want fewer tools and unified basic checks. After choosing Biome, avoid configuring many overlapping formatters as well.

- [Prettier](https://prettier.io/): Prettier formats code automatically. It does not judge business logic; it standardizes style and reduces review arguments about spaces, line breaks, and indentation. It works well with ESLint, editor save actions, or pre-commit.

- [EditorConfig](https://editorconfig.org/): EditorConfig uses one file to define basic formatting such as indentation, line endings, and file encoding. It suits collaboration and switching between editors. It handles the lowest-level consistency and does not replace language-specific formatters.

- [pre-commit](https://pre-commit.com/): pre-commit runs formatters, lint, secret scans, and other checks before a commit. It helps keep basic errors out of Git history. Do not put very slow full-suite tests there or every commit will become painful.

- [pytest](https://docs.pytest.org/): pytest is a Python testing framework for unit, integration, and regression tests. After AI changes Python code, pytest can check whether old behavior was broken. Test real behavior; do not weaken assertions merely to make a test pass.

- [Hypothesis](https://hypothesis.readthedocs.io/): Hypothesis uses property-based testing to generate inputs and find edge cases. It suits parsers, algorithms, data transformations, and functions with large input spaces. It complements rather than replaces ordinary unit tests.

- [tox](https://tox.wiki/): tox runs tests across multiple Python environments. It suits libraries and tools that support multiple Python versions. For a single application with one environment, tox may not be a first priority.

- [Nox](https://nox.thea.codes/): Nox defines automated sessions in Python, such as testing, formatting, and documentation builds. It suits projects that want development tasks managed as code. It is more reusable than shell commands but requires maintaining the sessions themselves.

- [coverage.py](https://coverage.readthedocs.io/): coverage.py shows which code is exercised by Python tests. It helps find modules that no test reaches. Coverage numbers alone do not prove quality, but they identify unexecuted paths.

- [Vitest](https://vitest.dev/): Vitest is a JavaScript and TypeScript testing framework common in the Vite ecosystem. It suits frontend components, utility functions, and Node logic. After AI changes frontend code, Vitest provides a quick regression check.

- [Testing Library](https://testing-library.com/): Testing Library encourages testing interfaces as users see and operate them. It suits component tests and avoids testing implementation details. Focus on buttons, text, forms, and interaction results rather than internal variables.

- [Playwright](https://playwright.dev/): Playwright runs end-to-end tests in real browsers. It suits login, forms, navigation, pre-payment flows, and critical user paths. It is slower than unit tests, so cover key flows rather than every small piece of logic.

- [Pact](https://docs.pact.io/): Pact uses consumer-driven contract testing to check interface agreements between services. It suits frontend/backend, microservice, and third-party integrations. It may be unnecessary for a monolith, but becomes more valuable after splitting into services.

- [Schemathesis](https://schemathesis.readthedocs.io/): Schemathesis generates API tests from OpenAPI or GraphQL schemas. It suits API projects with an interface contract and can find boundary inputs and inconsistent responses. The contract must be correct first, or tests will follow an incorrect specification.

- [Locust](https://locust.io/): Locust uses Python to write load-test scripts that simulate users. It suits estimating interface and page behavior under concurrency. A small project does not need complex load testing immediately, but should know roughly how many requests critical endpoints can handle before launch.

Commercial testing tools can be compared by capability but are not linked. Cypress focuses on frontend end-to-end and component testing; k6 focuses on scripted load tests, performance testing, and cloud result analysis.

## 02.4 Security and Supply-Chain Gates

AI makes it faster to add dependencies, copy configuration, and generate workflows, and therefore faster to bring security problems into a repository. A solo project should first address the easiest failure points: dependency vulnerabilities, accidentally committed secrets, container and workflow configuration, licenses, and software bills of materials. The following tools do not guarantee security, but expose many obvious risks earlier.

- [OWASP Top 10](https://owasp.org/Top10/): OWASP Top 10 summarizes common web application security risks. It is useful as a checklist for access control, injection, configuration errors, and similar concerns. It is not a testing tool and should be combined with code review and automation.

- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/): ASVS turns application security requirements into checkable items. It suits acceptance of login, permissions, sessions, input validation, and encryption. A small project need not adopt every level at once; start with items relevant to critical functions.

- [OWASP SAMM](https://owaspsamm.org/): SAMM assesses software security maturity. A one-person project can use it for long-term improvement, identifying security work not yet habitual across requirements, development, testing, and operations. It is not a daily scanner and will not identify a vulnerable line directly.

- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/): The Cheat Sheet Series provides practical guidance on common security topics. Consult it before implementing authentication, file uploads, password storage, or logging. Its value is in topic-specific guidance rather than a generic security overview.

- [OpenSSF Scorecard](https://github.com/ossf/scorecard): OpenSSF Scorecard checks security-health indicators in open-source projects, such as branch protection, dependency updates, and security policy. It suits public repositories and reveals governance gaps. A score is a signal, not a security conclusion.

- [OSPS Baseline](https://baseline.openssf.org/): OSPS Baseline provides graduated security-control baselines for open-source projects. It suits setting minimum requirements for vulnerability reporting, release processes, and dependency management. Start with basic controls and raise requirements as project importance grows.

- [SLSA](https://slsa.dev/): SLSA focuses on the integrity of software build and release chains. It suits projects that need to establish build provenance and reduce supply-chain tampering risk. Early projects need not pursue a high level, but should understand the relationship between build scripts, released artifacts, and source code.

- [Sigstore](https://www.sigstore.dev/): Sigstore provides tools for signing and verifying software. It suits adding verifiable provenance to release artifacts, container images, or build attestations. It does not replace vulnerability scanning; it addresses whether an artifact came from a trusted build.

- [OSV](https://osv.dev/): OSV is an open vulnerability database containing known vulnerabilities across ecosystems. It suits dependency queries and automated scanning data. Judge findings against actual dependency versions rather than drawing conclusions from a vulnerability name alone.

- [CycloneDX](https://cyclonedx.org/): CycloneDX is a software bill of materials format. It records dependencies, components, and versions for later vulnerability tracking. It is a format standard and needs generation and scanning tools.

- [SPDX](https://spdx.dev/): SPDX expresses license and software bill-of-materials information. It suits open-source license compliance, dependency inventories, and release materials. For publicly distributed code, it reduces later uncertainty about dependency licenses.

- [Syft](https://github.com/anchore/syft): Syft generates an SBOM from code, container images, or a filesystem. It helps identify what dependencies a project actually contains. After generating an SBOM, use other tools for vulnerability or license checks.

- [Grype](https://github.com/anchore/grype): Grype scans SBOMs or container images for known vulnerabilities. It works well with Syft and as a basic CI check. Results still require human assessment of exploitability and remediation priority.

- [Trivy](https://github.com/aquasecurity/trivy): Trivy scans dependency vulnerabilities, container images, configuration, and secrets. It suits projects wanting several basic security checks in one tool. Broader scope can increase false positives, so manage rules and ignores carefully.

- [Gitleaks](https://github.com/gitleaks/gitleaks): Gitleaks checks repository history and current files for suspected secrets. Run it before commits or in CI to prevent tokens, private keys, and passwords from being committed. Deleting a file is not enough; rotate credentials that were exposed.

- [Bandit](https://bandit.readthedocs.io/): Bandit checks Python code for common security problems. It suits Python web, scripting, and automation projects. It catches dangerous patterns but cannot understand every business authorization rule, so human review remains necessary.

- [pip-audit](https://github.com/pypa/pip-audit): pip-audit checks Python dependencies for known vulnerabilities. It suits dependency gates in Python projects, especially alongside lock or requirements files. It handles dependency vulnerabilities, not bugs in your business code.

- [Renovate](https://docs.renovatebot.com/): Renovate automatically creates dependency-update PRs. It suits long-lived projects and prevents dependencies from remaining untouched for years. Control update frequency and grouping or PR noise can overwhelm work that matters.

- [zizmor](https://github.com/zizmorcore/zizmor): zizmor checks GitHub Actions workflows for security problems. It suits repositories that depend on CI/CD, especially public projects. It can find excessive permissions and dangerous triggers, but workflow logic still needs human confirmation.

- [Checkov](https://www.checkov.io/): Checkov checks infrastructure-as-code for security and compliance problems. It suits Terraform, Kubernetes, and cloud-resource configuration repositories. Projects without infrastructure code do not need to add it urgently.

## 02.5 Commits, Documentation, and Delivery

After an AI agent changes code, what remains is not the chat transcript but the Git history, documentation, interface descriptions, and release process. A solo project needs these even more because when you return weeks later, you are the next maintainer. These tools keep what changed, why it changed, how to use it, and how to release it in the repository.

- [Conventional Commits](https://www.conventionalcommits.org/): Conventional Commits defines a basic commit format such as feat, fix, and breaking change. It suits projects that generate changelogs, publish releases, or need readable history. Do not sacrifice specificity for format; state the actual change clearly.

- [commitlint](https://commitlint.js.org/): commitlint checks whether commit messages follow a convention. It suits teams and solo projects that want consistent commit formatting. It checks format, not whether the change itself is reasonable.

- [Keep a Changelog](https://keepachangelog.com/): Keep a Changelog explains how to maintain change records. It suits user-facing releases so users can see additions, fixes, removals, and breaking changes. It should not become a diary of every commit; record changes meaningful to users.

- [MkDocs](https://www.mkdocs.org/): MkDocs builds documentation sites from Markdown. It suits publishing specifications, tutorials, resource directories, and project documentation as a static site. You still need to write clear content; MkDocs only turns Markdown into browsable pages.

- [Material for MkDocs](https://squidfunk.github.io/mkdocs-material/): Material for MkDocs is a theme and feature extension for MkDocs. It suits sites that need search, navigation, code blocks, tabs, and a fuller reading experience. A theme cannot repair disorganized content; page structure still comes first.

- [Starlight](https://starlight.astro.build/): Starlight is an Astro-based documentation site tool. It suits stronger frontend capabilities, componentized pages, or documentation kept with an Astro project. For ordinary Markdown documentation, MkDocs is often simpler.

- [TypeDoc](https://typedoc.org/): TypeDoc generates API documentation from TypeScript source. It suits libraries and SDKs that need public functions, classes, and type descriptions. Organize source comments and exports first or the result will be an unreadable list of interfaces.

- [OpenAPI Generator](https://openapi-generator.tech/): OpenAPI Generator creates clients, server skeletons, or documentation from an OpenAPI contract. It suits stable interfaces, multi-language clients, and projects seeking to reduce repeated boilerplate. If the contract is wrong, generated code will be wrong too, so use it after defining the interface specification.

These tools address different stages. A small project should first establish a specification format, one coding agent, a test framework, and a few security checks, then add tools as actual maintenance pressure demands.
