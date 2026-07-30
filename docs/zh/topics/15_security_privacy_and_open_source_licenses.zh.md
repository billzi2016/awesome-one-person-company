# 15. 安全、隐私与开源许可证

安全、隐私和许可证不是“大公司才需要”的事情。一人公司更需要提前把边界定清楚，因为出问题时通常没有安全团队、法务团队和客服团队帮你兜底。第一版不用追求企业级完美，但至少要知道哪些秘密不能进仓库，哪些依赖不能随便升，哪些用户数据不能乱收，哪些开源许可证会影响产品交付。

## 15.1 密钥、凭证和配置

[OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) 适合作为密钥管理的起点。它讲的是 API key、数据库密码、SSH key、证书、session token 这些东西怎么存、怎么审计、怎么轮换。对一人公司来说，最实际的规则很简单：密钥不要写进代码，不要复制到文档，不要出现在日志里，也不要让所有环境共用同一把钥匙。

[GitHub secret scanning documentation](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) 适合处理 GitHub 仓库里的泄露风险。公共仓库会更容易暴露 token，一旦把真实凭证提交过，就不要只删掉那一行；应该撤销旧凭证、重新生成、检查访问日志，并确认部署环境已经更新。

[Mozilla SOPS](https://github.com/getsops/sops) 适合需要把加密配置放进仓库的项目。它能把 YAML、JSON、ENV 等配置加密后提交，只在部署或本地授权环境解密。一个人维护项目时，这比到处保存 `.env` 副本更容易回溯。

[Doppler](https://www.doppler.com/)、1Password Secrets Automation、Infisical Cloud、AWS Secrets Manager、Google Secret Manager、Azure Key Vault 这类商业或托管平台可以作为能力对照：它们通常提供团队权限、环境隔离、审计、轮换、部署集成和集中管理。这里不提供商业链接；选不选它们取决于项目是否已经有多环境、多成员、多服务或合规压力。

## 15.2 依赖、供应链和漏洞管理

[OWASP Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html) 适合建立依赖处理习惯。它的重点不是“看到漏洞就马上升级”，而是先判断漏洞是否影响你的运行环境、是否有可利用路径、升级会不会破坏业务，再安排修复和回归测试。

[OpenSSF Scorecard](https://github.com/ossf/scorecard) 可以用来观察开源项目的安全健康度，比如是否启用分支保护、是否有 CI、是否有依赖更新、是否有安全策略。它不能替你决定一个库能不能用，但能让你少一点盲选。

[SLSA](https://slsa.dev/) 关注软件供应链完整性，适合理解构建过程、来源证明、发布物和篡改风险。一个小项目未必需要完整落地高级别 SLSA，但应该至少知道：发布物从哪里来、谁构建的、构建时用了什么依赖、是否能复现或追踪。

[Sigstore](https://www.sigstore.dev/) 适合了解软件签名和发布物验证。对一人公司来说，最常见的使用场景是验证镜像、包或发布文件没有被中间环节替换。

[Dependabot](https://docs.github.com/en/code-security/dependabot) 和 Renovate 可以自动提出依赖更新。自动更新本身不是安全；真正有用的是把更新拆小、跑测试、看 changelog，并避免一次性升级一堆关键依赖。

[OSV](https://osv.dev/) 提供开源漏洞数据库和查询工具，适合检查依赖是否命中已知漏洞。它更适合作为自动化检查的一部分，而不是偶尔手动搜一下。

Snyk、Socket、Mend、Aikido、GitHub Advanced Security、GitLab Ultimate 这类商业安全平台可以作为能力对照：它们通常覆盖依赖漏洞、恶意包检测、代码扫描、许可证风险、secret 检测和安全报告。这里不提供商业链接；一人公司可以先从开源检查和仓库自带能力开始，等项目复杂度上来再考虑托管平台。

## 15.3 SBOM、包清单和发布可追溯

[CycloneDX](https://cyclonedx.org/) 是常见的 SBOM 标准之一，覆盖软件组件、服务、依赖、漏洞和许可证信息。它适合在交付给企业客户、政府客户、医疗/工业相关客户，或者需要清楚说明软件组成时使用。

[SPDX](https://spdx.dev/) 同样用于软件包数据交换，尤其适合许可证、组件和合规记录。SPDX License List 提供标准化许可证标识，能减少“MIT License”“MIT”“Expat”这类命名混乱。

[Syft](https://github.com/anchore/syft) 可以从容器镜像和文件系统生成 SBOM。[Grype](https://github.com/anchore/grype) 可以基于 SBOM 或镜像做漏洞扫描。一个人维护部署时，这两个工具适合放在 release 检查里，至少知道自己发布了什么。

[Trivy](https://github.com/aquasecurity/trivy) 覆盖容器镜像、文件系统、Git 仓库、Kubernetes 配置、IaC 和依赖扫描。它适合做第一层安全检查，尤其是容器和 IaC 项目。

FOSSA、Black Duck、Mend、Sonatype Lifecycle、GitHub Dependency Graph 这类商业或托管能力可以作为对照：它们通常提供许可证策略、SBOM 管理、组织级报表、漏洞 SLA 和审计材料。这里不提供商业链接；如果你的客户不会要求审计材料，先用轻量工具把包清单和扫描流程跑起来就够了。

## 15.4 Web 应用安全基础

[OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) 是 Web 安全的长期入口。它不是一本从头读到尾的书，而是遇到身份、授权、日志、上传、CSRF、XSS、SQL 注入、API 安全、TLS、错误处理时按主题查。

[OWASP Top 10](https://owasp.org/www-project-top-ten/) 适合建立基本风险地图。对一人公司最常见的是权限判断写散了、后台接口没保护好、文件上传没限制、错误信息泄露、依赖过旧、日志里有敏感信息。

[OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) 适合把安全要求写成验收标准。如果产品涉及账号、支付、企业客户或敏感数据，至少应该选一部分 ASVS 条目放进 specs，而不是上线后才凭感觉补。

[OWASP API Security Top 10](https://owasp.org/www-project-api-security/) 适合 API 项目。很多一人公司产品的风险不在页面，而在接口：对象级权限、批量导出、过宽 token、缺少速率限制、错误的租户隔离。

[CSP Evaluator](https://csp-evaluator.withgoogle.com/) 可以检查 Content Security Policy 是否过宽。[Security Headers](https://securityheaders.com/) 可以快速看 HTTP 安全头。它们不能替代代码审查，但适合上线前发现低级配置问题。

Cloudflare、Fastly、Akamai、AWS WAF、Google Cloud Armor、Azure Web Application Firewall 这类商业边缘和 WAF 平台可以作为能力对照：它们通常提供 CDN、DDoS 缓解、WAF 规则、bot 管理、速率限制和边缘访问控制。这里不提供商业链接；如果产品还没有稳定流量，先把应用层权限、日志和备份做好更重要。

## 15.5 隐私、数据处理和最小化收集

[FTC Start with Security](https://www.ftc.gov/business-guidance/small-businesses/cybersecurity/start-with-security) 面向企业讲基本安全和数据处理，适合小团队建立现实规则。能不收的数据就不收，能缩短保存时间就不要长期保存，能匿名统计就不要绑定到具体用户。

[NIST Privacy Framework](https://www.nist.gov/privacy-framework) 适合理解隐私风险管理。它不会替你写隐私政策，但能提醒你把数据识别、治理、控制、沟通和保护分开看。

[ICO data protection self assessment](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/accountability-framework/) 可作为隐私治理清单参考。即使你的业务不在英国，它也能帮助检查：为什么收集、保存多久、谁能访问、用户如何删除、发生泄露时怎么处理。

[Cookie Consent](https://github.com/orestbida/cookieconsent) 和 [Klaro](https://github.com/kiprotect/klaro) 是开源 cookie 同意管理方案，适合有分析脚本、广告脚本或第三方嵌入的站点。不要为了装统计工具就默认把所有用户数据都交给第三方。

OneTrust、Didomi、Cookiebot、Termly、iubenda、Osano 这类商业隐私和同意管理平台可以作为能力对照：它们通常提供 cookie 扫描、同意横幅、政策模板、地区规则和审计记录。这里不提供商业链接；如果你只是一个早期产品，先把收集的数据和第三方脚本列清楚。

## 15.6 开源许可证选择

[Choose a License](https://choosealicense.com/) 适合快速理解 MIT、Apache-2.0、GPL、AGPL 等常见许可证的差异。它不是法律意见，但能帮你避免“没写许可证所以大家随便用”的误解。

[Open Source Initiative Licenses](https://opensource.org/licenses) 收录 OSI 批准的许可证。需要判断一个许可证是否被广泛认作开源时，可以先查这里。

[SPDX License List](https://spdx.org/licenses/) 提供标准许可证 ID。写 `MIT`、`Apache-2.0`、`GPL-3.0-only`、`AGPL-3.0-or-later` 这种标准表达，比在 README 里写模糊描述更容易被工具识别。

[REUSE Specification](https://reuse.software/spec/) 适合给每个文件明确版权和许可证信息。普通小项目未必一开始就需要完整 REUSE，但如果你把代码、文档、图片、模板混在一起，它能减少后续整理成本。

[Licensee](https://github.com/licensee/licensee) 是 GitHub 使用的许可证检测工具之一，适合检查仓库许可证是否能被识别。[ScanCode Toolkit](https://github.com/nexB/scancode-toolkit) 可以做更细的许可证和版权扫描。

如果只是发布本项目这种资料目录和模板，MIT 通常足够简单；如果复制了第三方内容、图片、长文本、数据表或代码片段，就不能靠 MIT 掩盖来源问题。收录链接可以，复制内容要看原许可证和引用范围。

## 15.7 一人公司的最低安全清单

开工前先做这些：

- 仓库启用分支保护和 PR review。
- `.env`、密钥、token、证书不进入仓库。
- 生产、测试、本地环境使用不同凭证。
- 后台页面和管理接口必须有权限检查。
- 上传文件限制类型、大小和访问权限。
- 支付 webhook 必须验签。
- 日志不记录密码、token、支付卡号、身份证件或完整敏感请求。
- 依赖更新必须跑测试，不能盲目合并。
- 数据库有备份和恢复演练。
- README、LICENSE、隐私说明和第三方服务清单保持同步。

## 15.8 选择顺序

一人公司不要一开始就买一堆安全平台。更稳的顺序是：先把密钥、权限、备份、日志、依赖更新和许可证写清楚；然后用开源扫描工具和仓库内置能力做自动检查；等客户、合规、企业销售或数据敏感度真的提高，再考虑商业安全、隐私和合规平台。

安全不是单独的一章任务。每次加登录、支付、上传、API、自动化任务、第三方集成和数据分析时，都要顺手更新对应的安全和隐私检查。
