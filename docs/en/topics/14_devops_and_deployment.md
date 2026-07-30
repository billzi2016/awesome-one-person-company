# 14. DevOps and Deployment

Deployment is not merely making code run once. You need a safe Git release path, rollback, environment and secret storage, database backups, logs, disaster recovery, and cost control. A one-person company should choose a deployment path it can understand and recover before pursuing enterprise architecture.

## 14.1 CI/CD and Release Workflows

CI/CD makes builds, tests, checks, and deployment repeatable. Early on, a branch push can run checks and merging to `main` can deploy. Avoid entirely manual releases, but also avoid expensive deployment for every tiny change; separate content and release batches.

- [GitHub Actions](https://docs.github.com/en/actions): Tests, builds, releases, and schedules for GitHub repositories. Start with minimal CI and review permissions, secrets, triggers, and minutes, especially for pull requests in public repositories.

- [GitLab CI/CD](https://docs.gitlab.com/ci/pipelines/): Pipelines, stages, and jobs configured in `.gitlab-ci.yml` for GitLab or self-hosted GitLab. Split complex templates and define runner permissions.

- [Woodpecker CI](https://woodpecker-ci.org/docs/usage/intro): Open-source YAML and webhook-driven CI for lightweight self-hosting. You maintain runners, caches, secrets, and upgrades.

- [Drone CI](https://docs.drone.io/): Containerized CI/CD using Docker runners for self-hosted workflows. Review license, plugins, and maintenance.

- [Tekton](https://tekton.dev/): Kubernetes-native CI/CD building blocks for platform teams and Kubernetes environments. Usually too heavy for an ordinary solo project.

- [Dagger](https://docs.dagger.io/): Defines portable CI/CD pipelines in code, reducing duplicated YAML while introducing another pipeline-development model.

CI/CD platforms may be compared by capability but are not linked: CircleCI, Buildkite, Bitbucket Pipelines, Azure Pipelines, Semaphore, and Harness.

## 14.2 Containers and Images

Containers improve consistency but do not create reliability automatically. Review Dockerfiles, image size, base-image updates, health checks, non-root users, environment variables, and persistent directories. A Dockerfile that builds can still contain security and caching problems.

- [Docker](https://docs.docker.com/): Builds and runs application images. Define build context, environment variables, ports, health checks, and volumes.

- [Docker Compose](https://docs.docker.com/compose/): Runs web, database, Redis, and worker services locally or on one host. Production use needs backups, monitoring, updates, and recovery.

- [BuildKit](https://docs.docker.com/build/buildkit/): Docker build backend with efficient caching, parallel builds, and secret mounts. Never write secrets into image layers.

- [Podman](https://podman.io/): Daemonless container tool supporting rootless containers. Confirm platform and script compatibility with Docker conventions.

- [Distroless images](https://github.com/GoogleContainerTools/distroless): Minimal runtime images that reduce attack surface. Debug through logs and observability rather than modifying production containers.

- [Docker Scout](https://docs.docker.com/scout/): Analyzes image dependencies and vulnerabilities. It complements rather than replaces runtime security and application review.

Container platforms may be compared by capability but are not linked: Docker Hub, GitHub Container Registry, Amazon ECR, Google Artifact Registry, Azure Container Registry, and Chainguard Images.

## 14.3 Kubernetes and Managed Clusters

Kubernetes suits many services, rolling releases, recovery, scheduling, and complex networks, but adds clusters, nodes, ingress, Helm, RBAC, storage, monitoring, and upgrades. Do not adopt it for appearance; use it only when single-host or hosted-PaaS complexity is genuinely exceeded.

- [Kubernetes](https://kubernetes.io/): Container orchestration for scheduling, scaling, rolling updates, and service discovery. Its YAML, permissions, and operations surface are large.

- [Kubernetes concepts](https://kubernetes.io/docs/concepts/): Core concepts including Pod, Deployment, Service, Ingress, ConfigMap, Secret, and workloads. Understand these before changing YAML.

- [Helm](https://helm.sh/): Kubernetes package management for complex applications. Review chart defaults, permissions, persistence, resource limits, and exposed ports.

- [Kustomize](https://kustomize.io/): Patch and overlay management for reusable environment configuration. Many overlays can become difficult to read.

- [Argo CD](https://argo-cd.readthedocs.io/): GitOps delivery that synchronizes declared Git state into Kubernetes. It is useful only when GitOps is genuinely adopted.

- [Flux](https://fluxcd.io/): Kubernetes GitOps synchronization and reconciliation. Define branches, environments, and permissions clearly.

- [Amazon EKS](https://docs.aws.amazon.com/eks/): Managed Kubernetes control plane in AWS. Nodes, networks, permissions, storage, and billing remain your responsibility.

- [Google Kubernetes Engine](https://cloud.google.com/kubernetes-engine/docs): Managed Kubernetes integrated with Google Cloud. It reduces control-plane operations but not complexity or cloud cost.

- [Azure Kubernetes Service](https://learn.microsoft.com/en-us/azure/aks/): Managed Kubernetes for Azure and Microsoft ecosystems. Review networking, identity, monitoring, and node-pool cost.

Kubernetes platforms may be compared by capability but are not linked: EKS, GKE, AKS, Red Hat OpenShift, Rancher Prime, and DigitalOcean Kubernetes.

## 14.4 Self-Hosted PaaS and Single-Host Deployment

Many one-person companies need only a VPS, Docker Compose, a reverse proxy, automated deployment, and backups. Self-hosted PaaS packages Git deployment, domains, TLS, databases, logs, and rollback; it saves deployment management, not server security responsibility.

- [Coolify](https://coolify.io/documentation): Open-source self-hosted deployment for applications, databases, and services. You still own server security and system updates.

- [Coolify installation](https://coolify.io/docs/get-started/installation): Installation requirements for systems, ports, firewalls, SSH, and Docker. Do not run an unexplained script on production.

- [Dokploy](https://docs.dokploy.com/): Open-source deployment for Docker, Compose, applications, databases, and monitoring. Check backup, permissions, and upgrades.

- [CapRover](https://caprover.com/): PaaS-like self-hosting for multiple applications. It lowers deployment friction but not server, storage, or security work.

- [Dokku](https://dokku.com/): Lightweight Git-push PaaS for small single-server applications. Plugins, backups, and system upgrades remain yours.

- [Coolify comparison](https://docs.dokploy.com/docs/core/comparison): A comparison of self-hosted deployment features such as UI, Compose, multi-node, permissions, backups, and rollback. Choose by recoverability, not feature count.

Hosted runtimes may be compared by capability but are not linked: Vercel, Netlify, Render, Railway, Fly.io, Heroku, and DigitalOcean App Platform.

## 14.5 Infrastructure as Code and Configuration

Infrastructure that exists only in a web console is difficult to reproduce and roll back. IaC puts cloud resources, databases, networks, permissions, and deployment configuration in the repository. Use plan, review, and environment isolation because configuration errors scale quickly.

- [Terraform](https://developer.hashicorp.com/terraform/docs): Declarative cloud and infrastructure management. Understand state, plan, workspaces, and secrets.

- [OpenTofu](https://opentofu.org/docs/): Open-governance Terraform ecosystem fork. Confirm provider, state, and toolchain compatibility.

- [Pulumi](https://www.pulumi.com/docs/): Defines infrastructure in TypeScript, Python, Go, and other languages. Its flexibility can also make infrastructure logic too complex.

- [Ansible](https://docs.ansible.com/): Server configuration, software installation, and operations for VPS and traditional servers. It differs from cloud-state management.

- [SOPS](https://github.com/getsops/sops): Encrypts YAML, JSON, and environment configuration for version control. Control decryption keys and permissions strictly.

- [External Secrets Operator](https://external-secrets.io/): Syncs external secret managers into Kubernetes Secrets. It is unnecessary without Kubernetes.

Infrastructure and configuration platforms may be compared by capability but are not linked: Terraform Cloud, Spacelift, env0, Pulumi Cloud, Doppler, and 1Password Secrets Automation.

## 14.6 Entry Points, Proxies, and TLS

DNS, CDN, load balancing, reverse proxies, and TLS usually sit before the service. Even a single-host project should define domains, HTTPS, renewal, redirects, upload limits, and timeouts rather than leaving the entry point in manual SSH commands.

- [Caddy](https://caddyserver.com/): Web server and reverse proxy with automatic HTTPS for small self-hosted deployments, static files, proxies, and multiple domains.

- [Traefik](https://traefik.io/traefik/): Container-aware proxy and service discovery for Docker and Kubernetes. Understand labels, middleware, and entrypoints when debugging.

- [Nginx](https://nginx.org/): Mature web server and reverse proxy for static assets, caching, load balancing, and traditional deployment. Review locations, proxy headers, and cache rules.

- [HAProxy](https://www.haproxy.org/): High-performance TCP/HTTP load balancing and proxying. Small projects may not need it.

- [Let's Encrypt](https://letsencrypt.org/): Automated TLS certificates for free HTTPS. Automate issuance and renewal.

- [Certbot](https://certbot.eff.org/): Automates Let's Encrypt certificates for Nginx, Apache, and manual setups. Verify renewal actually runs.

Edge and WAF platforms may be compared by capability but are not linked: Cloudflare, Fastly, Akamai, AWS Application Load Balancer, Google Cloud Load Balancing, and Azure Front Door.

## 14.7 Backups, Run Checks, and Cost

After deployment, maintenance begins. Know whether the application is alive, databases are backed up, disks are filling, certificates expire, and bills are abnormal. A deployment without monitoring only means nothing has failed yet.

- [Healthchecks.io](https://github.com/healthchecks/healthchecks): Open-source heartbeat monitoring for backups, syncs, and scheduled jobs. It does not execute tasks.

- [Uptime Kuma](https://github.com/louislam/uptime-kuma): Self-hosted uptime monitoring for websites, ports, and services. It complements rather than replaces logs, metrics, and error tracking.

- [Prometheus](https://prometheus.io/): Metrics collection and queries for services, infrastructure, and alerts. It needs exporters, alerting, and dashboards.

- [Grafana](https://grafana.com/oss/grafana/): Dashboards for metrics, logs, and multiple data sources. It is a viewing layer, not collection itself.

- [Loki](https://grafana.com/oss/loki/): Log aggregation often paired with Grafana. Control volume and retention to prevent cost growth.

- [OpenCost](https://www.opencost.io/): Kubernetes cost visibility and allocation. It is unnecessary without Kubernetes.

Monitoring and cost platforms may be compared by capability but are not linked: Datadog, New Relic, Grafana Cloud, Sentry, Better Stack, AWS Cost Explorer, Google Cloud Billing, and Azure Cost Management.

## 14.8 Selection Order

Start with a recoverable path: GitHub Actions or GitLab CI for checks, a simple runtime such as Vercel, Render, Fly.io, Coolify, or Dokploy, PostgreSQL as the main database, and Uptime Kuma or Healthchecks for critical paths. Add Compose, Kubernetes, GitOps, and IaC as services grow. Before adopting Kubernetes, Terraform, or complex monitoring, ask whether you can restore the service and database at night.
