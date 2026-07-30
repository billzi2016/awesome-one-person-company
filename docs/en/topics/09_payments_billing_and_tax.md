# 09. Payments, Billing, and Tax

Payments are more than adding a button. SaaS must handle plans, trials, subscription state, usage, invoices, refunds, retries, webhooks, taxes, and billing ownership. A successful payment is not a completed billing system: feature access, billable ownership, cancellation timing, and post-refund data handling must be explicit.

## 09.1 Separate Payments, Billing, and Tax

Payment platforms handle payment methods, risk, refunds, and some accounting actions. Billing systems handle plans, subscriptions, usage, invoices, and customer bills. Tax rules determine whether, where, and how much tax must be collected and reported. One commercial platform can provide all three, or they can be separated at the cost of integration and reconciliation.

- Payment solves how a customer pays; successful payment does not guarantee correct subscription state, permissions, or invoices.

- Subscription billing handles monthly or annual plans, trials, upgrades, downgrades, cancellations, grace periods, and retries. Keep product permissions and billing ownership explainable in your own data model.

- Usage billing suits APIs, AI tokens, storage, calls, and other resources. It requires reliable event collection, aggregation, delayed events, and duplicate handling, and needs limits and notices so bills remain understandable.

- Tax design becomes important across states, countries, or digital products. Federal tax, state sales tax, VAT, and marketplace collection rules differ; specific filings require an accountant or tax professional.

## 09.2 Open-Source Billing and Metering

Open-source billing tools provide control over billing data and complex pricing but do not remove payment or tax work. A one-person company should adopt them only if it is willing to maintain billing infrastructure.

- [Lago](https://github.com/getlago/lago): Open-source subscriptions, usage billing, metering, invoices, and payment orchestration for B2B SaaS, APIs, AI, and hybrid pricing. Understand relationships among customers, plans, usage, invoices, and payment platforms.

- [Lago documentation](https://docs.getlago.com/): Covers product catalog, bills, fees, customers, coupons, and integrations. Read it before letting the tool dictate product pricing.

- [OpenMeter](https://github.com/openmeterio/openmeter): Open-source usage metering and billing for AI, APIs, DevTools, and infrastructure. It needs event collection, aggregation, and billing systems rather than acting as a simple counter.

- [OpenMeter documentation](https://openmeter.io/docs/get-started/overview): Explains events, meters, limits, and entitlements. Define what every event means before implementation so usage can be reconciled.

- [Kill Bill](https://killbill.io/): Open-source subscription billing and payment platform for complex subscriptions, gateways, and multi-tenant billing. It may be too heavy for an early simple SaaS.

- [Kill Bill documentation](https://killbill.github.io/killbill-docs/): Covers catalogs, subscriptions, invoices, payments, plugins, tax, and deployment. It is controllable billing infrastructure rather than a lightweight payment button.

- [OpenCost](https://www.opencost.io/): Kubernetes cost monitoring and allocation for infrastructure products or platforms mapping cloud cost to customers or teams. It is not a payment system.

- [Moesif API Monetization documentation](https://www.moesif.com/docs/api-monetization/overview/): Explains usage, plans, billing, and API commercialization. Adopt usage pricing only when the API genuinely fits it.

Commercial payment and billing platforms may be compared by capability but are not linked: Stripe, Paddle, Lemon Squeezy, Chargebee, Recurly, PayPal, Adyen, and Braintree.

## 09.3 Webhooks, Idempotency, and Billing State

Payment and product systems synchronize through webhooks. Checkout pages must not be the only place that enables features; trusted server-side processing of verifiable events is required. Handle idempotency, retries, and event ordering so events are neither duplicated nor lost.

- [CloudEvents](https://cloudevents.io/): A specification for event data formats, useful for metering, webhooks, jobs, and cross-system event streams. Business meaning still needs your definition.

- [Webhook Standard](https://www.standardwebhooks.com/): Guidance for webhook signatures and verification, including source, timestamps, and replay risk. Keep signatures, idempotency keys, and logs even if you do not adopt it.

- [RFC 7231](https://www.rfc-editor.org/rfc/rfc7231): HTTP method semantics relevant to idempotency and retries. State-changing billing operations should not look like ordinary reads.

- [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110): Updated HTTP semantics for methods, safety, idempotency, and status codes. Align API semantics with business consequences.

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html): Contracts for billing APIs, webhook payloads, and internal billing interfaces, reducing accidental changes to payment fields.

## 09.4 Invoices, Refunds, and Tax Sources

Invoices, refunds, and tax are not small later additions. B2B customers may need company details, tax IDs, procurement, and refund terms; cross-region sales involve different rules. The following sources are informational, not tax advice.

- [IRS Publication 334](https://www.irs.gov/publications/p334): U.S. federal tax material for small businesses and self-employed individuals, including income, expenses, records, and filing concepts.

- [IRS starting or ending a business FAQ](https://www.irs.gov/faqs/small-business-self-employed-other-business/starting-or-ending-a-business): Federal tax FAQ that distinguishes state sales-tax questions.

- [IRS Form 1099-K](https://www.irs.gov/businesses/understanding-your-form-1099-k): Explains payment-platform and third-party settlement reporting. A 1099-K does not by itself classify income; reconcile it with books.

- [IRS Self-Employed Individuals Tax Center](https://www.irs.gov/businesses/small-businesses-self-employed/self-employed-individuals-tax-center): Federal tax, estimated-tax, and form resources for self-employed people.

- [Streamlined Sales Tax](https://www.streamlinedsalestax.org/): Information on a U.S. state sales-tax coordination project. Registration and collection still depend on state and business type.

- [U.S. state revenue departments](https://www.irs.gov/businesses/small-businesses-self-employed/state-government-websites): Links to state tax departments. Digital products and SaaS should not be judged only by company location.

Tax platforms may be compared by capability but are not linked: Avalara, TaxJar, Stripe Tax, Paddle Merchant of Record, and Lemon Squeezy Merchant of Record.

## 09.5 Pricing Pages and Billing Experience

Pricing should state plans, limits, renewal, cancellation, refunds, and overage charges. Billing pages should show the current plan, next charge, usage, invoices, and payment method.

- Fixed subscriptions suit stable value and predictable usage, but heavy and light users pay similarly.

- Per-seat pricing suits collaboration and B2B tools, but shared accounts may require stronger permissions and auditing.

- Usage pricing suits APIs, AI, storage, transcoding, crawling, and compute, but requires limits, alerts, and a clear dashboard.

- Hybrid pricing combines a base plan with usage or feature packages, but has higher explanation and support cost.

## 09.6 Selection Order

An early SaaS can use a commercial payment platform for subscriptions and refunds, but its own subscription state, permissions, and billing ownership must remain in a reviewable model. For API or AI usage, design usage events and idempotency early before considering OpenMeter, Lago, or Kill Bill. Use public tax sources to identify questions, and rely on qualified professionals for filings and compliance.
