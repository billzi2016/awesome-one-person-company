# 10. 邮件、通知与 CRM

邮件和客户管理不是增长黑魔法，先解决的是基本经营问题：用户注册后能不能收到确认邮件，付款失败能不能提醒，客户问题能不能追踪，潜在客户有没有后续跟进。一人公司要少用“全渠道自动化”这种大词，先把事务邮件、产品通知、客服 inbox 和客户记录分清楚。

## 10.1 事务邮件和送达基础

事务邮件包括注册确认、密码重置、账单、订单、邀请、导出完成和安全提醒。它们不是营销邮件，用户通常是在等这封信。事务邮件最重要的是送达、可追踪、可重试和模板清楚。自己发邮件并不难，难的是域名信誉、退信、投诉、退订、DKIM、SPF、DMARC 和日志。

- [NIST Trustworthy Email](https://www.nist.gov/publications/trustworthy-email-0)：NIST 这份指南解释 SPF、DKIM、DMARC、TLS 和邮件内容安全等基础。它适合建立可信邮件的基本概念。做一人 SaaS 时，至少要知道域名认证不是可选装饰，邮件送达和安全会直接影响用户体验。

- [RFC 5321 SMTP](https://www.rfc-editor.org/rfc/rfc5321)：RFC 5321 定义 SMTP 协议，是理解邮件传输的基础。大多数项目不需要自己实现 SMTP，但遇到投递、退信和服务器响应问题时，知道 SMTP 的角色很有用。邮件问题不能只看前端发送成功，要看真正的传输和投递状态。

- [RFC 6376 DKIM](https://www.rfc-editor.org/rfc/rfc6376)：DKIM 用签名证明邮件内容和发送域的关系。它适合提高收件方对邮件来源的信任。配置 DKIM 时要管理好 DNS 记录和密钥轮换。

- [RFC 7208 SPF](https://www.rfc-editor.org/rfc/rfc7208)：SPF 用 DNS 记录声明哪些服务器可以代表域名发邮件。它适合防止别人随便冒用你的域名发信。常见问题是 include 太多、记录过长或忘记把实际发信服务加进去。

- [RFC 7489 DMARC](https://www.rfc-editor.org/rfc/rfc7489)：DMARC 在 SPF 和 DKIM 之上定义域名级策略和报告机制。它适合逐步从监控模式走向拒收伪造邮件。直接上严格策略前，要先确认所有合法发信源都配置正确。

- [Postal](https://docs.postalserver.io/)：Postal 是开源邮件投递平台，可以自托管，用于网站和服务器发送邮件。它适合需要自己控制邮件投递基础设施的人。对一人公司来说，自建邮件平台运维成本高，只有在规模、合规或控制需求明确时再考虑。

- [Mailpit](https://github.com/axllent/mailpit)：Mailpit 是本地邮件测试工具，可以捕获开发环境发出的邮件。它适合测试注册、密码重置、邀请和账单邮件，不会真的发给用户。上线前仍要用真实发信服务测试 DKIM、SPF、DMARC 和退信处理。

- [MailHog](https://github.com/mailhog/MailHog)：MailHog 也是开发环境邮件捕获工具。它适合本地调试邮件模板和发送流程。它解决的是开发测试，不是生产投递。

商业事务邮件平台可作为对照，但不提供商业链接。Postmark 偏事务邮件和送达稳定性；Resend 偏开发者体验和现代 API；SendGrid 偏大规模邮件和营销/事务组合；Mailgun 偏开发者邮件 API 和日志；Amazon SES 偏低成本、大规模发信和 AWS 集成；Brevo 偏邮件、短信和营销功能组合；Loops 偏 SaaS 生命周期邮件。

## 10.2 邮件列表和营销自动化

邮件列表适合发布产品更新、教育内容和留存提醒。营销自动化适合根据用户行为触发一系列邮件。问题是邮件很容易变成打扰，尤其是一人公司没有专门运营团队时。先做少量高质量通知，比一上来设计复杂 drip campaign 更稳。

- [listmonk](https://listmonk.app/)：listmonk 是开源自托管邮件列表、newsletter 和事务消息工具，依赖 PostgreSQL。它适合需要自己管理订阅者、列表、模板和群发的人。它能处理 mailing list 和 campaign，但送达信誉、SMTP 服务和退订合规仍然要自己负责。

- [listmonk transactional API](https://listmonk.app/docs/apis/transactional/)：这个 API 可以发送基于模板的事务消息。它适合把注册、订单、账单或提醒邮件接进自己的后端。使用时要区分订阅者列表和一次性外部收件人，避免把事务邮件和营销订阅混在一起。

- [listmonk concepts](https://listmonk.app/docs/concepts/)：这份概念文档解释 list、campaign、transactional message 和 template。它适合在搭邮件系统前理清群发邮件和事务邮件的区别。概念混乱会导致退订、权限和合规问题。

- [Mautic](https://github.com/mautic/mautic)：Mautic 是开源营销自动化软件，适合邮件营销、线索培育、表单、活动和客户旅程。它适合内容驱动、销售周期较长或需要自动跟进的业务。它比简单 newsletter 工具重，一人项目要先确认是否真的需要完整营销自动化。

- [Mautic 文档](https://docs.mautic.org/)：Mautic 文档覆盖安装、联系人、活动、邮件、表单和自动化流程。采用前要看清联系人字段、同意状态和活动触发器。营销自动化写错会很烦人，用户收到错误邮件的成本很高。

- [MJML](https://mjml.io/)：MJML 用声明式语法写响应式邮件模板。它适合减少不同邮件客户端渲染差异带来的痛苦。它只解决模板结构，不解决发送、退订和送达。

- [Foundation for Emails](https://get.foundation/emails.html)：Foundation for Emails 提供响应式 HTML 邮件框架。它适合需要较复杂邮件模板、但不想从零处理邮件客户端兼容的人。邮件模板仍要在主流客户端里测试。

商业邮件营销和生命周期平台可作为对照，但不提供商业链接。Mailchimp 偏 newsletter 和小企业邮件营销；Customer.io 偏产品行为触发和生命周期消息；ConvertKit 偏创作者和内容邮件；Klaviyo 偏电商客户分群和营销自动化；HubSpot Marketing 偏 CRM、营销和销售一体化；ActiveCampaign 偏自动化流程和中小企业营销。

## 10.3 产品通知和多渠道提醒

通知不一定都是邮件。产品内通知、浏览器推送、短信、聊天应用和 webhook 都可能用到。选择通知渠道时，先看用户是否真的需要马上知道这件事。账单失败、安全提醒、导出完成和人工回复适合通知；普通功能更新不一定要打扰用户。

- [Web Push Protocol](https://www.rfc-editor.org/rfc/rfc8030)：Web Push 定义浏览器推送消息的协议基础。它适合需要浏览器通知的 Web 应用。实现时要处理用户授权、退订、浏览器兼容和滥用风险。

- [Notifications API](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API)：Notifications API 让 Web 应用显示系统通知。它适合提醒用户任务完成、消息到达或需要处理的事件。使用前必须尊重用户授权，不要把它当成营销弹窗。

- [Webhooks.fyi](https://webhooks.fyi/)：Webhooks.fyi 收集 webhook 设计、签名、重试和幂等相关资料。它适合设计通知到外部系统的 webhook。对一人 SaaS 来说，webhook 一旦公开，就要长期维护 payload 和重试语义。

- [Apprise](https://github.com/caronc/apprise)：Apprise 是开源通知库，支持把消息发到很多服务。它适合内部工具、运维告警和脚本通知。它不应该直接替代产品级通知系统，因为客户可见通知需要权限、模板和偏好设置。

- [Novu](https://github.com/novuhq/novu)：Novu 是开源通知基础设施，支持多渠道通知、模板和偏好。它适合需要把邮件、短信、推送和站内通知统一管理的产品。采用前要确认通知量、渠道和自托管成本是否值得。

- [Gotify](https://github.com/gotify/server)：Gotify 是简单的自托管推送通知服务器。它适合内部告警、个人工具和自托管系统通知。它不适合复杂客户生命周期通知。

商业通知和消息平台可作为对照，但不提供商业链接。Twilio 偏短信、电话和多渠道通信 API；Slack 偏团队协作通知和内部工作流；Discord 偏社区和开发者用户通知；Pusher 偏实时消息和 WebSocket 托管；OneSignal 偏推送通知和用户分群；Firebase Cloud Messaging 偏移动端和 Web 推送；Knock 偏产品内通知工作流。

## 10.4 客服 inbox 和客户支持

一人公司最容易低估客服。用户问题如果散在邮件、社交私信、聊天工具和表单里，很快就会漏。客服 inbox 的价值是把对话集中起来，记录状态、负责人、标签和历史。早期不用追求复杂客服流程，但至少要能知道谁问了什么、有没有回复、问题是否解决。

- [Chatwoot](https://github.com/chatwoot/chatwoot)：Chatwoot 是开源客户支持平台，支持在线聊天、邮件和多渠道 inbox。它适合想自托管客服系统、集中管理客户对话的人。它能减少对商业客服平台的依赖，但部署、升级和数据保护仍然要自己负责。

- [Chatwoot 文档](https://www.chatwoot.com/help-center)：Chatwoot 文档覆盖 inbox、团队、渠道、自动化和帮助中心。采用前要看清你需要哪些渠道。不要为了“全渠道”接一堆没人维护的入口。

- [Zammad](https://github.com/zammad/zammad)：Zammad 是开源客服和工单系统，适合邮件支持、工单流转和内部支持团队。它适合支持请求较多、需要状态跟踪的项目。它比简单邮箱重，早期用户很少时可以先从共享邮箱和清晰流程开始。

- [FreeScout](https://github.com/freescout-helpdesk/freescout)：FreeScout 是开源 help desk 和共享邮箱系统。它适合从普通邮件支持升级到可分配、可追踪的支持流程。它比较轻量，但复杂自动化和多渠道能力不如更完整平台。

- [Papercups](https://github.com/papercups-io/papercups)：Papercups 是开源 live chat 工具。它适合给网站加基础在线聊天。采用前要看项目维护状态和自己是否愿意维护聊天基础设施。

商业客服平台可作为对照，但不提供商业链接。Intercom 偏在线聊天、客户消息和自动化支持；Zendesk 偏工单、客服流程和企业支持；Freshdesk 偏中小企业客服和多渠道工单；Help Scout 偏共享 inbox 和邮件支持；Crisp 偏聊天、知识库和轻量客服；Tawk.to 偏免费在线聊天和小团队支持。

## 10.5 CRM 和客户生命周期

CRM 不是大公司才需要。只要你有潜在客户、试用用户、付费客户、流失客户，就需要记录他们是谁、处在哪个阶段、下一步要做什么。早期可以用表格，但表格很快会漏掉历史对话、任务和成交机会。CRM 的目标不是录入一堆字段，而是让你别忘了跟进。

- [EspoCRM](https://github.com/espocrm/espocrm)：EspoCRM 是开源 CRM，支持线索、联系人、机会、活动、工单和销售流程。它适合需要自托管客户关系管理的人。它功能完整，早期项目不要把所有字段都用上，先围绕真实销售流程配置。

- [SuiteCRM](https://github.com/SuiteCRM/SuiteCRM)：SuiteCRM 是成熟的开源 CRM，覆盖联系人、机会、合同、报告、工作流和客户门户等能力。它适合需要较完整 CRM 和自托管控制的项目。它比较重，适合销售流程复杂或已有 CRM 使用经验的人。

- [Monica](https://github.com/monicahq/monica)：Monica 是个人关系管理工具，不是传统销售 CRM。它适合个人网络、联系人记忆和关系维护。对一人公司来说，它可以启发早期客户关系记录，但不一定适合正式销售流程。

- [Twenty CRM](https://github.com/twentyhq/twenty)：Twenty 是开源 CRM，目标是提供现代 CRM 体验。它适合想要更轻、更现代界面的客户管理系统的人。采用前要确认成熟度、部署方式和是否覆盖自己的销售流程。

- [Corteza](https://github.com/cortezaproject/corteza)：Corteza 是开源低代码和 CRM 平台，适合构建业务应用、客户管理和内部流程。它适合想把 CRM 和自定义业务模块放在一起的人。它功能范围广，采用前要控制模块边界。

商业 CRM 可作为对照，但不提供商业链接。HubSpot 偏营销、销售和 CRM 一体化；Salesforce 偏大型企业 CRM 和平台生态；Pipedrive 偏销售 pipeline 管理；Zoho CRM 偏中小企业套件；Attio 偏现代关系型 CRM 和灵活数据模型；Close 偏销售电话、邮件和 outbound 流程。

## 10.6 选择顺序

先把事务邮件跑稳，再考虑 newsletter 和营销自动化。客户问题少时，用一个清晰邮箱、表单和记录表也可以；问题变多后，再引入 Chatwoot、FreeScout 或 Zammad。CRM 也是一样，先记录线索、客户、状态和下一步，确认流程后再上 EspoCRM、SuiteCRM 或 Twenty。不要一开始就接满邮件营销、客服、CRM、短信和推送，没人维护的渠道只会制造新问题。
