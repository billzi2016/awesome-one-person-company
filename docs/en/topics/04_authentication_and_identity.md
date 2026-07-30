# 04. Authentication and Account Models

Identity determines how users enter a product and who can see, change, or act for whom. SaaS rework is often caused not by a difficult login page but by failing
to define the relationship between personal accounts, teams, organizations, roles, invitations, billing ownership, and data isolation. A one-person company can
save time with a hosted platform, but should draw its own account model first; switching vendors, serving enterprise customers, or adding teams will otherwise
become expensive.

## 04.1 Define the Account Model First

Authentication tools answer “who is this person?” They do not automatically answer “whom does this person represent, which resources can they operate, or whose
account is charged?” At minimum, define how users, organizations, projects, roles, invitations, and subscriptions relate. Personal tools can start with
individual accounts; collaborative products should reserve an organization or workspace from day one; enterprise products must also consider SSO, directory
sync, audit logs, and offboarding.

- A personal-account model suits notes, personal automation, developer tools, and individual dashboards. It is simple and resources belong to the user. The
limitation is that team collaboration later requires rebuilding ownership and billing.  - A team or workspace model suits collaboration tools, B2B SaaS,
customer portals, and multi-user administration. Users can join multiple organizations, each with members, roles, subscriptions, and data. It is more complex
early but safer than migrating from personal accounts later.  - An enterprise-account model suits companies, schools, institutions, and customers needing
centralized user management. It usually requires SSO, directory sync, administrator controls, auditing, and layered permissions. A solo builder must account for
support cost because identity failures immediately become customer issues.

## 04.2 Open Standards and Protocols

These standards need not all be implemented, but they help assess whether an identity system is portable, integrable, and explainable. Writing a login flow is
one thing; writing a compatible OAuth, OIDC, SAML, SCIM, and WebAuthn system is another. Standards reduce vendor lock-in and communication cost because
customers, agents, admin systems, and integrations can use established protocols.

