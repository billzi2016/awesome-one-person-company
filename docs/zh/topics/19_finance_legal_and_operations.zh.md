# 19. 财务、法律与运营

一人公司最大的运营风险，往往不是代码写不出来，而是现金流、合同、税务、退款、发票、账号权限、数据备份和日常流程没人管。这里不是法律或税务建议，而是把常见资料入口和运营清单放在一起，帮助你知道什么时候自己处理，什么时候找专业人士。

## 19.1 商业计划和启动成本

[SBA Write your business plan](https://www.sba.gov/business-guide/plan-your-business/write-your-business-plan) 适合写第一版商业计划。它强调商业计划不是融资作文，而是帮助你想清楚结构、运营和增长路径。对一人公司来说，计划可以短，但必须回答目标客户、收入模型、成本、渠道、风险和执行顺序。

[SBA Calculate your startup costs](https://www.sba.gov/business-guide/plan-your-business/calculate-your-startup-costs) 适合估算启动成本和盈亏平衡。它把成本分成一次性费用和月度费用，这对小产品很实用：域名、托管、设计、法律、会计、软件订阅、广告、市场研究、网站制作、保险，都要先列出来。

[SCORE Business Templates](https://www.score.org/templates-resources) 提供业务计划、财务、营销和运营模板。它适合作为空白表格起点，不要把模板内容当成已经验证过的市场结论。

[Lean Canvas](https://www.leanfoundry.com/tools/lean-canvas) 适合把问题、客户、渠道、收入、成本和优势压到一页。它不是正式财务模型，但适合早期快速对齐。

LivePlan、Causal、Fathom、Finmark、Forecastr 这类商业计划和财务建模平台可以作为能力对照：它们通常提供预测、场景分析、现金流、报表、预算和投资人材料。这里不提供商业链接；一人公司早期用 spreadsheet 也可以，关键是每月更新。

## 19.2 公司结构、注册和税务资料入口

[SBA Choose a business structure](https://www.sba.gov/business-guide/launch-your-business/choose-business-structure) 适合了解 sole proprietorship、LLC、corporation 等结构的基本差异。SBA 明确提醒：business structure 会影响日常运营、税、融资能力、文书工作和个人责任。具体选择要结合州规则、风险、税务和融资计划。

[IRS Small business and self-employed tax center](https://www.irs.gov/businesses/small-businesses-self-employed) 是美国小企业和自雇税务入口。[IRS Self-employed individuals tax center](https://www.irs.gov/businesses/small-businesses-self-employed/self-employed-individuals-tax-center) 适合自雇、独立承包和个体经营者查看年度报税、季度预估税、自雇税等基础义务。

[IRS Employer ID Numbers](https://www.irs.gov/businesses/small-businesses-self-employed/employer-id-numbers) 适合了解 EIN。即使没有员工，银行账户、支付平台、税务表格、供应商和客户合同有时也会要求 EIN。

[State business registration pages](https://www.usa.gov/register-business) 可以从 USA.gov 入口查各州注册要求。州级要求差异很大，不要把某个州的经验直接套到另一个州。

LegalZoom、Stripe Atlas、Clerky、Firstbase、Doola、Bizee 这类商业注册和公司服务平台可以作为能力对照：它们通常提供公司设立、registered agent、EIN、模板文件、合规提醒和地址服务。这里不提供商业链接；如果业务涉及高责任、高收入或外州/跨境问题，应考虑专业律师或会计。

## 19.3 银行、支付账户和现金流

现金流要按月看。至少分清楚：一次性收入、订阅收入、退款、税费、平台手续费、云成本、软件订阅、外包成本、广告成本、会计法律费用和个人提款。不要只看收款平台余额。

[SBA Manage your finances](https://www.sba.gov/business-guide/manage-your-business/manage-your-finances) 适合作为财务管理入口，覆盖银行、会计、预算、贷款和现金流方向。

[Wave Accounting](https://github.com/topics/accounting) 没有一个统一开源替代入口；如果需要开源记账，可以看 [GnuCash](https://github.com/Gnucash/gnucash) 和 [Akaunting](https://github.com/akaunting/akaunting)。GnuCash 更偏桌面复式记账，Akaunting 更偏 Web 小企业会计。

[Actual Budget](https://github.com/actualbudget/actual) 适合预算和现金流跟踪。它不是完整会计系统，但对个人和小业务预算很实用。

Mercury、Relay、Novo、Brex、Wise Business、QuickBooks Checking 这类商业银行和账户平台可以作为能力对照：它们通常提供商业账户、虚拟卡、ACH、团队权限、费用分类、会计集成和国际收付款。这里不提供商业链接；选择前要确认适用地区、费用、FDIC/保障结构、支付平台兼容和导出能力。

## 19.4 记账、发票和税务协作

记账不是年底补救。每月都要整理收入、费用、退款、手续费、应收、应付、税务预留和订阅成本。最少也要把支付平台、银行、会计系统、发票和合同编号对起来。

[GnuCash](https://github.com/Gnucash/gnucash) 适合本地复式记账。[Akaunting](https://github.com/akaunting/akaunting) 适合 Web 化小企业会计、发票和客户管理。[Invoice Ninja](https://github.com/invoiceninja/invoiceninja) 适合发票、报价、付款和客户门户。

[Firefly III](https://github.com/firefly-iii/firefly-iii) 更偏个人财务和预算管理，也可以帮助个体经营者理解现金流，但不能替代正式会计。

QuickBooks、Xero、FreshBooks、Bench、Pilot、TaxJar、Avalara 这类商业会计、税务和发票平台可以作为能力对照：它们通常提供银行同步、发票、费用分类、报表、销售税、会计协作和税务资料。这里不提供商业链接；如果开始跨州销售、订阅收入增长或 B2B 合同变多，应尽早找会计确认流程。

## 19.5 合同、条款和政策

合同要把交付边界写清楚：服务内容、价格、付款时间、退款、修改次数、交付物、知识产权、保密、终止、责任限制、支持范围和争议处理。越是小项目，越不能靠聊天记录含糊推进。

[FTC business guidance](https://www.ftc.gov/business-guidance) 适合查看消费者保护、广告、隐私、安全和行业规则入口。[FTC Advertising and Marketing Basics](https://www.ftc.gov/business-guidance/advertising-marketing) 适合避免夸大宣传、虚假承诺和未披露推广。

[TermsFeed](https://www.termsfeed.com/)、Termly、iubenda、PrivacyPolicies、Rocket Lawyer、LegalZoom 这类商业政策和合同平台可以作为能力对照：它们通常提供隐私政策、服务条款、cookie 政策、合同模板和合规提醒。这里不提供商业链接；模板只能作为起点，不能替代具体法律判断。

[Creative Commons License Chooser](https://chooser-beta.creativecommons.org/) 适合内容、图片、资料类作品选择 CC 许可证。[Choose a License](https://choosealicense.com/) 适合软件开源许可证选择。内容、代码、数据、图片和模板可能需要不同许可证，不要全部混成一个文件处理。

## 19.6 保险、风险和责任边界

一人公司也可能需要保险，尤其是咨询、企业软件、数据处理、专业建议、插件、支付、健康、金融、教育或线下服务场景。常见类型包括 general liability、professional liability/errors and omissions、cyber liability、business property、workers' compensation 等。是否需要取决于业务、合同、州规则和客户要求。

[SBA Get business insurance](https://www.sba.gov/business-guide/launch-your-business/get-business-insurance) 适合了解常见商业保险类型和选择理由。它不是报价工具，但能帮助你知道该问什么。

Hiscox、Next Insurance、The Hartford、biBERK、Coalition、Travelers 这类商业保险平台或保险公司可以作为能力对照：它们通常提供责任险、E&O、cyber、商业财产、报价和保单管理。这里不提供商业链接；如果客户合同要求保险，要先确认额度、免赔、地域和排除条款。

## 19.7 运营流程和账号治理

一个人也要写 SOP。不是为了官僚，而是为了避免所有事情只存在脑子里。至少要有：

- 新客户 onboarding。
- 退款和取消。
- 支付失败处理。
- 数据导出和删除。
- 密钥轮换。
- 备份和恢复。
- 发布和回滚。
- 客服分类。
- 月度财务结账。
- 供应商和订阅检查。

[Runbooks](https://sre.google/sre-book/table-of-contents/) 可以从 SRE 资料里借概念：遇到可重复问题时，写下触发条件、处理步骤、验证方式和升级路径。一人公司不需要复杂值班制度，但需要能在疲劳时照着做。

[OpenProject](https://github.com/opf/openproject)、Plane、Huly、Kanboard、Taiga 这类开源项目管理工具可以承接运营任务。Linear、Trello、Asana、ClickUp、Notion、Airtable 这类商业工具可以作为能力对照：它们通常提供任务、表格、流程、文档、提醒和协作。这里不提供商业链接；工具不重要，重要的是任务能按月关闭。

## 19.8 供应商、订阅和成本审计

一人公司很容易被订阅费慢慢吃掉。每月检查一次：

- 云服务器和数据库。
- 域名、邮箱、CDN、存储。
- AI API、模型平台和自动化工具。
- 支付、税务、记账、客服、CRM。
- 设计、图片、字体、模板、数据源。
- 没有使用但还在扣费的订阅。

[OpenCost](https://github.com/opencost/opencost) 适合 Kubernetes 成本监控。[Infracost](https://github.com/infracost/infracost) 适合在 Terraform 变更前估算云成本。不是所有小项目都需要它们，但云成本开始不透明时要及时引入。

AWS Cost Explorer、Google Cloud Billing、Azure Cost Management、Vantage、CloudZero、Kubecost 这类商业或托管成本平台可以作为能力对照：它们通常提供成本分摊、预算、异常检测、标签治理、Kubernetes 成本和预测。这里不提供商业链接；先从预算上限和月度审计开始。

## 19.9 一人公司的月度运营检查

每月固定做一次：

- 对账：银行、支付平台、发票、退款、手续费。
- 税务预留：按实际收入和地区要求预留，不要把总收入当可花现金。
- 成本审计：删除不用的订阅和资源。
- 客户检查：续费、流失、退款、支持量。
- 合同检查：即将到期、未付款、交付边界。
- 安全检查：密钥、权限、备份、依赖。
- 内容检查：哪些页面带来线索或收入。
- 产品检查：哪些功能没人用，哪些问题重复出现。

## 19.10 选择顺序

刚开始时，先用 spreadsheet 管现金流、成本和客户，配一个商业银行账户和清楚的文件夹结构。开始收费后，加会计系统、发票、退款流程、税务预留和月度结账。进入 B2B 或高客单价后，再补合同模板、保险、CRM、权限管理、合规记录和专业顾问。

财务、法律和运营的底线是可追溯。钱从哪里来、花到哪里去、谁承诺了什么、数据放在哪里、出问题怎么处理，这些都应该能查到。
