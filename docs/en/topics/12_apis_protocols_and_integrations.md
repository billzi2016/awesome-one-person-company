# 12. APIs, Protocols, and Integrations

APIs connect a one-person company's product to the outside world. Public and internal APIs, webhooks, OAuth, third-party integrations, automation platforms, and agent tool calls all ask who may call what, how failures recover, and who is affected by field changes. Once customers or automation depend on an API, it cannot be changed like a private function.

## 12.1 API Specifications and Data Contracts

Write contracts before implementation to reduce misunderstandings among frontends, SDKs, documentation, and AI agents. Include requests, responses, errors, versions, and authentication so they can be reviewed.

- [OpenAPI Specification](https://spec.openapis.org/oas/latest.html): Describes HTTP paths, methods, parameters, bodies, responses, and authentication for REST APIs, integrations, SDK generation, and documentation. Include error and permission responses, not only success paths.

- [JSON Schema](https://json-schema.org/): Constrains JSON payloads, configurations, webhook events, and structured data. It clarifies types, required fields, and enumerations but not every business rule.

- [AsyncAPI](https://www.asyncapi.com/): Describes event-driven and asynchronous APIs such as queues, streams, webhooks, Kafka, MQTT, and NATS. Record event names, payloads, and consumers instead of relying on oral agreements.

- [GraphQL](https://graphql.org/): Schema-based queries and mutations that let clients request fields as needed. It suits complex relationships but needs permission, performance, N+1, and complexity controls.

- [gRPC](https://grpc.io/): Protocol Buffers-based typed RPC for internal services, high-performance communication, and multilingual backends. REST/OpenAPI is often easier for browsers and third parties.

- [Protocol Buffers](https://protobuf.dev/): Structured serialization commonly used with gRPC. Maintain field numbers and compatibility rules carefully.

- [OpenAPI Generator](https://openapi-generator.tech/): Generates clients, server skeletons, and documentation from an OpenAPI contract. Review the contract first because generated output reproduces its errors.

- [Redocly CLI](https://redocly.com/docs/cli/): Lints, bundles, and checks OpenAPI documents for CI. Tune rules to the project to prevent documentation drift.

API documentation and collaboration platforms may be compared by capability but are not linked: Stoplight, ReadMe, Postman, SwaggerHub, and Mintlify.

## 12.2 Webhooks and Event Integrations

Webhooks are common and error-prone. Senders need signatures, retries, and event records; receivers need signature validation, idempotency, original-event storage, and replay. A POST endpoint alone is not a complete integration.

- [Standard Webhooks](https://github.com/standard-webhooks/standard-webhooks/blob/main/spec/standard-webhooks.md): Common practices for signatures, timestamps, and idempotency headers. Use it to review replay protection and duplicate handling.

- [CloudEvents](https://cloudevents.io/): A common event format for webhooks, queues, audit logs, and usage billing. Define business event types rather than naming every event `update`.

- [Webhooks.fyi](https://webhooks.fyi/): Design material on signatures, retries, idempotency, and developer experience for public webhooks.

- [RFC 9110 HTTP Semantics](https://www.rfc-editor.org/rfc/rfc9110): HTTP methods, status codes, idempotency, and caching semantics. Align methods with business consequences; a bill-creating operation must not look like a repeatable GET.

- [RFC 7807 Problem Details](https://www.rfc-editor.org/rfc/rfc7807): A standard error-response structure with useful codes and details for integrations.

- [Svix webhook guides](https://www.svix.com/resources/webhook-best-practices/): Guidance on retries, signatures, event types, and endpoint management. Your own event contract remains authoritative.

Webhook and event platforms may be compared by capability but are not linked: Svix, Hookdeck, ngrok, and Pipedream.

## 12.3 Authentication, Authorization, and API Security

Public APIs need tokens, scopes, rate limits, revocation, auditing, and tenant isolation; internal APIs need service identity and least privilege. Agent access makes explicit boundaries even more important.

- [OAuth 2.0](https://www.rfc-editor.org/rfc/rfc6749): Authorization for third-party access and customer integrations. It is not itself a login protocol.

- [OpenID Connect Core](https://openid.net/specs/openid-connect-core-1_0.html): Identity on top of OAuth 2.0 for SSO, identity providers, and enterprise integrations. Handle redirect URIs, secrets, token lifetime, and logout.

- [JWT](https://www.rfc-editor.org/rfc/rfc7519): Access tokens and identity claims across services. Design expiry, revocation, key rotation, and permission changes; do not put permanent privileges in a token.

- [API Keys](https://cloud.google.com/docs/authentication/api-keys): Simple server-to-server calls. They are easy to issue and leak; use scopes, signatures, or OAuth for high-risk actions.

- [OWASP API Security Top 10](https://owasp.org/API-Security/): A review checklist for object-level authorization, authentication, resource consumption, and mass assignment.

- [OpenFGA](https://openfga.dev/): Relationship-based fine-grained authorization for APIs with complex organizations, projects, documents, and shared resources. It does not replace authentication or a gateway.

API security and access platforms may be compared by capability but are not linked: Okta, Auth0, WorkOS, Aserto, and Permit.io.

## 12.4 API Gateways and Management

Gateways provide a unified point for authentication, rate limits, logs, routing, and developer access when services multiply or APIs become public. They cannot repair a poor interface design.

- [Kong Gateway](https://github.com/Kong/kong): Open-source API and AI gateway for routing, load balancing, authentication, plugins, and Kubernetes. Use it when a gateway is truly needed, not as a simple reverse proxy.

- [Kong Docs](https://docs.konghq.com/): Concepts for Gateway, plugins, decK, ingress, and service meshes. Manage configuration declaratively or in Git.

- [Tyk Gateway](https://github.com/TykTechnologies/tyk): Open-source gateway for REST, GraphQL, TCP, and gRPC with authentication, limits, quotas, and analytics. Check control-plane and enterprise boundaries.

- [Gravitee API Management](https://github.com/gravitee-io/gravitee-api-management): API lifecycle, publication, and security management for synchronous and asynchronous APIs. It is heavier than a gateway and suits developer portals and governance.

- [Gravitee documentation](https://documentation.gravitee.io/apim): Core APIM, policies, gateway, and lifecycle concepts for evaluating API-as-a-product management.

- [KrakenD](https://www.krakend.io/): High-performance gateway for aggregating backend APIs, protocol conversion, and frontend-friendly endpoints. Review configuration and debugging complexity.

- [Apache APISIX](https://apisix.apache.org/): Cloud-native gateway with dynamic routing, plugins, rate limits, and observability. It assumes substantial operations and configuration management.

- [Envoy Proxy](https://www.envoyproxy.io/): Cloud-native proxy for service mesh, gateways, and edge traffic. It is infrastructure-level and usually unnecessary for an early one-person project.

API management platforms may be compared by capability but are not linked: Apigee, MuleSoft, Kong Konnect, Tyk Cloud, Gravitee Cloud, Azure API Management, and AWS API Gateway.

## 12.5 Integrations, Automation, and Workflows

Automation can connect payments, CRM, email, forms, databases, GitHub, and administration without glue code, but it can also scatter business logic across external systems. Keep repository-owned logic in the repository; version and log any platform-owned process.

- [n8n](https://github.com/n8n-io/n8n): Open-source workflow automation for APIs, databases, forms, email, and third parties. Keep core product logic out of opaque nodes.

- [Activepieces](https://github.com/activepieces/activepieces): Open-source visual automation for marketing, operations, notifications, and simple jobs. Manage credentials, permissions, and workflow versions.

- [Windmill](https://www.windmill.dev/): Scripts, workflows, applications, and Git synchronization in TypeScript, Python, and other languages. Decide which automation belongs there versus the application backend.

- [Windmill Workflows as Code](https://www.windmill.dev/docs/core_concepts/workflows_as_code): Code-based workflows with checkpoints, retries, and parallelism. Keep logs and recovery explicit.

- [Temporal](https://temporal.io/): Durable long-running workflow orchestration for payment post-processing, invoices, email, imports, and multi-step integrations. It is heavier than a normal queue.

- [Inngest](https://www.inngest.com/): Event-driven background workflows for serverless and web applications. Define event names, retries, and idempotency.

Automation platforms may be compared by capability but are not linked: Zapier, Make, Pipedream, Workato, Tray.io, and IFTTT.

## 12.6 Selection Order

Define internal APIs before exposing public ones. A public API needs OpenAPI, authentication, rate limits, errors, versioning, and webhook documentation. With few services, skip a gateway; add Kong, Tyk, Gravitee, or APISIX when unified governance is justified. Keep workflows in code where possible and add n8n, Windmill, Temporal, or similar tools only for repeated cross-system processes.
