# 09. 支付、计费与税务

支付不是接一个按钮。SaaS 需要处理套餐、试用、订阅状态、用量、发票、退款、失败重试、webhook、税务和账单归属。一个人做产品时，最危险的是把“收款成功”误当成“计费系统完成”。用户能不能访问功能、账单算给谁、取消后什么时候停权、退款后数据怎么处理，都要在产品里写清楚。

## 09.1 先分清收款、计费和税务

收款平台负责处理支付方式、风控、退款和部分账务动作；计费系统负责套餐、订阅、用量、发票和客户账单；税务规则决定你是否需要收税、在哪些地区收、收多少、怎么申报。三者可以由同一家商业平台提供，也可以拆开。拆开会更灵活，但集成和对账成本会上升。

- 收款适合先解决“客户怎么付钱”。早期可以先用成熟商业平台收信用卡、银行卡或本地支付方式。限制是支付成功不等于订阅状态、权限和发票都正确。

- 订阅计费适合处理月付、年付、试用、升级、降级、取消、宽限期和失败重试。它决定客户在什么时间为哪个套餐付多少钱。不要把订阅状态只存在支付平台里，产品自己的权限和账单归属也要能解释。

- 用量计费适合 API、AI token、存储、调用次数、席位以外的资源消耗。它需要可靠采集事件、聚合用量、处理延迟和重复事件。用量计费看起来灵活，但用户更容易担心账单不可预测。

- 税务处理适合在产品开始跨州、跨国家或销售数字产品时认真设计。美国联邦税、州销售税、增值税和平台代收规则不是同一件事。公开内容只能提供资料入口，具体申报和税务判断要交给会计或税务专业人士。

## 09.2 开源计费和用量计量

开源计费工具适合想控制账单数据、支持复杂定价或避免完全绑定商业计费平台的人。它们不会消除支付和税务问题，只是把订阅、用量、发票和计费逻辑放到你能控制的系统里。一人公司采用前要确认自己是否愿意维护账单基础设施，因为计费出错会直接影响收入和信任。

