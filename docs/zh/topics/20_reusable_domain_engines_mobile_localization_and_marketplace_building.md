# 20. 可复用领域引擎、移动端、本地化与 marketplace

很多一人公司项目不该从零造轮子。搜索、地图、聊天、排期、棋类、支付、marketplace、多语言、移动端、CMS、文件处理、权限、通知，这些领域已经有大量成熟组件。真正要判断的是：哪些轮子能直接用，哪些只能参考，哪些许可证或复杂度会让你后面付出代价。

## 20.1 搜索和推荐

[Meilisearch](https://github.com/meilisearch/meilisearch) 适合站内搜索、文档搜索、商品搜索和轻量 hybrid search。它上手快，适合一人公司把“能搜到”先做出来。

[Typesense](https://github.com/typesense/typesense) 适合 typo-tolerant、faceted、geo、vector 和 semantic/hybrid search 场景。它更强调开发体验和低运维门槛，适合目录、商品、内容、工具集合和本地数据搜索。

[OpenSearch](https://github.com/opensearch-project/OpenSearch) 适合更重的搜索、日志、分析和复杂查询场景。功能强，但一人公司要认真评估运维成本。

[Vespa](https://github.com/vespa-engine/vespa) 适合搜索、推荐、向量检索和大规模排序。它适合复杂产品，不适合早期小站点硬上。

Algolia、Elastic Cloud、Pinecone、Weaviate Cloud、Qdrant Cloud 这类商业搜索和向量平台可以作为能力对照：它们通常提供托管索引、搜索 API、向量检索、语义搜索、排序、分析和扩展能力。这里不提供商业链接；早期先用 Meilisearch 或 Typesense 这类简单方案更稳。

## 20.2 地图、地理和位置服务

[OpenStreetMap](https://www.openstreetmap.org/about) 是开放地图数据入口，适合理解地图数据来源和开放贡献模式。使用 OSM 数据时要看清楚 tile、geocoding、routing 和 attribution 要求，不要把免费地图当成无限商用 API。

[Leaflet](https://github.com/Leaflet/Leaflet) 适合 Web 地图展示，轻量、成熟，适合点位、区域、路线和交互地图。[MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js) 适合矢量地图和更现代的地图渲染。

[Nominatim](https://github.com/osm-search/Nominatim) 适合地名搜索和 geocoding。[Valhalla](https://github.com/valhalla/valhalla) 和 [OSRM](https://github.com/Project-OSRM/osrm-backend) 适合 routing。[OpenRouteService](https://github.com/GIScience/openrouteservice) 适合路线、等时圈和地理服务。

Google Maps Platform、Mapbox、HERE、TomTom、Esri、Radar 这类商业地图平台可以作为能力对照：它们通常提供地图瓦片、geocoding、routing、places、移动 SDK、地理围栏和 SLA。这里不提供商业链接；地图项目要先估算 API 调用量和缓存策略。

## 20.3 聊天、实时协作和通知

[Matrix](https://matrix.org/) 是开放通信协议，适合去中心化聊天、房间、身份和 federation 场景。[Synapse](https://github.com/element-hq/synapse) 是 Matrix homeserver 实现之一。

[Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) 是开源团队聊天平台，适合内部协作、社区和客户沟通。[Mattermost](https://github.com/mattermost/mattermost) 适合团队消息、playbooks、协作和开发团队流程。

[LiveKit](https://github.com/livekit/livekit) 适合实时音视频、会议、语音房和 AI agent voice 场景。[Jitsi Meet](https://github.com/jitsi/jitsi-meet) 适合开源视频会议。

[Novu](https://github.com/novuhq/novu) 是开源通知基础设施，适合把邮件、站内信、短信、push、chat 通知统一管理。[ntfy](https://github.com/binwiederhier/ntfy) 适合简单 push notification。

Slack、Discord、Twilio、Sendbird、Stream、Pusher、Ably、Agora 这类商业通信和实时平台可以作为能力对照：它们通常提供聊天、频道、presence、消息历史、音视频、短信、推送、websocket 和扩展能力。这里不提供商业链接；实时系统会快速增加复杂度，先确认是否真需要实时。

## 20.4 排期、预约和日历

[Cal.com](https://github.com/calcom/cal.com) 是开源预约和排期平台，适合 demo、咨询、服务预约、专家市场和客户 onboarding。

[FullCalendar](https://github.com/fullcalendar/fullcalendar) 适合 Web 日历 UI，覆盖月/周/日视图、事件拖拽和日程展示。[RRule.js](https://github.com/jakubroztocil/rrule) 适合重复规则，处理 recurring events。

[Nylas Node SDK](https://github.com/nylas/nylas-nodejs) 可作为邮件/日历 API 接入参考，但具体商业 API 使用要看平台规则和价格。日历同步最容易踩坑的是时区、重复事件、取消、外部邀请和权限。

Calendly、SavvyCal、Acuity Scheduling、Google Calendar API、Microsoft Graph Calendar、Nylas 这类商业或平台能力可以作为对照：它们通常提供预约页、日历同步、提醒、会议链接、表单、支付和团队排班。这里不提供商业链接。

## 20.5 Commerce、订阅和 marketplace 基础

[Medusa](https://github.com/medusajs/medusa) 是可定制 commerce platform，适合商品、订单、购物车、定价、促销、库存、B2B/B2C 和 marketplace-like 场景。它能省掉大量 commerce 基础逻辑，但仍然需要你理解支付、税务、履约和客服。

[Saleor](https://github.com/saleor/saleor) 是 GraphQL-first commerce platform，适合 headless commerce、复杂商品和多渠道销售。[Vendure](https://github.com/vendure-ecommerce/vendure) 是 TypeScript commerce framework，适合需要插件化和后端可控的 commerce 项目。

[Spree Commerce](https://github.com/spree/spree) 是 Ruby 生态 commerce 方案，适合研究成熟电商模块结构。[Reaction Commerce](https://github.com/reactioncommerce/reaction) 可作为 headless commerce 历史项目参考，使用前要检查维护状态。

Shopify、BigCommerce、Stripe Connect、Sharetribe、MarketplaceKit、Mirakl 这类商业 commerce 和 marketplace 平台可以作为能力对照：它们通常提供店铺、支付、税务、订单、卖家管理、分账、目录、库存、履约和平台治理能力。这里不提供商业链接；marketplace 的难点通常不是建页面，而是供需两端、信任、争议、支付和合规。

## 20.6 游戏、棋类和可复用规则引擎

[Lichess](https://github.com/lichess-org/lila) 是开源在线 chess server，覆盖实时对局、分析、锦标赛、战术训练、移动端和多语言。它适合研究大型棋类平台怎么组织规则、匹配、分析和社区。

[Stockfish](https://github.com/official-stockfish/Stockfish) 是开源 UCI chess engine，适合棋类分析、AI 对手和走法评估。注意 GPLv3 义务，尤其是分发和修改后源码提供。

[Leela Chess Zero](https://github.com/LeelaChessZero/lc0) 是神经网络 chess engine 方向，适合研究自对弈和神经网络评估。[python-chess](https://github.com/niklasf/python-chess) 适合快速处理棋盘、合法走法、PGN、UCI 和引擎接口。

[OpenSpiel](https://github.com/google-deepmind/open_spiel) 适合博弈研究和多种游戏环境。[boardgame.io](https://github.com/boardgameio/boardgame.io) 适合回合制桌游状态管理、多人同步和规则组织。

Chess.com、Lichess API、Board Game Arena、Tabletopia、Steamworks 这类平台或商业服务可以作为能力对照：它们通常提供对局、社区、分发、多人、成就、排行榜和平台流量。这里不提供商业链接；做游戏类产品时，要先确认规则版权、素材版权、反作弊和社区管理。

## 20.7 移动端和跨端

[Flutter](https://flutter.dev/) 是开源跨平台 UI framework，可从一套代码构建 mobile、web、desktop 和 embedded 应用。它适合希望 UI 一致、跨端覆盖较广的项目。

[React Native](https://github.com/facebook/react-native) 适合用 React 构建 native 应用，生态成熟，适合已有前端能力的一人公司。[Expo](https://github.com/expo/expo) 可以降低 React Native 开发、构建、更新和发布成本。

[Ionic Framework](https://github.com/ionic-team/ionic-framework) 适合 Web 技术栈跨端应用。[Capacitor](https://github.com/ionic-team/capacitor) 适合把 Web app 包装成移动应用并接入 native 能力。

[Tauri](https://github.com/tauri-apps/tauri) 适合桌面应用，使用 Web 前端加 Rust 后端，包体通常比 Electron 小。[Electron](https://github.com/electron/electron) 适合桌面应用和成熟生态，但资源占用更高。

Expo Application Services、Apple Developer Program、Google Play Console、Firebase App Distribution、RevenueCat、App Store Connect 这类商业或平台能力可以作为对照：它们通常提供构建、测试、内购、订阅、分发、崩溃报告和应用商店流程。这里不提供商业链接；移动端不是“顺手包一下”，要考虑审核、版本、通知、支付规则和设备测试。

## 20.8 本地化、多语言和国际化

[FormatJS](https://github.com/formatjs/formatjs) 适合 JavaScript/TypeScript 国际化，覆盖 ICU message、日期、数字和复数。[i18next](https://github.com/i18next/i18next) 是成熟 i18n 框架，适合 Web 和多端项目。

[Weblate](https://github.com/WeblateOrg/weblate) 是开源翻译管理平台，适合多人翻译、术语、审核和持续本地化。[Tolgee](https://github.com/tolgee/tolgee-platform) 也是开源 localization platform，适合产品内翻译管理和协作。

[Crowdin CLI](https://github.com/crowdin/crowdin-cli) 和 Lokalise CLI 这类工具适合把翻译流程接入 CI/CD。商业平台名称可以作为能力对照，但不提供商业链接。

Crowdin、Lokalise、Phrase、Transifex、POEditor、Smartling 这类商业本地化平台可以作为能力对照：它们通常提供翻译记忆、术语表、截图上下文、审核、机器翻译、分支同步和团队权限。这里不提供商业链接；一人公司至少要先把文案 key、语言文件和 URL 结构设计好。

## 20.9 CMS、文档和内容模型

[Strapi](https://github.com/strapi/strapi) 是开源 headless CMS，适合内容模型、API、权限和后台编辑。[Directus](https://github.com/directus/directus) 适合把数据库变成 API 和管理后台，适合已有数据模型的内容管理。

[Payload CMS](https://github.com/payloadcms/payload) 是 TypeScript CMS，适合需要代码优先内容模型和 Next.js 生态的项目。[Keystone](https://github.com/keystonejs/keystone) 适合 GraphQL、管理后台和内容/业务数据管理。

[Sanity Studio](https://github.com/sanity-io/sanity) 是开源 studio + 商业内容平台模式，适合结构化内容和编辑体验；如果使用托管能力，需要看商业条款。

Contentful、Sanity、Storyblok、DatoCMS、Hygraph、Prismic 这类商业 headless CMS 可以作为能力对照：它们通常提供托管内容 API、编辑器、权限、preview、媒体、发布流程和多语言。这里不提供商业链接；如果内容是核心资产，要确认导出和迁移。

## 20.10 文档、PDF、图片和文件处理

[Pandoc](https://github.com/jgm/pandoc) 适合文档格式转换。[LibreOffice](https://www.libreoffice.org/) 可以用于文档编辑和批量转换。[pdfcpu](https://github.com/pdfcpu/pdfcpu) 适合 PDF 处理。[Stirling PDF](https://github.com/Stirling-Tools/Stirling-PDF) 提供自托管 PDF 工具集合。

[ImageMagick](https://github.com/ImageMagick/ImageMagick) 适合图片转换和处理。[Sharp](https://github.com/lovell/sharp) 适合 Node.js 图片压缩、裁剪和格式转换。[FFmpeg](https://github.com/FFmpeg/FFmpeg) 适合视频、音频和媒体处理。

Cloudinary、Imgix、Mux、Transloadit、Adobe PDF Services、DocuSign、Dropbox Sign 这类商业媒体、文档和签署平台可以作为能力对照：它们通常提供图片优化、视频转码、PDF API、签署流程、存储和 CDN。这里不提供商业链接；文件处理要特别注意用户上传安全、版权和数据保留。

## 20.11 选择顺序

做一人公司时，先问这个模块是不是业务差异点。如果不是，就优先用成熟工具。搜索、认证、支付、邮件、存储、后台、预约、文档、分析、客服都不值得从零写。真正值得自研的，通常是你的数据模型、工作流、用户体验、行业规则或自动化能力。

选轮子时按这个顺序看：

- 许可证是否允许你的使用和分发方式。
- 项目是否还在维护。
- 数据能不能导出。
- 能不能自托管或迁移。
- 是否有 API 和文档。
- 和现有技术栈是否匹配。
- 出问题时你能不能修。
- 商业平台是否有可承受的价格和退出路径。

一个好的一人公司技术栈，不是全部自研，也不是全部 SaaS，而是把有限精力放到客户愿意付费的部分。
