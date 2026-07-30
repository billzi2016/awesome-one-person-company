# 23. Design Principles and Design Patterns

Design principles and design patterns are not about memorizing terminology. Their purpose is to keep a one-person company from turning a project into a tangled mess while moving quickly: requirements can be split, modules can be replaced, tests can be written, bugs can be located, and AI agents can modify code within clear boundaries.

Principles come before patterns. A pattern is a tool, not a goal. If a simple function solves the problem, do not force an abstraction layer onto it.

## 23.1 Basic Principles at a Glance

| Principle | Meaning | Good uses | Common misuse |
|---|---|---|---|
| DRY (Don't Repeat Yourself) | Do not repeat the same knowledge | Business rules, validation, permissions, pricing, state machines | Forcing different things into one generic function |
| KISS (Keep It Simple, Stupid) | Keep things simple | MVPs, internal tools, first-version APIs, configuration | Omitting necessary boundaries in the name of simplicity |
| YAGNI (You Aren't Gonna Need It) | Do not build features you do not currently need | Future extensions, plugin systems, multi-tenancy, complex configuration | Failing to design for something that will be used imminently |
| SOLID (five object-oriented design principles) | A set of object-oriented design principles | Complex business modules, long-lived backends | Splitting small scripts into interfaces and classes for no reason |
| SoC (Separation of Concerns) | Separate concerns | UI, business logic, data access, permissions, integrations | Creating so many layers that a simple change crosses five of them |
| Composition over Inheritance | Prefer composing capabilities over inheriting them | UI components, business capabilities, strategy composition | Wrapping everything in another layer |
| Fail Fast | Expose errors as early as possible | Configuration, input validation, external APIs, job queues | Crashing immediately on errors the user could recover from |
| Idempotency | Repeated execution produces the same result | Payment webhooks, retries, jobs, imports | Ignoring side effects and charging or shipping twice |
| Least Privilege | Grant only the permissions needed to complete a task | Databases, API tokens, admin accounts, cloud permissions | Giving every service administrator permissions |
| Explicit over Implicit | State important rules clearly instead of relying on guesswork | Configuration, permissions, migrations, job states | Writing verbose code that still fails to express the rule clearly |

## 23.2 DRY: Do Not Duplicate Business Rules

DRY does not mean that code lines must never repeat. It means that the same knowledge should not be scattered across multiple places. Pricing, permission checks, tax handling, subscription states, upload limits, refund rules, and user roles will eventually diverge when they are copied and one place is changed while another is forgotten.

The places where a one-person company should most want DRY are:

- Pricing and plan rules.
- Permission and role checks.
- Form validation and API validation.
- Webhook signature verification and idempotency handling.
- File upload limits.
- Email template variables.
- Error codes and user-facing messages.

Do not over-apply DRY. Two pages that look similar will not necessarily change together. Premature abstraction makes it harder for an AI agent to know where to make a change and forces simple requirements through unnecessary indirection.

## 23.3 KISS and YAGNI: Build a Deliverable Version First

KISS asks you to reduce a solution to something that can be understood, deployed, and debugged. YAGNI asks you not to build a complex architecture for an imagined future. For a solo product builder, maintenance is more expensive than leaving a few abstractions out of the first version.

Things that are often better left undone at first include:

- Complex SSO before you have enterprise customers.
- Complex entitlements before you have multiple plans.
- Microservices before you have significant traffic.
- Global multi-region active-active deployment before you have multi-region requirements.
- Complex RBAC before you have team collaboration.
- A plugin system before you have a plugin ecosystem.

But KISS must not become an excuse for cutting corners. Payments, permissions, data backups, secrets, privacy, and licenses are non-negotiable foundations.

## 23.4 Where SOLID Fits

SOLID is useful for complex business modules, not as something to force into every file.

Single Responsibility: a module should have one clear reason to change. For example, a billing service should handle billing and a notification service should handle notifications; a controller should not calculate prices, write to the database, send email, and record logs at the same time.

Open/Closed: extend new rules through new strategies where possible instead of repeatedly changing the core flow. Examples include different billing plans, file processors, and export formats.

Liskov Substitution: replacing an implementation must not break the caller's expectations. For example, when a storage adapter changes from local storage to object storage, the meaning of its returned results should remain consistent.

Interface Segregation: an interface should not force callers to depend on methods they do not need. Payment, email, storage, and search interfaces should generally expose small interfaces.

Dependency Inversion: business logic should depend on abstractions rather than a specific platform. For example, do not scatter one payment platform's SDK calls throughout order logic.

## 23.5 Common Patterns at a Glance

| Pattern | Problem it solves | One-person company use | When not to use it |
|---|---|---|---|
| Adapter | Isolating differences between third-party platforms | Payments, email, storage, AI models, search | There is one simple call and it will not be replaced |
| Strategy | Different rules within the same flow | Pricing, discounts, recommendations, export formats, permission policies | There is only one rule |
| Factory | Creating complex objects | Creating clients, processors, and exporters from configuration | A normal constructor is sufficient |
| Repository | Isolating data access | Complex queries, replaceable data sources, testing | The ORM is already clear enough |
| Service Layer | Organizing business use cases | Billing, auth, notifications, imports | The application only performs simple CRUD |
| Command | Encapsulating an executable action | Background jobs, imports, batch processing, undo operations | The action is so small that it causes a class explosion |
| Observer / Pub-Sub | Notifying multiple subscribers about an event | Send email, record analytics, and create default resources after signup | Strong transactional consistency is required |
| State Machine | Controlling state transitions | Orders, subscriptions, reviews, tickets, and jobs | There are only two or three states and they will not expand |
| Saga | Multi-step workflows across services | Provisioning after payment, reclaiming entitlements after a refund | A single database transaction solves the problem |
| Circuit Breaker | Protecting against external service failures | AI APIs, email, payments, and search | Calls are infrequent and failure has little impact |

## 23.6 Adapter: Put a Boundary Around Every Third-Party Platform

Payment, email, object storage, AI model, search, SMS, map, analytics, and identity services should generally not be called directly throughout business code. Write an adapter so business code only needs to know how to “send an email,” “create checkout,” “upload a file,” or “call a model,” without knowing the details of the particular platform.

This is not only about leaving open the possibility of switching platforms. It also helps with testing, error handling, logging, retries, rate limiting, and cost control. When a commercial platform changes its interface or you need to change providers, editing the adapter is safer than searching and replacing across the whole repository.

## 23.7 Strategy: Extract It When the Rules Multiply

Pricing, discounts, taxes, recommendations, exports, file processing, permission checks, and notification routing can all end up with multiple rules. Strategy is useful for placing different rules in separate implementations while keeping the main flow clear.

Do not write ten strategies when there is only one rule. Start with a function, extract it when the second rule appears, and organize its naming and tests once the third rule has stabilized.

## 23.8 Repository and Service Layer: Give Business Logic a Place to Live

Repositories are useful for concentrating complex queries and data access. A service layer is useful for business use cases such as creating a subscription, canceling an account, handling a successful payment, importing data, and sending onboarding email.

A common problem in one-person companies is a fat controller: receiving the request, validating it, querying the database, calling payment services, sending email, writing logs, and returning the response all happen in one file. It is fast at first, but eventually every change becomes risky.

A relatively stable boundary is:

- Controller / Route: receive requests and handle input and output.
- Service: execute business use cases.
- Repository: handle data access.
- Adapter: handle external platforms.
- Job: handle asynchronous work.

## 23.9 State Machine: Do Not Let Orders and Subscriptions Jump Between Random Strings

Orders, subscriptions, reviews, jobs, tickets, KYC, and refunds all benefit from state-machine thinking. States should be finite, transitions should be explicit, and invalid transitions should be rejected.

For example, subscription states might be `trialing`, `active`, `past_due`, `canceled`, and `expired`. A failed payment must not jump arbitrarily to `active`, and whether a canceled subscription can be resumed must be specified.

A state-machine framework is not required. Early on, an enum, a transition table, and tests may be enough. The important thing is not to scatter state strings across the frontend, backend, database scripts, and webhooks.

## 23.10 Event-Driven Design: It Can Decouple Work or Create Chaos

Event-driven design works well when one action triggers several follow-up actions. After a user signs up, the system might create a default project, send a welcome email, record analytics, and add the user to a CRM. After a successful payment, it might provision entitlements, issue an invoice, send a notification, and record an audit event.

The benefit is a clean main flow, with follow-up actions able to fail and retry independently. The risks are less visible chains, harder debugging, and mistakes with ordering and idempotency.

When a one-person company uses event-driven design, it should ensure that:

- Event names remain stable.
- Payloads are small and clear.
- Consumers are idempotent.
- Failures can be retried.
- Logs can be correlated.
- Strongly consistent transactions are not split into a pile of asynchronous events.

## 23.11 Clean Architecture and Hexagonal Architecture

Clean Architecture, Hexagonal Architecture, and Ports and Adapters all emphasize the same idea: business rules should not be tied to a database, web framework, payment SDK, or cloud platform.

For a one-person company, there is no need to draw a complex onion diagram. If core business logic is not scattered through routes, external platforms are connected through adapters, and tests can bypass real platforms, the architecture is already delivering significant value.

They are useful for:

- Payments and subscriptions.
- File processing.
- Calls to multiple AI models.
- Email and notifications.
- Multiple storage backends.
- Enterprise integrations.

They are not useful for one-off scripts, purely static content pages, or simple CRUD prototypes.

## 23.12 Development Rules for AI Agents

When an AI agent changes code, design principles should be written as explicit constraints:

- Do not duplicate business rules.
- Do not add parallel logic.
- Do not bypass the specs.
- Do not mock away real acceptance criteria.
- Do not scatter platform SDK calls through the business layer.
- Do not write a second implementation just to move faster.
- Do not check off work that is not complete.
- Make changes testable, reversible, and explainable in terms of their scope and impact.

If a module already has an adapter, service, repository, job, or schema boundary, extend the existing boundary instead of starting another architecture.

## 23.13 Design Order for a One-Person Company

For the first version, define the data model, core use cases, permissions, external platforms, asynchronous jobs, and acceptance criteria. Keep the code structure simple, but do not blur important boundaries.

When similar logic appears for the second time, first ask whether it is duplicated knowledge. When it appears for the third time, consider extracting an abstraction. After extraction, it must be easier to read, test, and change; otherwise it is over-design.

When design patterns are used well, readers do not notice the “pattern” and simply find the code orderly. When they are used poorly, the project becomes an exhibition of terminology.