- [Lago](https://github.com/getlago/lago)：Lago 是开源计费平台，支持订阅、用量计费、计量、发票和支付编排。它适合 B2B SaaS、API、AI 产品和混合定价模型。它功能完整，也意味着你要理解客户、计划、用量、发票和支付平台之间的关系。

- [Lago 文档](https://docs.getlago.com/)：Lago 文档解释产品目录、账单、费用、客户、优惠券和集成方式。采用 Lago 前应该先看文档，确认它是否覆盖你的定价方式。不要先接入再倒推产品定价，否则计费模型会被工具牵着走。

- [OpenMeter](https://github.com/openmeterio/openmeter)：OpenMeter 是开源用量计量和计费平台，适合 AI、API、DevTool 和基础设施类产品记录使用量、限制额度和生成账单。它适合按调用、token、事件、存储或计算资源收费的产品。它通常需要事件采集、聚合和账单系统配合，不只是一个简单计数器。

- [OpenMeter 文档](https://openmeter.io/docs/get-started/overview)：这份文档说明 OpenMeter 如何收集用量、计算 meter、管理限制和连接计费。它适合在设计用量计费前理解事件、subject、meter 和 entitlement。使用时要先定义清楚每个事件代表什么，避免之后无法对账。

- [Kill Bill](https://killbill.io/)：Kill Bill 是开源订阅计费和支付平台，适合复杂订阅、账单、支付网关和多租户计费场景。它适合需要高度控制计费系统的项目。对早期一人 SaaS 来说，它可能过重，除非计费复杂度本身就是核心问题。

- [Kill Bill 文档](https://killbill.github.io/killbill-docs/)：Kill Bill 文档覆盖 catalog、订阅、发票、支付、插件、税务和部署。采用前应先看核心概念，确认它是否适合你的套餐和支付流程。它不是“接入就能收费”的轻量工具，更像一套可控的计费基础设施。

- [OpenCost](https://www.opencost.io/)：OpenCost 用于 Kubernetes 成本监控和分摊。它适合基础设施产品、内部平台或需要把云资源成本映射到客户或团队的场景。它不是支付系统，但能帮助理解成本和定价之间的关系。

- [Moesif API Monetization 文档](https://www.moesif.com/docs/api-monetization/overview/)：这份文档讲 API 产品如何处理用量、套餐、计费和商业化流程。它适合理解 API monetization 的概念。具体平台是否采用，要看你的 API 是否真的适合按量收费。

商业支付、订阅和收款平台可作为对照，但不提供商业链接。Stripe 偏开发者 API、订阅和支付生态；Paddle 偏 merchant of record 和软件税务处理；Lemon Squeezy 偏数字产品和简单软件销售；Chargebee 偏订阅运营和收入流程；Recurly 偏复杂订阅生命周期；PayPal 偏钱包支付和用户熟悉度；Adyen 偏大型商户、多地区收单和企业支付；Braintree 偏卡支付、PayPal 生态和应用内支付。

## 09.3 Webhook、幂等和账单状态

支付系统和产品系统之间通常靠 webhook 同步事件。客户付款、订阅取消、支付失败、退款和争议都可能异步发生。产品不能只在前端 checkout 成功页里开通功能；真正可信的是服务端收到并处理了可验证事件。幂等、重试和事件顺序都要处理，否则同一个账单事件可能被处理两次或漏处理。

- [CloudEvents](https://cloudevents.io/)：CloudEvents 是描述事件数据的规范，适合统一事件格式。它适合用量计量、webhook、后台任务和跨系统事件流。采用它能减少每个服务自造事件字段的问题，但业务语义仍要自己定义。

- [Webhook Standard](https://www.standardwebhooks.com/)：Standard Webhooks 试图统一 webhook 的签名和验证方式。它适合理解如何验证事件来源、时间戳和重放风险。即使不用该标准，也应该为自己的 webhook 处理保留签名验证、幂等键和日志。

- [RFC 7231](https://www.rfc-editor.org/rfc/rfc7231)：RFC 7231 里包含 HTTP 方法语义，是理解 GET、POST、PUT、DELETE 等行为的重要基础。做支付和账单 API 时，方法语义会影响幂等和重试设计。不要让会改变账单状态的操作看起来像普通读取。

- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110)：RFC 9110 是 HTTP 语义的更新文档。它适合查方法、安全性、幂等性和状态码等概念。设计账单 API、退款 API 或 webhook 接口时，HTTP 语义要和业务后果一致。

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html)：OpenAPI 可以把账单 API、webhook payload 和内部计费接口写成契约。它适合前后端、后台任务和第三方集成共享接口定义。接口写清楚后，AI 改代码更不容易改坏支付字段。

商业平台的 webhook 设计可作为对照，但不提供商业链接。Stripe webhooks 偏事件类型、签名验证和重试；Paddle webhooks 偏订阅、交易和 merchant of record 事件；PayPal webhooks 偏钱包支付、订单和争议事件；Adyen webhooks 偏企业支付、收单和风控事件。

## 09.4 发票、退款和税务资料

发票、退款和税务不是“以后再补”的小事。B2B 客户会要发票、公司抬头、税号、采购流程和退款说明；跨地区销售会涉及不同税种和申报规则。这里不提供税务建议，只收录理解规则和找权威入口需要的资料。

- [IRS Publication 334](https://www.irs.gov/publications/p334)：IRS Publication 334 是面向小企业和自雇个人的美国联邦税资料。它适合理解 business income、费用、记录和报税基本概念。它不是各州销售税指南，也不能替代会计意见。

- [IRS small business starting or ending a business FAQ](https://www.irs.gov/faqs/small-business-self-employed-other-business/starting-or-ending-a-business)：IRS FAQ 说明一些小企业开始或结束业务时常见联邦税问题，并提醒销售税属于州税问题。它适合确认“销售税该问州税务部门”这一边界。做 SaaS 时不要把 IRS 联邦资料误当成州销售税规则。

- [IRS Form 1099-K](https://www.irs.gov/businesses/understanding-your-form-1099-k)：Form 1099-K 关系到支付平台和第三方结算网络的付款报告。它适合理解支付平台报告收入时可能出现的税务文件。收到 1099-K 不等于收入分类已经完成，仍要和账簿核对。

- [IRS Self-Employed Individuals Tax Center](https://www.irs.gov/businesses/small-businesses-self-employed/self-employed-individuals-tax-center)：这个入口汇总自雇者联邦税、估算税和相关表格资料。它适合一人公司理解联邦层面的基础义务。具体业务结构和州税仍需要单独核实。

- [Streamlined Sales Tax](https://www.streamlinedsalestax.org/)：Streamlined Sales Tax 是美国州销售税简化合作项目的资料入口。它适合理解部分州之间的销售税协调机制。具体是否需要注册、征收和申报，仍要按州和业务类型核实。

- [U.S. state revenue departments](https://www.irs.gov/businesses/small-businesses-self-employed/state-government-websites)：IRS 提供的州政府网站入口可用于查各州税务部门。美国销售税通常要看州规则。做数字产品或 SaaS 时，不要只按公司所在地判断。

商业税务自动化平台可作为对照，但不提供商业链接。Avalara 偏销售税和企业税务自动化；TaxJar 偏美国销售税计算和申报辅助；Stripe Tax 偏嵌入 Stripe 支付流的税务计算；Paddle Merchant of Record 偏软件销售中的代收代缴和商户记录；Lemon Squeezy Merchant of Record 偏数字产品销售里的商户记录和税务处理。

## 09.5 价格页和账单体验

技术接好了，用户仍然需要看懂价格。价格页应该说清套餐、限制、是否自动续费、取消方式、退款规则和超额收费。账单页要让用户看到当前计划、下一次扣款、用量、发票和付款方式。一人公司如果不把这些写清楚，客服压力会直接回到自己身上。

- 固定订阅适合价值稳定、用量差异不大的产品。它容易理解，也容易预测收入。限制是重度用户和轻度用户付同样价格，长期可能影响毛利或转化。

- 按席位收费适合团队协作、B2B 工具和账号数与价值相关的产品。它便于采购理解。限制是用户可能为了省钱共享账号，权限和审计设计要跟上。

- 用量计费适合 API、AI、存储、转码、爬取和计算资源。它能把收入和成本更直接对应。限制是用户会担心账单不可控，所以需要限额、提醒和清晰仪表盘。

- 混合计费适合基础订阅加超额用量、功能包或企业合同。它能同时保留可预测收入和扩展空间。限制是计费解释成本高，账单页和客服说明必须足够清楚。

## 09.6 选择顺序

早期一人 SaaS 可以先用商业收款平台跑通订阅和退款，但产品自己的订阅状态、权限和账单归属必须保存在可审查的数据模型里。如果产品按 API、AI token 或资源消耗收费，尽早设计用量事件和幂等处理，再考虑 OpenMeter、Lago 或 Kill Bill。税务和发票不要靠猜，公开资料只能帮你知道要问什么，真正申报和合规要交给专业人士。
