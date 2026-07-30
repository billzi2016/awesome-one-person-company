# 20. Reusable Domain Engines, Mobile, Localization, and Marketplace Building

Many one-person company projects should not reinvent every wheel. Search, maps, chat, scheduling, chess, payments, marketplaces, multilingual support, mobile, CMS, file processing, permissions, and notifications all have mature components. The real question is which wheels can be used directly, which are only references, and which licenses or complexity will create costs later.

## 20.1 Search and Recommendations

[Meilisearch](https://github.com/meilisearch/meilisearch) suits site, document, product, and lightweight hybrid search. It is quick to start with and helps a one-person company make “search works” a reality early.

[Typesense](https://github.com/typesense/typesense) suits typo-tolerant, faceted, geo, vector, and semantic/hybrid search. It emphasizes developer experience and low operations overhead, making it useful for directories, products, content, tool collections, and local-data search.

[OpenSearch](https://github.com/opensearch-project/OpenSearch) suits heavier search, logging, analytics, and complex queries. It is powerful, but a one-person company must assess the operations cost carefully.

[Vespa](https://github.com/vespa-engine/vespa) suits search, recommendations, vector retrieval, and large-scale ranking. It fits complex products, not a small early site that is adopting it for its own sake.

Commercial search and vector platforms such as Algolia, Elastic Cloud, Pinecone, Weaviate Cloud, and Qdrant Cloud can be treated as capability references: they commonly provide hosted indexes, search APIs, vector retrieval, semantic search, ranking, analytics, and scaling. No commercial links are provided; an early project is usually safer with a simpler option such as Meilisearch or Typesense.

## 20.2 Maps, Geography, and Location Services

[OpenStreetMap](https://www.openstreetmap.org/about) is an entry point for open map data, its sources, and its contribution model. When using OSM data, check tile, geocoding, routing, and attribution requirements; do not treat a free map as an unlimited commercial API.

[Leaflet](https://github.com/Leaflet/Leaflet) suits lightweight Web map display, including points, regions, routes, and interactive maps. [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js) suits vector maps and more modern rendering.

[Nominatim](https://github.com/osm-search/Nominatim) suits place search and geocoding. [Valhalla](https://github.com/valhalla/valhalla) and [OSRM](https://github.com/Project-OSRM/osrm-backend) suit routing. [OpenRouteService](https://github.com/GIScience/openrouteservice) suits routes, isochrones, and geospatial services.

Commercial map platforms such as Google Maps Platform, Mapbox, HERE, TomTom, Esri, and Radar can be treated as capability references: they commonly provide map tiles, geocoding, routing, places, mobile SDKs, geofencing, and SLAs. No commercial links are provided; estimate API volume and caching strategy before building a map product.

## 20.3 Chat, Real-Time Collaboration, and Notifications

[Matrix](https://matrix.org/) is an open communications protocol for decentralized chat, rooms, identity, and federation. [Synapse](https://github.com/element-hq/synapse) is one Matrix homeserver implementation.

[Rocket.Chat](https://github.com/RocketChat/Rocket.Chat) is an open-source team chat platform for internal collaboration, communities, and customer communication. [Mattermost](https://github.com/mattermost/mattermost) suits team messaging, playbooks, collaboration, and developer workflows.

[LiveKit](https://github.com/livekit/livekit) suits real-time audio and video, meetings, voice rooms, and AI-agent voice scenarios. [Jitsi Meet](https://github.com/jitsi/jitsi-meet) suits open-source video meetings.

[Novu](https://github.com/novuhq/novu) is open-source notification infrastructure for coordinating email, in-app messages, SMS, push, and chat notifications. [ntfy](https://github.com/binwiederhier/ntfy) suits simple push notifications.

Slack, Discord, Twilio, Sendbird, Stream, Pusher, Ably, and Agora can be treated as capability references for chat, channels, presence, message history, audio/video, SMS, push, WebSockets, and extensions. No commercial links are provided; real-time systems increase complexity quickly, so first confirm that real-time behavior is truly needed.

## 20.4 Scheduling, Booking, and Calendars

[Cal.com](https://github.com/calcom/cal.com) is an open-source booking and scheduling platform for demos, consulting, service appointments, expert marketplaces, and customer onboarding.

[FullCalendar](https://github.com/fullcalendar/fullcalendar) suits Web calendar UI, including month, week, and day views, event dragging, and schedule display. [RRule.js](https://github.com/jakubroztocil/rrule) suits recurring-event rules.

[Nylas Node SDK](https://github.com/nylas/nylas-nodejs) can be a reference for email and calendar API integration, but check the rules and pricing of the specific commercial API. Calendar synchronization commonly fails on time zones, recurring events, cancellations, external invitations, and permissions.

Calendly, SavvyCal, Acuity Scheduling, Google Calendar API, Microsoft Graph Calendar, and Nylas can be treated as platform capability references for booking pages, calendar sync, reminders, meeting links, forms, payments, and team scheduling. No commercial links are provided.

## 20.5 Commerce, Subscriptions, and Marketplace Foundations

[Medusa](https://github.com/medusajs/medusa) is a customizable commerce platform for products, orders, carts, pricing, promotions, inventory, B2B/B2C, and marketplace-like scenarios. It removes substantial commerce plumbing, but you still need to understand payments, tax, fulfillment, and support.

[Saleor](https://github.com/saleor/saleor) is a GraphQL-first commerce platform for headless commerce, complex products, and multichannel sales. [Vendure](https://github.com/vendure-ecommerce/vendure) is a TypeScript commerce framework for projects that need plugins and backend control.

[Spree Commerce](https://github.com/spree/spree) is a Ruby commerce option useful for studying mature e-commerce modules. [Reaction Commerce](https://github.com/reactioncommerce/reaction) can be a historical headless-commerce reference; check maintenance status before using it.

Shopify, BigCommerce, Stripe Connect, Sharetribe, MarketplaceKit, and Mirakl can be treated as capability references for stores, payments, tax, orders, seller management, split payments, catalogs, inventory, fulfillment, and platform governance. No commercial links are provided; a marketplace is difficult because of supply and demand, trust, disputes, payments, and compliance, not because of its pages.

## 20.6 Games, Chess, and Reusable Rule Engines

[Lichess](https://github.com/lichess-org/lila) is an open-source online chess server covering live games, analysis, tournaments, tactics training, mobile, and localization. It is useful for studying how a large chess platform organizes rules, matching, analysis, and community.

[Stockfish](https://github.com/official-stockfish/Stockfish) is an open-source UCI chess engine for chess analysis, AI opponents, and move evaluation. Pay attention to GPLv3 obligations, especially source availability for distributed or modified versions.

[Leela Chess Zero](https://github.com/LeelaChessZero/lc0) covers neural-network chess engines and self-play evaluation. [python-chess](https://github.com/niklasf/python-chess) supports quick work with boards, legal moves, PGN, UCI, and engine interfaces.

[OpenSpiel](https://github.com/google-deepmind/open_spiel) suits game research and many game environments. [boardgame.io](https://github.com/boardgameio/boardgame.io) suits turn-based board-game state management, multiplayer synchronization, and rule organization.

Chess.com, the Lichess API, Board Game Arena, Tabletopia, and Steamworks can be treated as platform or commercial capability references for games, communities, distribution, multiplayer, achievements, rankings, and platform traffic. No commercial links are provided; consider rules copyright, asset copyright, anti-cheating, and community management before building a game product.

## 20.7 Mobile and Cross-Platform

[Flutter](https://flutter.dev/) is an open-source cross-platform UI framework for mobile, Web, desktop, and embedded applications from one codebase. It suits projects that want consistent UI and broad platform coverage.

[React Native](https://github.com/facebook/react-native) suits native applications built with React and has a mature ecosystem. [Expo](https://github.com/expo/expo) can reduce React Native development, build, update, and release costs.

[Ionic Framework](https://github.com/ionic-team/ionic-framework) suits cross-platform applications based on Web technologies. [Capacitor](https://github.com/ionic-team/capacitor) wraps a Web app as a mobile application and connects it to native capabilities.

[Tauri](https://github.com/tauri-apps/tauri) suits desktop applications using a Web frontend and Rust backend, with packages that are often smaller than Electron. [Electron](https://github.com/electron/electron) suits desktop applications and a mature ecosystem, but uses more resources.

Expo Application Services, Apple Developer Program, Google Play Console, Firebase App Distribution, RevenueCat, and App Store Connect can be treated as platform capability references for builds, testing, in-app purchases, subscriptions, distribution, crash reports, and app-store workflows. No commercial links are provided; mobile is not something to “just wrap.” Consider review, versions, notifications, payment rules, and device testing.

## 20.8 Localization, Multilingual Support, and Internationalization

[FormatJS](https://github.com/formatjs/formatjs) supports JavaScript/TypeScript internationalization, including ICU messages, dates, numbers, and plurals. [i18next](https://github.com/i18next/i18next) is a mature i18n framework for Web and multi-platform projects.

[Weblate](https://github.com/WeblateOrg/weblate) is an open-source translation-management platform for multiple translators, terminology, review, and continuous localization. [Tolgee](https://github.com/tolgee/tolgee-platform) is another open-source localization platform for in-product translation management and collaboration.

[Crowdin CLI](https://github.com/crowdin/crowdin-cli) and Lokalise CLI can connect translation workflows to CI/CD. Commercial platform names may be used as capability references, but no commercial links are provided.

Crowdin, Lokalise, Phrase, Transifex, POEditor, and Smartling can be treated as capability references for translation memory, glossaries, screenshot context, review, machine translation, branch synchronization, and team permissions. No commercial links are provided; at minimum, design copy keys, language files, and URL structure before localization.

## 20.9 CMS, Documentation, and Content Models

[Strapi](https://github.com/strapi/strapi) is an open-source headless CMS for content models, APIs, permissions, and editorial backends. [Directus](https://github.com/directus/directus) turns a database into an API and admin interface, useful when a data model already exists.

[Payload CMS](https://github.com/payloadcms/payload) is a TypeScript CMS for code-first content models and the Next.js ecosystem. [Keystone](https://github.com/keystonejs/keystone) suits GraphQL, admin interfaces, and content or business-data management.

[Sanity Studio](https://github.com/sanity-io/sanity) follows an open-source studio plus commercial content-platform model and suits structured content and editorial experience; check commercial terms when using hosted capabilities.

Contentful, Sanity, Storyblok, DatoCMS, Hygraph, and Prismic can be treated as capability references for hosted content APIs, editors, permissions, previews, media, publishing workflows, and localization. No commercial links are provided; if content is a core asset, confirm export and migration options.

## 20.10 Documents, PDFs, Images, and File Processing

[Pandoc](https://github.com/jgm/pandoc) suits document-format conversion. [LibreOffice](https://www.libreoffice.org/) supports document editing and batch conversion. [pdfcpu](https://github.com/pdfcpu/pdfcpu) suits PDF processing. [Stirling PDF](https://github.com/Stirling-Tools/Stirling-PDF) provides a self-hosted PDF tool collection.

[ImageMagick](https://github.com/ImageMagick/ImageMagick) suits image conversion and processing. [Sharp](https://github.com/lovell/sharp) suits Node.js image compression, cropping, and format conversion. [FFmpeg](https://github.com/FFmpeg/FFmpeg) suits video, audio, and media processing.

Cloudinary, Imgix, Mux, Transloadit, Adobe PDF Services, DocuSign, and Dropbox Sign can be treated as capability references for media, documents, and signing: they commonly provide image optimization, video transcoding, PDF APIs, signing workflows, storage, and CDNs. No commercial links are provided; user-upload security, copyright, and data retention need special attention.

## 20.11 Selection Order

When building a one-person company, first ask whether a module is a business differentiator. If it is not, prefer mature tools. Search, authentication, payments, email, storage, admin, booking, documentation, analytics, and support are rarely worth building from scratch. What is usually worth building is your data model, workflow, user experience, industry rules, or automation capability.

Evaluate components in this order:

- Does the license allow your use and distribution model?
- Is the project still maintained?
- Can the data be exported?
- Can it be self-hosted or migrated?
- Are there APIs and documentation?
- Does it fit the existing stack?
- Can you repair it when something breaks?
- Does the commercial platform have an affordable price and an exit path?

A good one-person company stack is neither entirely self-built nor entirely SaaS. It puts limited energy into the parts customers are willing to pay for.
