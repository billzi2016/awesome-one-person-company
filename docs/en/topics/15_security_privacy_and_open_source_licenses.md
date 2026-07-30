# 15. Security, Privacy, and Open-Source Licenses

Security, privacy, and licenses are not only for large companies. A one-person company needs clear boundaries because there may be no security, legal, or support team to absorb an incident. The first version need not be perfect, but you must know which secrets cannot enter a repository, which dependencies need review, which user data should not be collected, and which licenses affect delivery.

## 15.1 Secrets, Credentials, and Configuration

[OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) covers API keys, database passwords, SSH keys, certificates, and session tokens: storage, auditing, and rotation. Do not put secrets in code, documents, or logs, and do not share one key across environments.

[GitHub secret scanning documentation](https://docs.github.com/en/code-security/secret-scanning/introduction/about-secret-scanning) addresses repository leakage. If a real credential was committed, delete is not enough: revoke, regenerate, inspect access logs, and update deployment environments.

[Mozilla SOPS](https://github.com/getsops/sops) encrypts YAML, JSON, and environment configuration for repository storage and authorized decryption. It is easier to audit than scattered `.env` copies.

Doppler, 1Password Secrets Automation, Infisical Cloud, AWS Secrets Manager, Google Secret Manager, and Azure Key Vault may be compared by capability but are not linked. They typically provide environment separation, audit, rotation, and deployment integration; adopt them when multi-environment, multi-service, team, or compliance pressure justifies the cost.

## 15.2 Dependencies, Supply Chain, and Vulnerabilities

[OWASP Vulnerable Dependency Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Vulnerable_Dependency_Management_Cheat_Sheet.html) emphasizes assessing exploitability and environment impact before upgrading, then testing the fix.

[OpenSSF Scorecard](https://github.com/ossf/scorecard) checks project security health such as branch protection, CI, dependency updates, and security policy. It is a signal, not a decision.

[SLSA](https://slsa.dev/) covers build provenance, release artifacts, and supply-chain tampering. A small project need not implement a high level, but should know where artifacts came from and what built them.

[Sigstore](https://www.sigstore.dev/) helps understand software signing and artifact verification, including images, packages, and releases.

[Dependabot](https://docs.github.com/en/code-security/dependabot) and Renovate can propose dependency updates. Automatic updates are not security by themselves: keep updates small, run tests, read changelogs, and avoid upgrading many critical dependencies together.

[OSV](https://osv.dev/) provides an open vulnerability database for automated dependency checks.

Snyk, Socket, Mend, Aikido, GitHub Advanced Security, and GitLab Ultimate may be compared by capability but are not linked. Start with repository features and open-source checks until project complexity justifies hosted platforms.

## 15.3 SBOM, Package Inventories, and Traceable Releases

[CycloneDX](https://cyclonedx.org/) is an SBOM standard covering components, services, dependencies, vulnerabilities, and licenses. It suits delivery to enterprise, government, medical, or industrial customers and any project that must explain its software composition.

[SPDX](https://spdx.dev/) supports package-data exchange for licenses, components, and compliance. The [SPDX License List](https://spdx.org/licenses/) provides standardized identifiers such as `MIT`, `Apache-2.0`, and `GPL-3.0-only`.

[Syft](https://github.com/anchore/syft) generates SBOMs from images and filesystems; [Grype](https://github.com/anchore/grype) scans SBOMs or images for vulnerabilities. [Trivy](https://github.com/aquasecurity/trivy) covers images, filesystems, Git repositories, Kubernetes, IaC, and dependencies.

FOSSA, Black Duck, Mend, Sonatype Lifecycle, and GitHub Dependency Graph may be compared by capability but are not linked. Lightweight projects can begin with package inventories and scans.

## 15.4 Web Application Security Basics

[OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/) is a topic-based reference for identity, authorization, logging, uploads, CSRF, XSS, SQL injection, API security, TLS, and errors.

[OWASP Top 10](https://owasp.org/www-project-top-ten/) provides a basic risk map, including authorization, unprotected admin interfaces, unsafe uploads, information leakage, outdated dependencies, and sensitive logs.

[OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/) turns security requirements into acceptance checks. Put relevant items into specifications for products involving accounts, payments, enterprise customers, or sensitive data.

[OWASP API Security Top 10](https://owasp.org/www-project-api-security/) is especially relevant to object-level permissions, bulk exports, broad tokens, rate limits, and tenant isolation.

[CSP Evaluator](https://csp-evaluator.withgoogle.com/) checks Content Security Policy; [Security Headers](https://securityheaders.com/) checks HTTP security headers. Both complement rather than replace review.

Cloudflare, Fastly, Akamai, AWS WAF, Google Cloud Armor, and Azure Web Application Firewall may be compared by capability but are not linked. Application permissions, logs, and backups remain important before edge tooling.

## 15.5 Privacy, Data Processing, and Minimization

[FTC Start with Security](https://www.ftc.gov/business-guidance/small-businesses/cybersecurity/start-with-security) provides practical small-business security and data-handling guidance. Collect less data, retain it for less time, and use anonymous statistics where possible.

[NIST Privacy Framework](https://www.nist.gov/privacy-framework) helps separate identifying, governing, controlling, communicating, and protecting privacy risk; it does not write a privacy policy for you.

[ICO data protection self assessment](https://ico.org.uk/for-organisations/uk-gdpr-guidance-and-resources/accountability-and-governance/accountability-framework/) is a useful governance checklist for purpose, retention, access, deletion, and breach response, even outside the UK.

[Cookie Consent](https://github.com/orestbida/cookieconsent) and [Klaro](https://github.com/kiprotect/klaro) are open-source consent tools for analytics, ads, and embeds. Do not hand all user data to third parties merely to install analytics.

OneTrust, Didomi, Cookiebot, Termly, iubenda, and Osano may be compared by capability but are not linked. Early products should first inventory collected data and third-party scripts.

## 15.6 Open-Source License Choice

[Choose a License](https://choosealicense.com/) explains common MIT, Apache-2.0, GPL, and AGPL differences. It is not legal advice, and an absent license does not mean unrestricted use.

[Open Source Initiative Licenses](https://opensource.org/licenses) lists OSI-approved licenses. [SPDX License List](https://spdx.org/licenses/) provides machine-readable identifiers.

[REUSE Specification](https://reuse.software/spec/) adds explicit copyright and license information to files, useful when code, documents, images, and templates are mixed.

[Licensee](https://github.com/licensee/licensee) detects recognizable repository licenses; [ScanCode Toolkit](https://github.com/nexB/scancode-toolkit) performs deeper license and copyright scanning.

MIT may be simple for a directory or template, but copying third-party content, images, long text, datasets, or code requires checking the original license and attribution. A link can be included without copying the material.

## 15.7 Minimum Security Checklist for a One-Person Company

- Protect branches and require review for changes.

- Keep `.env` files, secrets, tokens, and certificates out of the repository.

- Use different credentials for production, testing, and local environments.

- Check permissions on admin pages and management APIs.

- Restrict uploaded file types, sizes, and access.

- Verify payment webhooks.

- Do not log passwords, tokens, card data, identity documents, or complete sensitive requests.

- Test dependency updates before merging.

- Back up the database and practice restoration.

- Keep README, LICENSE, privacy notes, and third-party service inventory synchronized.

## 15.8 Selection Order

First clarify secrets, permissions, backups, logs, dependency updates, and licenses. Then automate open-source and repository checks. Consider commercial security, privacy, and compliance platforms only when customers, regulation, enterprise sales, or data sensitivity justify them. Update security and privacy checks whenever adding login, payments, uploads, APIs, automation, integrations, or analytics.
