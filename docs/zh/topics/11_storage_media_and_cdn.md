# 11. 存储、媒体与 CDN

文件系统经常被低估。用户上传头像、合同、发票、视频、图片、导出文件和数字商品之后，你要负责权限、备份、删除、缓存、病毒扫描、格式转换和下载体验。对象存储和 CDN 可以省很多基础设施时间，但不能替你决定谁能访问文件、文件保留多久、删除是否真正生效。

## 11.1 对象存储和文件系统

对象存储适合保存图片、附件、导出文件、备份和用户上传内容。它和数据库不是一回事：数据库保存元数据、权限和业务关系；对象存储保存文件本体。早期项目不要把文件路径散落在代码里，要把 bucket、key、content type、大小、owner、可见性和删除状态写进数据模型。

- [MinIO](https://min.io/)：MinIO 是 S3 兼容对象存储，适合自托管文件、图片、备份和私有部署。它适合希望保留 S3 API 兼容性、但不想完全依赖商业云对象存储的人。自托管时要自己负责容量规划、访问策略、备份和升级。

- [SeaweedFS](https://github.com/seaweedfs/seaweedfs)：SeaweedFS 是分布式存储系统，支持对象存储、文件系统和大量小文件场景。它适合文件数量多、需要水平扩展或自托管存储的项目。它是基础设施组件，不是简单上传插件，采用前要评估运维能力。

- [Garage](https://garagehq.deuxfleurs.fr/)：Garage 是开源分布式对象存储，目标是自托管和小型基础设施环境。它适合想在自己的服务器或多节点环境里保存对象数据的人。采用前要确认 S3 兼容范围、备份和恢复流程。

- [Rclone](https://rclone.org/)：Rclone 用来在本地文件系统和多种云存储之间同步、复制和迁移文件。它适合备份、迁移和跨存储服务搬数据。它不是应用内文件权限系统，只是运维和数据移动工具。

- [Restic](https://restic.net/)：Restic 是开源备份工具，支持加密、去重和多种后端。它适合给文件、服务器和对象存储相关数据做备份。备份之后要定期做恢复演练，否则只知道“备份跑过”没有实际意义。

商业对象存储可作为对照，但不提供商业链接。Amazon S3 偏成熟对象存储生态和工具兼容；Cloudflare R2 偏低出口成本和边缘生态；Google Cloud Storage 偏 Google Cloud 数据和计算服务集成；Azure Blob Storage 偏 Azure 企业环境；Backblaze B2 偏低成本对象存储；Wasabi 偏简单定价和备份场景；DigitalOcean Spaces 偏中小项目和简单云资源组合。

## 11.2 上传、断点续传和前端体验

上传功能不只是一个 input。大文件、移动网络、浏览器关闭、重复上传、权限校验、进度条和失败重试都会影响体验。早期小文件可以简单上传；一旦涉及视频、压缩包、素材或客户文件，就要考虑断点续传和后端校验。

- [tus protocol](https://tus.io/protocols/resumable-upload)：tus 是基于 HTTP 的断点续传协议。它适合大文件、不稳定网络和需要暂停恢复的上传场景。它解决上传恢复问题，不负责业务权限、文件扫描和后续处理。

- [tusd](https://tus.github.io/tusd/)：tusd 是 tus 协议的官方参考服务端实现，支持本地磁盘、S3、Azure Blob、Google Cloud Storage 等后端，并提供 hooks。它适合不想从零写断点续传服务的人。使用 hooks 时要把鉴权、文件校验和后处理流程写清楚。

- [Uppy](https://uppy.io/)：Uppy 是前端文件上传工具，支持进度、重试、远程来源、摄像头、图片编辑和 tus。它适合需要较完整上传体验的 Web 应用。它只处理客户端上传流程，服务端仍要负责存储、权限和安全。

- [Uppy core 文档](https://uppy.io/docs/uppy/)：这份文档说明 Uppy 如何管理文件状态、上传进度、失败重试和事件。采用 Uppy 前应先理解上传生命周期。否则前端看似上传成功，后端文件状态可能没有和业务记录对上。

- [FilePond](https://pqina.nl/filepond/)：FilePond 是前端文件上传组件，适合图片、附件和表单上传体验。它适合需要快速做拖拽、预览和进度状态的项目。复杂断点续传和后端处理仍要看插件与服务端方案。

- [Dropzone](https://www.dropzone.dev/)：Dropzone 是经典拖拽上传库，适合简单文件上传界面。它能快速改善上传 UI。它不解决对象存储签名 URL、权限和大文件恢复这些后端问题。

商业上传和文件处理平台可作为对照，但不提供商业链接。UploadThing 偏开发者友好的应用上传流程；Filestack 偏文件选择、上传和转换；Uploadcare 偏上传、图片处理和 CDN；Transloadit 偏文件编码、视频处理和自动化工作流。

## 11.3 图片处理和媒体转换

用户上传原图通常不适合直接展示。你需要缩略图、尺寸限制、格式转换、压缩、裁剪、EXIF 处理和缓存。图片处理可以在上传后异步完成，也可以通过图片代理按请求生成。不要把未校验的外部 URL 直接交给图片代理，否则容易造成 SSRF、资源滥用和缓存污染。

- [imgproxy](https://docs.imgproxy.net/usage/processing)：imgproxy 通过 URL 参数处理图片，可以裁剪、缩放、转格式和缓存结果。它适合头像、封面、商品图和内容图片的动态处理。生产环境必须配置签名和来源限制，不能开放任意图片处理入口。

- [Thumbor](https://github.com/thumbor/thumbor)：Thumbor 是开源图片服务，支持裁剪、缩放、滤镜和智能处理。它适合需要独立图片处理服务的项目。它需要部署和安全配置，尤其要限制来源和处理参数。

- [Sharp](https://sharp.pixelplumbing.com/)：Sharp 是 Node.js 图片处理库，适合上传后生成缩略图、压缩图片和转换格式。它适合后端任务或 serverless 图片处理。大批量处理时要关注内存、CPU 和并发限制。

- [ImageMagick](https://imagemagick.org/)：ImageMagick 是成熟的图像处理工具，支持大量格式和转换操作。它适合脚本处理、批量转换和复杂图像任务。历史上图像处理工具经常出现安全问题，处理用户上传文件时要隔离执行环境。

- [FFmpeg](https://ffmpeg.org/)：FFmpeg 是音视频处理工具，适合转码、截帧、压缩、抽取音频和生成预览。它适合视频、音频和媒体产品。它资源消耗大，适合放进后台队列而不是请求线程里直接运行。

- [MediaCMS](https://github.com/mediacms-io/mediacms)：MediaCMS 是开源媒体内容管理系统，适合视频、音频和图片发布。它适合想自托管媒体站或内部媒体库的人。它不是简单文件上传组件，更像完整媒体应用。

商业媒体平台可作为对照，但不提供商业链接。Cloudinary 偏图片管理、转换和交付；Mux 偏视频上传、转码、播放和分析；ImageKit 偏图片优化、变换和 CDN；Bunny Stream 偏视频托管和分发；Cloudflare Images 偏图片存储、变换和边缘交付；Amazon IVS 偏直播和互动视频。

## 11.4 CDN、缓存和交付

CDN 能让文件离用户更近，也能降低源站压力。它的问题是缓存很容易把错误内容、过期权限或旧文件继续发给用户。公开静态资源适合长缓存；带权限的下载、发票、合同和私人文件要用签名 URL、短期链接或应用层鉴权。

- [RFC 9111 HTTP Caching](https://www.rfc-editor.org/rfc/rfc9111)：RFC 9111 定义 HTTP 缓存语义，是理解 Cache-Control、ETag、Age 和缓存验证的基础。它适合设计 CDN 和浏览器缓存策略。文件更新后用户还看到旧版本，通常就是缓存策略没想清楚。

- [MDN HTTP caching](https://developer.mozilla.org/en-US/docs/Web/HTTP/Caching)：MDN 的 HTTP caching 说明适合快速理解浏览器缓存、共享缓存和 Cache-Control。它适合前端和后端一起设计静态资源策略。公开资源和私有资源不能用同一套缓存规则。

- [Varnish Cache](https://varnish-cache.org/)：Varnish 是 HTTP 加速和反向代理缓存。它适合高流量网站、内容站和需要自定义缓存规则的场景。对普通一人 SaaS 来说，托管 CDN 更省事，只有缓存规则复杂或自托管需求明确时才考虑 Varnish。

- [Nginx caching](https://docs.nginx.com/nginx/admin-guide/content-cache/content-caching/)：Nginx 可以做反向代理缓存，适合自托管环境下缓存静态资源或 API 响应。它适合已经用 Nginx 做入口的项目。缓存动态内容时要非常小心权限和用户隔离。

- [Caddy](https://caddyserver.com/)：Caddy 是 Web 服务器和反向代理，自动 HTTPS 体验好。它适合小项目、静态文件服务和反向代理。它可以作为文件服务入口，但对象存储、权限和 CDN 仍要单独设计。

商业 CDN 和边缘平台可作为对照，但不提供商业链接。Cloudflare 偏全局 CDN、DNS、安全和 Workers 边缘能力；Fastly 偏可编程边缘和高性能缓存；Akamai 偏大型企业分发、安全和全球边缘网络；Bunny CDN 偏成本较低、配置直接的静态资源分发；Amazon CloudFront 适合已经在 AWS 上使用 S3、Lambda 或其他云服务的项目；Google Cloud CDN 适合已经在 Google Cloud 上使用负载均衡和 Cloud Storage 的项目；Azure Front Door 适合已经在 Azure 上做全球入口、加速和应用防护的项目。

## 11.5 数字交付和访问控制

如果产品卖的是文件、模板、课程、报告、代码包或素材，下载权限就是业务核心。文件是否能被转发、链接是否会过期、退款后是否停权、购买记录和文件版本怎么对应，都要写进系统。不要把付费数字商品放在公开 URL 下，只靠页面隐藏链接。

- 签名 URL 适合短时间授权下载私有文件。它能避免应用服务器直接转发大文件。限制是 URL 泄露后在过期前仍可能被使用，所以过期时间和权限范围要短而明确。

- 版本化文件适合模板、报告、软件包和可更新数字商品。它能让用户知道自己下载的是哪个版本。限制是你要维护版本、变更记录和旧版本访问策略。

- 水印和下载日志适合高价值文档、报告和素材。它能减少滥用，也能帮助排查泄露。它不能真正阻止截图或转发，只能提高追踪能力。

- 病毒扫描适合用户上传文件、附件和客户共享资料。它能降低恶意文件进入系统或被其他用户下载的风险。扫描结果也要进文件状态，不要只在后台静默失败。

商业数字交付平台可作为对照，但不提供商业链接。Gumroad 偏独立创作者销售数字商品；Lemon Squeezy 偏软件、license 和数字下载；Shopify Digital Products 偏电商店铺里的数字商品；SendOwl 偏文件交付、license 和下载控制；Podia 偏课程、会员和数字内容销售。

## 11.6 选择顺序

普通 SaaS 先用托管对象存储或自托管 MinIO 保存文件，用数据库保存文件元数据和权限。需要大文件时加入 tus、tusd 或 Uppy；需要大量图片时加入 imgproxy、Sharp 或 Thumbor；需要视频时再考虑 FFmpeg、MediaCMS 或商业媒体平台。CDN 最后看访问量和地域需求，别在权限还没设计清楚时先把私有文件放进公开缓存。
