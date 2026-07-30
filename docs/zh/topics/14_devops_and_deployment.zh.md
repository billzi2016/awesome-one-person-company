# 14. DevOps 与部署

部署不是把代码跑起来一次。真正要解决的是：怎么从 Git 安全发布，失败怎么回滚，环境变量和密钥放哪里，数据库怎么备份，日志怎么看，服务器坏了怎么恢复，账单会不会失控。一人公司要优先选自己能理解和恢复的部署方式，而不是一开始追求企业级架构。

## 14.1 CI/CD 和发布流程

CI/CD 的作用是把构建、测试、检查和部署变成可重复流程。早期可以很简单：push 到分支跑检查，合并到 main 后部署。不要把部署完全交给手工命令，因为几周后你很难记得当时做了什么；也不要把每次小改都触发昂贵部署，内容批次和发布批次要分清。

- [GitHub Actions](https://docs.github.com/en/actions)：GitHub Actions 适合 GitHub 仓库里的测试、构建、发布和定时任务。它适合一人项目从最小 CI 开始。注意权限、secrets、workflow 触发条件和 Actions 分钟数，公开仓库更要防止危险 pull request 触发。

- [GitLab CI/CD](https://docs.gitlab.com/ci/pipelines/)：GitLab CI/CD 使用 `.gitlab-ci.yml` 配置 pipeline、stage 和 job。它适合 GitLab 或自托管 GitLab 项目。它的一体化体验强，但配置复杂后也需要拆分模板和明确 runner 权限。

- [Woodpecker CI](https://woodpecker-ci.org/docs/usage/intro)：Woodpecker 是开源 CI，使用 YAML pipeline 和 webhook 触发。它适合想自托管轻量 CI 的项目。自托管 CI 要自己维护 runner、缓存、密钥和升级。

- [Drone CI](https://docs.drone.io/)：Drone 是容器化 CI/CD 工具，适合用 Docker runner 执行构建和部署。它适合自托管和容器工作流。采用前要看清许可证、插件生态和项目维护状态。

- [Tekton](https://tekton.dev/)：Tekton 是 Kubernetes 原生 CI/CD 构建块，适合平台团队或 Kubernetes 环境。它适合把 pipeline 作为集群资源管理。对普通一人项目来说通常太重，除非你已经在 Kubernetes 上。

- [Dagger](https://docs.dagger.io/)：Dagger 用代码定义可移植 CI/CD pipeline。它适合希望本地和 CI 使用同一套构建逻辑的人。它能减少 YAML 复制，但也会引入一个新的 pipeline 开发方式。

商业 CI/CD 平台可作为对照，但不提供商业链接。CircleCI 偏托管 CI 和并行构建；Buildkite 偏自托管 agent 与云控制面；Bitbucket Pipelines 偏 Bitbucket 仓库一体化；Azure Pipelines 偏 Microsoft 和企业环境；Semaphore 偏快速 CI 和缓存；Harness 偏企业级持续交付和治理。

## 14.2 容器和镜像

容器能让开发、测试和部署更一致，但不等于自动可靠。Dockerfile、镜像大小、基础镜像更新、健康检查、非 root 用户、环境变量和持久化目录都要审查。AI 很容易生成能 build 的 Dockerfile，但里面可能有安全和缓存问题。

- [Docker](https://docs.docker.com/)：Docker 是容器构建和运行的基础工具。它适合把应用及其依赖打包成镜像。使用时要写清 build context、环境变量、端口、健康检查和持久化卷。

- [Docker Compose](https://docs.docker.com/compose/)：Docker Compose 适合本地和单机部署多个服务，比如 Web、数据库、Redis 和 worker。它适合一人项目的开发环境和小型自托管。生产使用时要补备份、监控、更新和故障恢复。

- [BuildKit](https://docs.docker.com/build/buildkit/)：BuildKit 是 Docker 构建后端，支持更高效的缓存、并行构建和 secret mount。它适合优化镜像构建速度和安全性。使用时不要把密钥写进镜像层。

- [Podman](https://podman.io/)：Podman 是无 daemon 的容器工具，支持 rootless 容器。它适合关注安全边界或 Red Hat 生态的人。采用前要确认部署平台和脚本是否兼容 Docker 命令习惯。

- [Distroless images](https://github.com/GoogleContainerTools/distroless)：Distroless 镜像只包含应用运行所需的最小运行时。它适合减少镜像攻击面。缺点是调试不方便，生产问题要靠日志和可观测性，而不是进容器临时修。

- [Docker Scout](https://docs.docker.com/scout/)：Docker Scout 用来分析镜像依赖和漏洞。它适合检查基础镜像、依赖和修复建议。它不能替代运行时安全和应用代码审查。

商业容器平台可作为对照，但不提供商业链接。Docker Hub 偏镜像分发和官方镜像生态；GitHub Container Registry 偏 GitHub 仓库旁的镜像托管；Amazon ECR 偏 AWS 镜像仓库；Google Artifact Registry 偏 Google Cloud 镜像和包管理；Azure Container Registry 偏 Azure 环境；Chainguard Images 偏安全加固基础镜像。

## 14.3 Kubernetes 和托管集群

Kubernetes 适合服务多、需要滚动发布、自动恢复、统一调度和复杂网络的系统。它也会带来集群、节点、Ingress、Helm、RBAC、存储、监控和升级成本。一人项目不要为了显得专业就上 Kubernetes；只有部署复杂度真的超过单机或托管 PaaS 时，再把它作为主路径。

- [Kubernetes](https://kubernetes.io/)：Kubernetes 是容器编排平台，负责调度、扩缩容、滚动更新和服务发现。它适合生产级多服务系统和复杂基础设施。它的 YAML、权限和运维面都很大，早期项目要谨慎采用。

- [Kubernetes concepts](https://kubernetes.io/docs/concepts/)：这份文档解释 Pod、Deployment、Service、Ingress、ConfigMap、Secret 和 workload 等核心概念。采用 Kubernetes 前至少要读懂这些概念。否则出问题时只能盲目改 YAML。

- [Helm](https://helm.sh/)：Helm 是 Kubernetes 包管理工具，适合安装和管理复杂应用。它能减少 YAML 复制。Chart 的默认值必须审查，尤其是权限、持久化、资源限制和暴露端口。

- [Kustomize](https://kustomize.io/)：Kustomize 用 patch 和 overlay 管理 Kubernetes YAML。它适合不同环境之间复用配置。它比模板更接近原始 YAML，但 overlay 多了也会难读。

- [Argo CD](https://argo-cd.readthedocs.io/)：Argo CD 是 GitOps 持续交付工具，会把 Git 中声明的状态同步到 Kubernetes。它适合集群环境和多应用部署。对一人项目来说，只有当你已经认真采用 GitOps 时才需要。

- [Flux](https://fluxcd.io/)：Flux 也是 Kubernetes GitOps 工具，适合从 Git 同步集群配置。它适合持续交付、环境配置和自动 reconciliation。采用前要明确 Git 分支、环境和权限边界。

- [Amazon EKS](https://docs.aws.amazon.com/eks/)：EKS 是 AWS 的托管 Kubernetes 服务，适合已经在 AWS 上运行、需要托管控制面和 AWS 资源集成的项目。它能减少自建控制面成本，但节点、网络、权限、存储和账单仍要自己管。

- [Google Kubernetes Engine](https://cloud.google.com/kubernetes-engine/docs)：GKE 是 Google Cloud 的托管 Kubernetes 服务，适合需要成熟托管集群、自动化运维和 Google Cloud 集成的项目。它适合认真使用 Kubernetes 的团队或产品。对一人公司来说，主要问题是复杂度和云账单。

- [Azure Kubernetes Service](https://learn.microsoft.com/en-us/azure/aks/)：AKS 是 Azure 的托管 Kubernetes 服务，适合 Microsoft 生态、企业客户和 Azure 资源集成。它适合已经在 Azure 上部署应用的人。采用前要看清网络、身份、监控和节点池成本。

商业 Kubernetes 平台可作为对照，但不提供商业链接。EKS 偏 AWS 生态和托管控制面；GKE 偏成熟 Kubernetes 自动化和 Google Cloud 集成；AKS 偏 Azure 企业环境；Red Hat OpenShift 偏企业 Kubernetes 平台和开发者门户；Rancher Prime 偏多集群管理；DigitalOcean Kubernetes 偏简单托管集群和中小项目。

## 14.4 自托管 PaaS 和单机部署

很多一人公司其实不需要 Kubernetes。一个 VPS、Docker Compose、反向代理、自动部署和备份就能跑很久。自托管 PaaS 的价值是把 Git 部署、域名、TLS、数据库、日志和回滚包装起来。它省的是部署管理时间，不是服务器安全责任。

- [Coolify](https://coolify.io/documentation)：Coolify 是开源自托管部署平台，可把应用、数据库和服务部署到自己的服务器。它适合想要类似 Vercel、Heroku、Netlify、Railway 体验，但希望控制服务器的人。它不负责服务器安全和系统更新，这部分仍然归你。

- [Coolify installation](https://coolify.io/docs/get-started/installation)：这份文档说明 Coolify 自托管安装要求和流程。采用前要看清支持系统、端口、防火墙、SSH 和 Docker 要求。不要在生产服务器上直接运行不理解的安装脚本。

- [Dokploy](https://docs.dokploy.com/)：Dokploy 是开源部署平台，支持 Docker、Docker Compose、应用、数据库和监控等能力。它适合想在 VPS 上管理多个服务的人。采用前要检查备份、权限和升级流程。

- [CapRover](https://caprover.com/)：CapRover 提供类似 PaaS 的自托管部署体验。它适合小团队和个人在服务器上部署多个应用。它能降低部署门槛，但服务器、存储和安全仍要维护。

- [Dokku](https://dokku.com/)：Dokku 是轻量 PaaS，支持 Git push 部署应用。它适合单机服务器上的小型应用。它简单，但插件、备份和系统升级要自己管。

- [Coolify comparison](https://docs.dokploy.com/docs/core/comparison)：这类对比可以帮助判断 Dokploy、CapRover、Dokku、Coolify 在 UI、Compose、多节点、权限、备份和回滚上的差异。选择时不要只看功能表，要看自己能否恢复故障。

商业托管运行时可作为对照，但不提供商业链接。Vercel 偏前端和 Next.js 部署；Netlify 偏静态站、Jamstack 和函数；Render 偏 Web 服务、worker 和数据库托管；Railway 偏快速原型和服务组合；Fly.io 偏全球部署和轻量服务；Heroku 偏传统 PaaS 体验；DigitalOcean App Platform 偏中小项目和简单云资源。

## 14.5 基础设施即代码和配置管理

基础设施如果只能在网页点出来，就很难回滚和复现。IaC 适合把云资源、数据库、网络、权限和部署配置写进仓库。它也会让错误更快放大，所以 plan、review 和环境隔离很重要。

- [Terraform](https://developer.hashicorp.com/terraform/docs)：Terraform 用声明式配置管理云资源和基础设施。它适合多云资源、网络、数据库和 IAM 管理。采用前要理解 state、plan、workspace 和 secret 管理。

- [OpenTofu](https://opentofu.org/docs/)：OpenTofu 是 Terraform 生态的开源分支。它适合希望使用开放治理 IaC 工具的人。采用时要确认 provider、state 和团队工具链兼容性。

- [Pulumi](https://www.pulumi.com/docs/)：Pulumi 用通用编程语言定义云资源。它适合喜欢 TypeScript、Python、Go 等语言表达基础设施的人。它灵活，但也容易把基础设施逻辑写得过于复杂。

- [Ansible](https://docs.ansible.com/)：Ansible 适合配置服务器、安装软件和执行运维任务。它适合 VPS、自托管和传统服务器环境。它不是云资源状态管理工具，和 Terraform/OpenTofu 关注点不同。

- [SOPS](https://github.com/getsops/sops)：SOPS 用来加密配置文件里的 secret，常配合 Git 使用。它适合把敏感配置纳入版本控制但保持加密。密钥管理和解密权限必须严格控制。

- [External Secrets Operator](https://external-secrets.io/)：External Secrets Operator 可以把外部 secret 管理系统同步到 Kubernetes Secret。它适合 Kubernetes 环境。没有 Kubernetes 时不必引入。

商业 IaC 和配置平台可作为对照，但不提供商业链接。Terraform Cloud 偏 Terraform 远程状态和协作；Spacelift 偏 IaC 工作流和策略；Env0 偏 Terraform/OpenTofu 管理；Pulumi Cloud 偏 Pulumi 组织和状态；Doppler 偏应用 secret 管理；1Password Secrets Automation 偏团队密钥和自动化注入。

## 14.6 入口、反向代理和 TLS

用户访问你的服务前，通常会经过 DNS、CDN、负载均衡、反向代理和 TLS。早期单机项目也要把域名、HTTPS、证书续期、HTTP 到 HTTPS 跳转、上传大小和超时配置清楚。不要把所有入口配置都放在一次手动 SSH 里。

- [Caddy](https://caddyserver.com/)：Caddy 是 Web 服务器和反向代理，自动 HTTPS 体验好。它适合小型自托管、静态文件、反向代理和多个域名。复杂企业流量治理不是它的主要场景。

- [Traefik](https://traefik.io/traefik/)：Traefik 适合容器环境和动态服务发现，常见于 Docker 和 Kubernetes。它适合自动发现服务、管理路由和 TLS。配置灵活也意味着排查时要理解 labels、middlewares 和 entrypoints。

- [Nginx](https://nginx.org/)：Nginx 是成熟 Web 服务器和反向代理，适合静态资源、反代、缓存和负载均衡。它稳定，资料多。配置复制前要看懂每个 location、proxy header 和缓存规则。

- [HAProxy](https://www.haproxy.org/)：HAProxy 适合高性能负载均衡和 TCP/HTTP 代理。它适合流量入口、健康检查和复杂路由。普通小项目不一定需要它。

- [Let's Encrypt](https://letsencrypt.org/)：Let's Encrypt 提供自动化 TLS 证书。它适合让自托管项目免费获得 HTTPS。证书签发和续期要自动化，不能靠手动更新。

- [Certbot](https://certbot.eff.org/)：Certbot 是 Let's Encrypt 证书自动化工具。它适合 Nginx、Apache 或手动证书场景。使用时要确认续期任务真的运行。

商业边缘入口和 WAF 平台可作为对照，但不提供商业链接。Cloudflare 偏 DNS、CDN、安全和 Workers；Fastly 偏可编程边缘和高性能缓存；Akamai 偏大型企业分发和安全；AWS Application Load Balancer 偏 AWS 服务入口；Google Cloud Load Balancing 偏 GCP 全球负载均衡；Azure Front Door 偏 Azure 全球入口和应用防护。

## 14.7 备份、运行检查和成本

部署完成后，真正的工作是维护。至少要知道应用是否活着、数据库是否备份、磁盘是否快满、证书是否会过期、账单是否异常。没有监控的部署，只是暂时没出事。

- [Healthchecks.io](https://github.com/healthchecks/healthchecks)：Healthchecks 是开源 cron 和任务心跳监控工具。它适合检查备份、同步、定时任务是否按时运行。它不执行任务，只告诉你任务没有按预期汇报。

- [Uptime Kuma](https://github.com/louislam/uptime-kuma)：Uptime Kuma 是开源 uptime 监控工具，适合监控网站、端口和服务可用性。它适合一人项目快速知道服务是否宕机。它不替代日志、指标和错误追踪。

- [Prometheus](https://prometheus.io/)：Prometheus 是指标采集和查询系统，适合服务指标、基础设施指标和告警。它适合需要更细运行状态的项目。它需要配合 exporter、告警和仪表盘，不是装上就有答案。

- [Grafana](https://grafana.com/oss/grafana/)：Grafana 用来展示指标、日志和多种数据源。它适合把 Prometheus、Loki、数据库和云监控数据做成仪表盘。它是观察界面，不是数据采集本身。

- [Loki](https://grafana.com/oss/loki/)：Loki 是日志聚合系统，适合和 Grafana 一起查看应用日志。它适合比直接 SSH 看日志更可控的场景。日志量和保留时间要控制，否则成本会失控。

- [OpenCost](https://www.opencost.io/)：OpenCost 用于 Kubernetes 成本可视化和分摊。它适合运行集群或多服务平台时理解资源成本。没有 Kubernetes 时不必引入它。

商业监控和成本平台可作为对照，但不提供商业链接。Datadog 偏统一监控、日志和 APM；New Relic 偏应用性能和可观测性；Grafana Cloud 偏托管指标、日志和仪表盘；Sentry 偏错误追踪；Better Stack 偏 uptime、日志和事故响应；AWS Cost Explorer 偏 AWS 账单分析；Google Cloud Billing 偏 GCP 成本管理；Azure Cost Management 偏 Azure 成本治理。

## 14.8 选择顺序

早期一人项目优先选择简单可恢复的路径：GitHub Actions 或 GitLab CI 跑检查，Vercel/Render/Fly.io/Coolify/Dokploy 这类运行时部署应用，PostgreSQL 做主库，Uptime Kuma 或 Healthchecks 监控关键路径。服务变多后再考虑 Docker Compose、Kubernetes、GitOps 和 IaC。上 Kubernetes、Terraform 或复杂监控前，先问自己能不能在半夜恢复服务和数据库。
