# 10. Email, Notifications, and CRM

Email and customer management first solve basic operations: confirmation mail, failed-payment alerts, tracked customer questions, and follow-up for leads. Separate transactional email, product notifications, support inboxes, and customer records before attempting “omnichannel automation.”

## 10.1 Transactional Email and Deliverability

Transactional messages include signup confirmation, password reset, billing, orders, invitations, exports, and security alerts. Deliverability, traceability, retries, clear templates, domain reputation, bounces, complaints, unsubscribe handling, DKIM, SPF, DMARC, and logs matter more than simply sending.

- [NIST Trustworthy Email](https://www.nist.gov/publications/trustworthy-email-0): Introduces SPF, DKIM, DMARC, TLS, and email-content security. Domain authentication is part of user experience and security.

- [RFC 5321 SMTP](https://www.rfc-editor.org/rfc/rfc5321): The SMTP foundation for understanding transport, bounces, and server responses. A frontend “sent” result is not delivery.

- [RFC 6376 DKIM](https://www.rfc-editor.org/rfc/rfc6376): Signs mail to connect content with a sending domain. Manage DNS records and key rotation.

- [RFC 7208 SPF](https://www.rfc-editor.org/rfc/rfc7208): DNS authorization for servers sending on behalf of a domain. Avoid excessive includes and missing legitimate senders.

- [RFC 7489 DMARC](https://www.rfc-editor.org/rfc/rfc7489): Domain-level policy and reporting layered on SPF and DKIM. Verify all legitimate senders before enforcing rejection.

- [Postal](https://docs.postalserver.io/): A self-hosted open-source mail-delivery platform. It requires substantial operations and should be chosen only for clear scale, compliance, or control needs.

- [Mailpit](https://github.com/axllent/mailpit): Captures development mail for testing signup, reset, invitation, and billing templates. Production delivery still needs real-service testing.

- [MailHog](https://github.com/mailhog/MailHog): Another local mail-capture tool for debugging templates and sending flows, not production delivery.

Transactional email platforms may be compared by capability but are not linked: Postmark, Resend, SendGrid, Mailgun, Amazon SES, Brevo, and Loops.

## 10.2 Mailing Lists and Marketing Automation

Lists suit product updates, education, and retention reminders; automation triggers sequences from behavior. Start with a few high-quality messages rather than a complex drip campaign that becomes a source of unwanted mail.

- [listmonk](https://listmonk.app/): Self-hosted lists, newsletters, and transactional messages backed by PostgreSQL. You still own deliverability, SMTP, unsubscribe, and compliance.

- [listmonk transactional API](https://listmonk.app/docs/apis/transactional/): Template-based transactional messages. Keep one-time recipients separate from marketing subscribers.

- [listmonk concepts](https://listmonk.app/docs/concepts/): Defines lists, campaigns, transactional messages, and templates to prevent consent and compliance confusion.

- [Mautic](https://github.com/mautic/mautic): Open-source marketing automation for email, leads, forms, activities, and journeys. It is heavier than a newsletter tool.

- [Mautic documentation](https://docs.mautic.org/): Covers contacts, campaigns, email, forms, and automation. Review consent fields and triggers before adoption.

- [MJML](https://mjml.io/): Declarative responsive email templates that reduce client-rendering differences. It does not handle sending or unsubscribe compliance.

- [Foundation for Emails](https://get.foundation/emails.html): Responsive HTML email framework for complex templates. Test across major clients.

Marketing platforms may be compared by capability but are not linked: Mailchimp, Customer.io, ConvertKit, Klaviyo, HubSpot Marketing, and ActiveCampaign.

## 10.3 Product Notifications and Multiple Channels

Use email, in-product notifications, browser push, SMS, chat, or webhooks according to urgency. Billing failures, security alerts, completed exports, and human replies may need notifications; ordinary updates may not.

- [Web Push Protocol](https://www.rfc-editor.org/rfc/rfc8030): Browser push protocol foundations. Handle consent, unsubscribe, compatibility, and abuse.

- [Notifications API](https://developer.mozilla.org/en-US/docs/Web/API/Notifications_API): Web system notifications for completed tasks and important events. Respect user permission and do not treat it as a marketing popup.

- [Webhooks.fyi](https://webhooks.fyi/): Guidance on webhook design, signatures, retries, and idempotency. Public webhooks require durable payload and retry semantics.

- [Apprise](https://github.com/caronc/apprise): Open-source notification library for many services. Useful for internal alerts, not a complete customer-notification system.

- [Novu](https://github.com/novuhq/novu): Open-source notification infrastructure for channels, templates, and preferences. Evaluate volume, channels, and self-hosting cost.

- [Gotify](https://github.com/gotify/server): Simple self-hosted push server for internal alerts and personal tools, not complex customer lifecycle messaging.

Notification platforms may be compared by capability but are not linked: Twilio, Slack, Discord, Pusher, OneSignal, Firebase Cloud Messaging, and Knock.

## 10.4 Support Inboxes and Customer Support

Support questions scattered across email, social messages, chat, and forms are easy to miss. A support inbox centralizes conversations, status, ownership, labels, and history. Early teams need clarity more than an elaborate process.

- [Chatwoot](https://github.com/chatwoot/chatwoot): Open-source support platform for live chat, email, and multi-channel inboxes. Self-hosting retains control but leaves deployment, upgrades, and data protection to you.

- [Chatwoot documentation](https://www.chatwoot.com/help-center): Covers inboxes, teams, channels, automation, and help centers. Choose only channels you can maintain.

- [Zammad](https://github.com/zammad/zammad): Open-source support and ticketing for email, workflows, and status tracking. It is heavier than a shared inbox.

- [FreeScout](https://github.com/freescout-helpdesk/freescout): Lightweight open-source help desk and shared mailbox for assignable, trackable support.

- [Papercups](https://github.com/papercups-io/papercups): Open-source live chat for basic website chat. Check maintenance status before taking on chat infrastructure.

Support platforms may be compared by capability but are not linked: Intercom, Zendesk, Freshdesk, Help Scout, Crisp, and Tawk.to.

## 10.5 CRM and Customer Lifecycle

Any business with leads, trials, customers, and churned customers needs records of identity, stage, and next action. A CRM should prevent missed follow-up rather than collect fields for their own sake.

- [EspoCRM](https://github.com/espocrm/espocrm): Open-source CRM for leads, contacts, opportunities, activities, tickets, and sales processes. Configure only fields needed for the real process.

- [SuiteCRM](https://github.com/SuiteCRM/SuiteCRM): Mature open-source CRM for contacts, opportunities, contracts, reports, workflows, and portals. It is relatively heavy and suits complex sales processes.

- [Monica](https://github.com/monicahq/monica): Personal relationship manager rather than a traditional sales CRM. It can inspire early relationship records but may not fit formal sales.

- [Twenty CRM](https://github.com/twentyhq/twenty): Open-source CRM aiming for a modern experience. Review maturity, deployment, and workflow coverage.

- [Corteza](https://github.com/cortezaproject/corteza): Open-source low-code and CRM platform for business applications, customer management, and internal workflows. Control module boundaries.

Commercial CRMs may be compared by capability but are not linked: HubSpot, Salesforce, Pipedrive, Zoho CRM, Attio, and Close.

## 10.6 Selection Order

Stabilize transactional email before newsletters and automation. When support volume is small, a clear mailbox, form, and record can work; add Chatwoot, FreeScout, or Zammad as volume grows. Start CRM with lead, customer, status, and next-action records before adopting EspoCRM, SuiteCRM, or Twenty. Do not connect every channel before someone can maintain it.
