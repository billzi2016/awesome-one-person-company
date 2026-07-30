# 17. Data and Product Analytics

Analytics should help a one-person company guess less, not instrument every button. You need to know where users come from, what they view, where they leave, which features they use, who pays, and which busy-looking work produces no result.

## 17.1 Decide Which Questions to Answer

Before installing any analytics tool, define three kinds of questions:

- Acquisition: where users come from and which pages produce signups, waitlist entries, trials, or purchases.
- Activation: what action first delivers value and where users get stuck.
- Retention and revenue: which users return, upgrade, renew, refer others, or create support cost.

A one-person company should not pursue an all-in-one data platform. The first version only needs to explain the critical path: visit, signup, activation, payment, retention, refund, churn, support, and referral.

## 17.2 Web Analytics: Traffic and Conversion

[Plausible Analytics](https://github.com/plausible/analytics) is lightweight, privacy-friendly open-source web analytics for visits, sources, goals, and simple events.

[Matomo](https://matomo.org/free-software/) is a fuller open-source analytics platform for self-hosting, site analysis, events, goals, reports, and APIs. It is heavier but gives more data control.

[Umami](https://github.com/umami-software/umami) provides lightweight self-hosted web analytics. [GoatCounter](https://github.com/arp242/goatcounter) suits very lightweight privacy-friendly statistics.

[Ackee](https://github.com/electerious/Ackee) is also a self-hosted analytics option for simple page statistics and event tracking. For a small project, the priorities are a light script, stable deployment, and exportable data rather than a large feature set.

Google Analytics, Adobe Analytics, Fathom, Simple Analytics, and Cloudflare Web Analytics may be compared by capability but are not linked. Content- and SEO-driven products should connect web analytics early.

## 17.3 Product Analytics: User Behavior

[PostHog](https://github.com/PostHog/posthog) covers product and web analytics, session replay, feature flags, experiments, surveys, a warehouse, and pipelines. It suits products that want behavior, experiments, and feedback together.

[OpenPanel](https://github.com/Openpanel-dev/openpanel) provides web and product analytics with funnels, cohorts, profiles, session history, A/B testing, revenue tracking, and self-hosting.

[GrowthBook](https://github.com/growthbook/growthbook) combines feature flags, experimentation, and product analytics. It suits products with real experimentation and rollout needs, not merely page-traffic reporting.

[Countly](https://github.com/Countly/countly-server) focuses on open-source product and mobile analytics for multi-platform applications and event analysis.

Mixpanel, Amplitude, Heap, June, Pendo, and FullStory may be compared by capability but are not linked. Do not adopt a complex product analytics platform before defining the activation event.

## 17.4 Event Design: Fewer, Better Events

Event names should remain stable. Start with events such as:

- `page_viewed`
- `signup_started`
- `signup_completed`
- `onboarding_completed`
- `project_created`
- `core_action_completed`
- `checkout_started`
- `payment_succeeded`
- `subscription_started`
- `subscription_canceled`
- `support_requested`

Define fields such as plan, source, campaign, tenant, feature, price, currency, error code, and experiment variant. Do not send full user input, tokens, email bodies, or payment-sensitive data to analytics.

[Segment Analytics.js](https://github.com/segmentio/analytics-next) is an event-collection interface reference. [RudderStack](https://github.com/rudderlabs/rudder-server) is an open-source customer-data-platform direction for distributing events to warehouses, analytics, and marketing tools.

[Snowplow](https://github.com/snowplow/snowplow) suits serious schema-based event pipelines. It is data infrastructure and may be too heavy for simple early conversion tracking.

Segment, RudderStack Cloud, mParticle, Customer.io Data Pipelines, Hightouch, and Census may be compared by capability but are not linked. A one-person company needs a CDP only when destinations and reusable events genuinely multiply.

## 17.5 Funnels, Retention, and Cohorts

Funnels answer where users stall: landing page, CTA, signup, onboarding, project creation, core action, and payment. Registration volume alone is insufficient if users never reach value.

Retention asks whether the product is worth returning to. Content sites can track return visits and subscriptions; SaaS can track weekly or monthly retention and repeated feature use; tools can track task completion and exports or sharing.

Cohorts compare users from different sources, prices, onboarding flows, and feature entry points. Small projects do not need a complex model to see which users are more worth serving.

[Metabase](https://github.com/metabase/metabase) turns business data into dashboards for orders, active users, refunds, support volume, and content conversion.

[Apache Superset](https://superset.apache.org/) provides broader SQL exploration, dashboards, charts, and multiple data sources, with more deployment and maintenance cost.

Mode, Looker, Tableau, Power BI, Hex, and Preset may be compared by capability but are not linked. Early projects should use a simple dashboard to answer fixed questions.

## 17.6 Experiments and A/B Testing

[GrowthBook documentation](https://docs.growthbook.io/) explains connecting feature flags and experiments. Define the target metric, sample, groups, duration, and stopping condition before changing a button.

[OpenFeature](https://openfeature.dev/specification/) provides a feature-flag API standard that reduces platform coupling. Manual gradual rollout is sufficient while the product is small.

[Wasabi](https://github.com/intuit/wasabi) is an open-source A/B-testing direction. Check maintenance activity and integration cost independently.

Statsig, Optimizely, VWO, Eppo, LaunchDarkly, and Split may be compared by capability but are not linked. Small samples should not be presented as certain conclusions.

## 17.7 Session Replay, Surveys, and Feedback

Session replay helps find misclicks, stalls, repeated attempts, and abandonment. It is for interaction problems, not surveillance; use masking, retention limits, and user notice.

PostHog, OpenPanel, rrweb, and highlight.io provide replay or related capabilities. [rrweb](https://github.com/rrweb-io/rrweb) is an open-source replay foundation. [highlight.io](https://github.com/highlight/highlight) combines replay, error monitoring, and logs.

[Formbricks](https://github.com/formbricks/formbricks) is an open-source survey and feedback platform for NPS, feedback, exit reasons, and interview recruitment. [LimeSurvey](https://github.com/LimeSurvey/LimeSurvey) is a more traditional survey system.

Hotjar, FullStory, LogRocket, Maze, UserTesting, Typeform, and SurveyMonkey may be compared by capability but are not linked. Avoid collecting unnecessary private data.

## 17.8 Warehouses, Transformations, and Lightweight Data Stacks

A one-person company may not need a warehouse, but must know where data lives. Payments, email, product events, and support often sit in separate systems and obscure the complete journey.

[DuckDB](https://duckdb.org/) suits local analysis and CSV/Parquet queries. MotherDuck may be compared as a hosted DuckDB capability but is not linked.

[dbt Core](https://docs.getdbt.com/docs/core/about-core-setup) organizes SQL transformations, models, tests, and documentation. Add it only after stable sources and recurring reports exist.

[Meltano](https://github.com/meltano/meltano) and [Airbyte](https://github.com/airbytehq/airbyte) support extraction and synchronization. [Dagster](https://github.com/dagster-io/dagster) and [Prefect](https://github.com/PrefectHQ/prefect) suit more complex data-task orchestration.

BigQuery, Snowflake, Redshift, Databricks, MotherDuck, Fivetran, Airbyte Cloud, and Stitch may be compared by capability but are not linked. Small projects can begin with database queries, CSV exports, and Metabase.

## 17.9 A One-Person Company Analytics Dashboard

The first dashboard can include:

- Traffic, sources, and converting pages.
- Registrations, activations, and completed core actions.
- Trials, payments, refunds, and cancellations.
- Weekly active users and retention.
- Payment failures, email failures, and background-job failures.
- Support-request volume and main reasons.
- Registrations or revenue produced by content pages.
- Core metrics for experiments or feature flags.

Do not add a metric that cannot change an action. The value of a dashboard is making the next step clearer, not proving that the company is “data-driven.”

## 17.10 Selection Order

For content and landing pages, start with lightweight web analytics for sources, pages, and conversion. During an MVP, add a few product events to measure the core action. Once charging begins, combine payment, subscription, refund, and support data in one operating view. Add product analytics, experiments, BI, pipelines, and warehouses as users and features grow.

Do not let analytics tools define the product problem. Write the question, choose the event, inspect the data, and then decide whether the product should change.