- [OAuth 2.0](https://www.rfc-editor.org/rfc/rfc6749): Addresses authorization, allowing an application to access another system's resources after user consent.
It suits third-party integrations and API authorization. It is not itself a login protocol; login usually also requires OpenID Connect.  - [OpenID Connect
Core](https://openid.net/specs/openid-connect-core-1_0.html): Builds on OAuth 2.0 and uses ID Tokens and user-information endpoints for login identity.
Understand clients, redirect URIs, scopes, token lifetimes, and logout.  - [SAML 2.0](https://docs.oasis-open.org/security/saml/v2.0/): Common enterprise SSO
protocol. It becomes relevant in B2B procurement, but is heavier than social login; certificates, metadata, and assertion mappings need careful handling.  -
[SCIM](https://www.rfc-editor.org/rfc/rfc7644): Synchronizes users and groups between an identity directory and an application. It suits automatic enterprise
provisioning, deprovisioning, and member updates.  - [IANA SCIM schema registry](https://www.iana.org/assignments/scim/scim.xhtml): Lists core SCIM schemas and
extension URIs. Use it when implementing SCIM or checking field semantics instead of inventing meanings.  - [WebAuthn](https://www.w3.org/TR/webauthn-3/): A
browser public-key authentication standard for passkeys and hardware security keys. Plan for lost devices, recovery, and browser compatibility.  - [FIDO
Alliance passkeys](https://fidoalliance.org/passkeys/): Lets users sign in with a device, biometric, or security key through public-key authentication. Explain
recovery, device replacement, and multi-device sync before launch.  - [TOTP](https://www.rfc-editor.org/rfc/rfc6238): A common one-time-code algorithm supported
by authenticator apps. It suits second-factor protection for administrators and high-risk actions, but needs backup codes and recovery.  -
[JWT](https://www.rfc-editor.org/rfc/rfc7519): A compact claims format commonly used for access and ID tokens. It suits cross-service identity claims, but
should not contain large permission sets or long-lived state. Consider signatures, expiry, revocation, and key rotation together.  -
[JOSE](https://www.rfc-editor.org/rfc/rfc7515): Standards for JSON Web Signature and related token signing and encryption mechanisms. Most projects should not
implement JOSE manually, but should understand why a token is trusted.

## 04.3 Open-Source Identity Systems

Open-source identity systems suit projects that want control of user data, less vendor lock-in, or private deployment. They save implementation work but return
deployment, security updates, backups, and incident handling to you. Choose based on long-term maintenance capacity, not only the feature list.

- [Keycloak](https://www.keycloak.org/): Open-source identity and access management with SSO, identity brokering, social login, directories, and an admin
console. It suits enterprise SSO and internal systems but may be heavy for an early monolithic SaaS.  - [Ory Kratos](https://www.ory.com/kratos/): A headless
identity and user-management system for registration, login, MFA, recovery, profiles, and sessions. It gives control over UI, while OAuth/OIDC, authorization,
and gateway capabilities generally require other Ory components.  - [Ory Hydra](https://www.ory.sh/docs/hydra/): An OAuth 2.0 and OpenID Connect server for
projects that expose their own identity provider or issue standard tokens. It does not handle registration and passwords.  - [Ory
Keto](https://www.ory.sh/docs/keto/): A Zanzibar-inspired fine-grained authorization service for complex organization, project, document, and membership
relationships. It answers who can access what, not how users log in.  - [Ory Oathkeeper](https://www.ory.sh/docs/oathkeeper/): An identity and access proxy for
authentication, authorization, and request transformation before traffic reaches services. Design routing, errors, and debugging before adoption.  -
[Zitadel](https://github.com/zitadel/zitadel): An open-source identity platform covering login, organizations, multi-tenancy, and identity protocols. Review
deployment and enterprise needs before adopting its breadth.  - [SuperTokens](https://github.com/supertokens/supertokens-core): An open-source authentication
solution for sessions and login methods with a backend core. It provides authentication flows but does not design complex organization permissions.  -
[Authentik](https://github.com/goauthentik/authentik): An open-source identity provider for self-hosted SSO, internal applications, and identity brokering.
Confirm that its user experience and operations suit a consumer SaaS.  - [Authelia](https://github.com/authelia/authelia): An authentication and second-factor
proxy commonly placed before self-hosted applications. It protects internal panels and private services, not product accounts, organizations, or billing.  -
[Logto](https://github.com/logto-io/logto): Open-source identity infrastructure for developer products and SaaS login experiences. Check the boundaries between
its open-source edition, hosted edition, and needed enterprise features.

Hosted identity platforms may be compared by capability but are not linked: Clerk, Firebase Authentication, Auth0, WorkOS, Stytch, AWS Cognito, Microsoft Entra
ID, and Okta.

## 04.4 Permissions, Roles, and Fine-Grained Authorization

Do not postpone permissions until users grow. At minimum distinguish roles such as owner, admin, member, and viewer, and separate organization-level from
resource-level operations. Complex products must also model access obtained through an organization, project, or shared link. Hard-coding permissions is easy
and often creates later rework.

- [Casbin](https://casbin.org/): An open-source authorization library supporting RBAC, ABAC, and multiple languages. Design resources, actions, and roles before
moving rules into configuration.  - [OpenFGA](https://openfga.dev/): A relationship model for fine-grained authorization over teams, organizations, projects,
files, and comments. It requires modeling first and does not design tenant or billing models.  - [Open Policy Agent](https://www.openpolicyagent.org/): Uses
Rego for authorization and policy decisions in infrastructure, API gateways, and platform engineering. It may be too heavy for ordinary application permissions.
- [OPAL](https://github.com/permitio/opal): Distributes policy and data to decision points, often with OPA. It solves policy distribution, not permission-model
design.  - [Cerbos](https://github.com/cerbos/cerbos): An open-source authorization layer that evaluates policy files centrally. Version and test policies or
policy changes become a risk themselves.  - [SpiceDB](https://github.com/authzed/spicedb): A Zanzibar-inspired permission database for large or complex
relationship authorization. Its cost is higher than simple RBAC.  - [Oso](https://github.com/osohq/oso): An application authorization library that combines
rules with business models. Test permission rules so changes remain reviewable.

Commercial authorization platforms may be compared by capability but are not linked: Permit.io, AuthZed, Aserto, and Styra.

## 04.5 Sessions, Security, and Account Recovery

Login is only the beginning. Session expiry, token leakage, password resets, MFA, administrator impersonation, account deletion, and offboarding cause real
incidents. Protect high-risk accounts and operations first rather than implementing every login method immediately.

- [Django authentication system](https://docs.djangoproject.com/en/stable/topics/auth/): Django's users, groups, permissions, sessions, and password management
for Django projects.  - [Django Allauth](https://github.com/pennersr/django-allauth): Local accounts, social login, and email verification for Django SaaS.
Review registration, verification, and account-merging flows.  - [Devise](https://github.com/heartcombo/devise): Rails modules for registration, login, password
recovery, email confirmation, and locking. It does not provide complex enterprise SSO or organization permissions.  -
[Passport.js](https://www.passportjs.org/): Node.js authentication middleware with many strategies. Account lifecycle, sessions, and permissions still need
application design.  - [Spring Security](https://spring.io/projects/spring-security): Spring authentication and authorization for login, permissions, OAuth2,
and resource servers. Keep rules readable because configuration can become complex.  - [Laravel authentication](https://laravel.com/docs/authentication):
Laravel authentication, sessions, passwords, and starter options such as Breeze and Jetstream. Check the frontend stack and team features before choosing one.
- [ASP.NET Core Identity](https://learn.microsoft.com/en-us/aspnet/core/security/authentication/identity): Users, passwords, roles, claims, and tokens for .NET
applications. Plan relationships among roles, claims, and external login.  - [Hanko](https://github.com/teamhanko/hanko): Open-source passkey and authentication
components. Plan recovery, old devices, browsers, and user education.  - [Pomerium](https://github.com/pomerium/pomerium): Identity-aware access proxy for
internal applications and services, not a product account system.

## 04.6 Enterprise SSO, Directory Sync, and Account Lifecycle

Enterprise identity changes from “can log in” to “can an administrator control access?” Customers care about access, automatic deactivation, directory
integration, and auditing. Estimate the cost before accepting enterprise customers.

- [OpenID Connect Federation](https://openid.net/specs/openid-connect-federation-1_0.html): Describes federation relationships among identity providers,
clients, and trust chains. It is for complex identity ecosystems, not an early SaaS requirement.  - [SAML
metadata](https://docs.oasis-open.org/security/saml/v2.0/saml-metadata-2.0-os.pdf): Describes endpoints, certificates, and capabilities between identity and
service providers. Plan certificate rotation and environment isolation.  - [SCIM core schema](https://www.rfc-editor.org/rfc/rfc7643): Defines user, group, and
enterprise-user resource structures. Use explicit fields for names, email, department, and status.  - [System for Cross-domain Identity Management
protocol](https://www.rfc-editor.org/rfc/rfc7644): Defines interfaces to create, query, update, and delete identity resources. Test deactivation, renaming,
group changes, and repeated requests.  - [Audit Event specification](https://openid.net/specs/openid-risc-profile-1_0.html): Identity events can notify session
revocation, account changes, and risk events. Early projects may not need full implementation, but should have audit logs and account events.

Enterprise identity platforms may be compared by capability but are not linked: Okta, Microsoft Entra ID, Google Workspace, JumpCloud, and Rippling.

## 04.7 Selection Order for a One-Person Project

During validation, use a mature framework or hosted identity platform, while designing your own account, organization, and resource-ownership tables. For
collaboration, introduce organization and membership relationships early. For enterprise customers, assess SSO, SCIM, audit logs, and permission-maintenance
costs before accepting them. The earlier an identity system becomes disorganized, the harder it is to change.

