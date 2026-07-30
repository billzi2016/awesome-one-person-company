# 产品需求文档

## 1. 产品定位

Awesome One-Person Company 是一个英文、端到端的精选资源目录，服务于独立创始人、个体经营者和希望以一位主要负责人运营互联网业务的读者。它覆盖从机会验证到构建、发布、运营、销售、合规和长期维护的完整链路。

本项目不是客户获取技巧合集，也不是工具广告目录。它的核心价值是帮助读者在每个经营阶段找到可核实、可实际采用、并能理解限制条件的资源、项目、规范和案例。

## 2. 目标读者

- 独立开发者和技术型个体经营者。
- 用自动化、外包和成熟组件支持一人运营的产品创始人。
- 需要建立或维护小型互联网产品、服务或数字业务的读者。

## 3. 内容规模与质量

每个 Topic 的最终目标是 50–100 条可核实英文链接，24 个 Topic 合计的目标范围为 1,200–2,400 条。数量不是准入理由：每条链接都必须有明确来源、适用阶段、读者价值、限制条件和唯一分类。

不收录垃圾内容、无关聚合、关键词堆砌、未披露推广、广告、空泛励志内容、无法核实的收入叙事或与一人运营无直接关系的资源。允许收录成熟的脚手架、服务、协议、开源项目和商业工具，但必须以能力、适用条件和限制分类，不能写成推广文案。

## 4. Topic 优先顺序

0. Recommended Stacks：按实际项目场景整理可组合的技术栈方案，例如 Vue + Django、Spring Boot + Vue、Next.js + 托管身份平台等；每套组合必须说明适合什么项目、能省掉哪些工作、主要限制和替换选项。商业平台只列名称，不提供商业链接。
1. Opportunity Validation：需求验证、客户研究、定位、预售和定价。
2. AI Coding Tools & Spec-Driven Development：AI 编程、规格驱动开发、代码质量和交付流程。
3. Full-Stack SaaS Starters：可复用的全栈产品基础、租户、账户和发布起点。
4. Authentication & Identity：身份、权限、组织、委托授权和账户生命周期。
5. Backend as a Service：托管后端、实时能力、文件、数据库和快速原型基础。
6. Frontend Scaffolds：前端框架、组件、后台界面、表单和落地页基础。
7. Backend Scaffolds：后端框架、管理后台、权限、业务模块和企业级脚手架。
8. Databases & ORMs：关系型与本地数据库、缓存、数据访问层、迁移和备份。
9. Payments, Billing & Tax：支付、订阅、用量计费、发票、退款和税务处理。
10. Email, Notifications & CRM：事务通知、营销触达、客户关系和生命周期管理。
11. Storage, Media & CDN：对象存储、上传、媒体处理、内容分发和数字交付。
12. APIs, Protocols & Integrations：接口设计、授权协议、Webhook、集成和互操作性。
13. Automation, Agent Skills & Background Jobs：自动化、Agent Skills、队列、定时任务和长任务。
14. DevOps & Deployment：部署、持续交付、环境、备份、成本和运行维护。
15. Security, Privacy & Open-Source Licenses：密钥、供应链、隐私、许可和合规。
16. Observability, Feature Flags & Reliability：错误追踪、日志、指标、灰度和可靠性。
17. Data & Product Analytics：埋点、分析、实验、报表和数据决策。
18. Distribution, Sales & Customer Support：内容、搜索、销售、客户支持和留存。
19. Finance, Legal & Operations：现金流、合同、记账、流程和日常经营。
20. Reusable Domain Engines, Mobile, Localization & Marketplace Building：领域引擎、跨端、多语言、本地化和平台业务基础。
21. U.S. Funding & Non-Dilutive Capital：只收录美国的政府资助、研究型资助、非稀释资金、资格规则、申请流程与合规要求；不收录其他国家或地区的 funding 项目。
22. Open-Source Licenses：整理开源协议、源可用协议、内容许可证和商业使用风险，例如 MIT、Apache-2.0、GPL、AGPL、LGPL、MPL、BSD、CC、SSPL、BUSL 等；必须说明用途、义务、限制、商业闭源风险和兼容注意事项。
23. Design Patterns & Principles：整理一人公司产品开发中常用的设计原则和设计模式，例如 DRY、KISS、SOLID、YAGNI、关注点分离、组合优先、Adapter、Strategy、Repository、Factory、Observer、事件驱动等；必须说明什么时候用、什么时候不用、如何避免过度设计。

## 5. 成功标准

- 对外英文 README 与文档能让读者按经营阶段和技术决策快速定位资源。
- 每个 Topic 达到 50–100 条已核实链接，并拥有清晰分类而非平铺列表。
- 所有资源都经过来源、相关性、适用条件和广告/垃圾内容筛选。
- 新增内容严格遵循 specs 的阶段性收集、来源核实与最终检查流程。

## 6. Skill 交付物

项目必须包含 `skill/` 目录，作为可直接交给 AI 使用的一人公司构建工作流。该 skill 不是普通目录页，而是面向“我有一个商业计划，请帮我判断并执行”的操作说明。

`skill/` 分为中文和英文两层：

- `skill/zh/`：中文源版本，当前阶段优先维护。
- `skill/en/`：英文翻译版本，翻译阶段再同步，不得在中文内容阶段随手翻译。

Skill 至少要覆盖以下能力：

1. 商业计划可行性分析：判断需求、目标客户、替代方案、进入壁垒、交付压力和持续维护压力。
2. 靠谱程度评估：指出最弱假设、最可能失败的环节、必须先验证的问题，以及不能用空泛乐观替代证据的地方。
3. 技术栈建议：结合 24 个 Topic 和 Recommended Stacks，给出适合一人公司执行的前端、后端、数据库、身份、支付、部署、监控和自动化组合。
4. Funding 判断：只围绕美国 funding，分析是否适合 SBIR/STTR、grant、prize、采购相邻项目或其他非稀释资金；不能把 funding 写成保证能拿钱。
5. 网站搭建路径：把商业计划拆成 landing page、认证、核心功能、计费、客服、数据分析、部署和上线检查。
6. Token 节省：要求 AI 先读取最相关 topic 和 skill 分段，再进入具体分析，避免重复搜索和重复解释基础概念。
7. 输出格式：必须给出清晰结论、证据缺口、优先级、下一步任务、风险和验收标准；不能只给泛泛建议。

Skill 内容应保持可执行、可复用、低废话。它的目标是让读者输入自己的商业计划后，AI 能完成一套从可行性判断到构建路径的完整分析。
