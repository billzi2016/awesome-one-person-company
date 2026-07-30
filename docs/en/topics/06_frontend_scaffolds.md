# 06. Frontend Scaffolds

Frontend scaffolds determine what users see first and how quickly you can later change pages, add forms, build administration, and connect APIs. A one-person company should avoid repeatedly changing frontend stacks: once frameworks, component libraries, forms, tables, charts, and landing-page templates become mixed, AI-generated code becomes harder to review. Choose for long-term maintenance before considering ecosystem size and template count.

## 06.1 Application Frameworks and Build Foundations

A framework is not better merely because it is newer. SaaS frontends usually handle login state, forms, tables, routes, SEO, documentation, and admin pages. Prioritize familiarity, deployment, community material, and existing templates. AI can fill in code but cannot absorb the long-term cost of a poor framework choice.

- [Vite](https://vite.dev/): A modern frontend build tool for React, Vue, Svelte, and similar projects. It suits single-page applications, internal tools, and projects without complex server rendering. APIs, authentication, and deployment need separate design.

- [Next.js](https://nextjs.org/): A React full-stack framework for routes, server rendering, static generation, API routes, and deployment. It suits SaaS, content sites, dashboards, and SEO-sensitive products. Caching, server components, and deployment behavior require careful understanding.

- [Nuxt](https://nuxt.com/): A Vue full-stack framework for server rendering and static sites. It suits products mixing content and applications, including Vue administration and customer portals. Choose it for familiarity, not just attractive templates.

- [Astro](https://astro.build/): Suits content sites, documentation, marketing pages, and mostly static products. It can add React, Vue, or Svelte components on demand, but complex SaaS administration usually needs an API or another framework.

- [Remix](https://remix.run/): Suits applications centered on web standards, form submissions, data loading, and server rendering. Check deployment and ecosystem fit first.

- [SvelteKit](https://svelte.dev/docs/kit/introduction): A Svelte full-stack framework with concise frontend code for interactive pages, content applications, and small teams. It has fewer commercial SaaS starters and large-ecosystem resources than React.

- [TanStack Start](https://tanstack.com/start/latest): A React full-stack framework built around TanStack Router and related tools. It suits teams wanting control over routing, data loading, and server functions. Its ecosystem is still developing, so expect documentation and template changes.

## 06.2 UI Components and Design-System Foundations

Component libraries remove repeated work for buttons, dialogs, tables, menus, and form controls. They also shape visual style, accessibility, theming, and customization. Choose one system whose source or documentation you can maintain; do not mix three libraries in one admin application.

- [shadcn/ui](https://ui.shadcn.com/docs): Copies component source into your project rather than acting as a traditional component package. It suits deep customization with React, Tailwind CSS, and Radix UI concepts. You own updates and consistency after the code enters the repository.

- [Radix UI](https://www.radix-ui.com/): Unstyled, accessible React primitives for dialogs, dropdowns, tabs, and similar interactions. It requires Tailwind, CSS, or another design system for visual treatment.

- [Tailwind CSS](https://tailwindcss.com/): Atomic classes for rapidly building pages, components, and responsive layouts. Styles near components can make AI diffs easier to review, but class volume requires component and design-token discipline.

- [DaisyUI](https://daisyui.com/): Tailwind CSS components for buttons, cards, forms, and navigation. It suits teams that want Tailwind without writing every component, but its visual style should fit the product.

- [Mantine](https://mantine.dev/): React components for forms, dialogs, notifications, layouts, data display, and hooks. It suits dashboards and administration; accept its API and theme system rather than adding overlapping libraries.

- [Ant Design](https://ant.design/): A mature React enterprise component library for administration, tables, forms, and complex systems. Its strong visual language may require extra work for a highly distinctive interface.

- [Material UI](https://mui.com/): A broad React component library based on Material Design. It suits stable components, themes, and enterprise administration, but can make small projects heavy.

- [Chakra UI](https://www.chakra-ui.com/): React components and style props for quickly building application interfaces. Confirm that its styling approach fits your maintenance habits.

- [Headless UI](https://headlessui.com/): Unstyled accessible components for Tailwind projects. It gives visual control but has limited coverage; complex tables and business components need other solutions.

- [Flowbite](https://flowbite.com/): Tailwind CSS components and templates for marketing pages, basic admin pages, and common UI. Avoid leaving every page with a generic template appearance.

Commercial UI suites and templates may be compared by capability but are not linked: Tailwind UI, SaaS UI Pro, Tremor Blocks, Untitled UI, and Relume.

## 06.3 Admin Frontends and Dashboards

An admin is not a dashboard screenshot; it is tables, filters, forms, permissions, imports, exports, error feedback, and edge states. Templates save time but can make a product implement whatever the template happens to contain. Define business objects and workflows first.

- [react-admin](https://github.com/marmelab/react-admin): A React admin framework for REST or GraphQL APIs with lists, forms, permissions, filters, notifications, and data providers. It suits existing APIs and business CRUD, not general marketing pages.

- [vue-element-admin](https://github.com/PanJiaChen/vue-element-admin): A classic Vue admin template for permission routes, menus, layouts, and administration pages. Check Vue and dependency maintenance because its stack is older.

- [Vben Admin](https://github.com/vbenjs/vue-vben-admin): A Vue admin template for permissions, menus, tables, and forms. Confirm its stack version, component library, and structure are maintainable for you.

- [SoybeanAdmin](https://github.com/soybeanjs/soybean-admin): A Vue 3, Vite, and TypeScript admin foundation. Backend permissions, data APIs, and workflows remain your responsibility.

- [Ant Design Pro](https://github.com/ant-design/ant-design-pro): An enterprise React admin template for dashboards and internal tools. It organizes the frontend but does not handle tenants, roles, or backend permissions.

- [Tabler](https://tabler.io/): An open-source dashboard UI kit and template for Bootstrap-style administration and metrics pages. Choose it for the Bootstrap ecosystem, not only the screenshots.

- [AdminLTE](https://adminlte.io/): A classic admin template for traditional systems and internal tools. It has extensive history but a more traditional visual and technical style.

Commercial admin templates may be compared by capability but are not linked: Metronic, TailAdmin Pro, Flatlogic, and Creative Tim premium templates.

## 06.4 Forms, Validation, Tables, and Charts

Forms and tables are major sources of frontend complexity in SaaS: registration, settings, billing, filters, bulk actions, imports, and exports all depend on them. Use stable tools for form state, validation schemas, column definitions, and error feedback.

- [React Hook Form](https://react-hook-form.com/): React form state and validation for settings, registration, admin forms, and complex input. It combines well with Zod for shared data rules.

- [Formik](https://formik.org/): A React form library for state, validation, and submission. It is common in older projects; compare its API and performance with newer choices.

- [Zod](https://zod.dev/): TypeScript schema validation for forms, API inputs, environment variables, and configuration. It clarifies fields and types for AI coding but does not replace authorization.

- [Valibot](https://valibot.dev/): A lightweight TypeScript schema library for smaller bundles and composable validation. Check adapters for your form tools.

- [TanStack Form](https://tanstack.com/form/latest): Type-safe form state for complex and dynamic forms. Confirm that its developing ecosystem covers your needs.

- [TanStack Table](https://tanstack.com/table/latest): Headless tables with sorting, filtering, pagination, and custom rendering. It provides no default visual style, which suits teams controlling their own UI.

- [AG Grid Community](https://www.ag-grid.com/community/): A feature-rich data grid for many rows, editing, sorting, filtering, and enterprise administration. Review API and license boundaries; simple tables do not need this weight.

- [Recharts](https://recharts.org/): A React chart library for dashboards, trends, and straightforward visualization. Reassess performance and capability for complex interaction or large data.

- [Apache ECharts](https://echarts.apache.org/): A broad charting library for dashboards, maps, relation graphs, and complex visualization. Its power requires readable configuration and controlled complexity.

## 06.5 Landing Pages and Content Templates

Landing pages often launch before the admin. Templates provide heroes, features, pricing, FAQ, blogs, and documentation entry points, but differentiation comes from positioning, screenshots, cases, price, and conversion paths rather than recoloring a template.

- [AstroWind](https://github.com/onwidget/astrowind): An Astro and Tailwind open-source site template for SaaS sites, blogs, documentation entries, and marketing pages. Remove demo sections and replace generic content.

- [Astro themes](https://astro.build/themes/): An official directory of free and paid Astro themes for landing pages, blogs, portfolios, and documentation. Check license and maintenance status, not only screenshots.

- [Tailwind Landing Page Template](https://github.com/cruip/tailwind-landing-page-template): A Tailwind CSS, React, and Next.js template for product or campaign pages. Replace all generic copy and sample images before using it for SEO or credibility.

- [Astrolus](https://github.com/Tailus-UI/astrolus): An Astro and Tailwind open-source landing-page template for startups and SaaS. Adapt section order and copy instead of copying the demo.

- [Tailkits Astro](https://github.com/tailkits/tailkits-astro): An Astro and Tailwind foundation for lightweight, high-performance product pages. It is a site skeleton, not an application backend.

- [shadcn-dashboard-landing-template](https://github.com/shadcnstore/shadcn-dashboard-landing-template): Combines dashboard and landing-page references with React, Vite, Next.js, Tailwind CSS, and shadcn/ui. Remove promotional traces from public pages.

Commercial landing-page templates and generators may be compared by capability but are not linked: Framer templates, Webflow templates, Relume, Launch UI Pro, and Cruip paid templates.

## 06.6 Selection Order

Choose one main framework, one UI system, then add forms, tables, and charts. Templates can start an admin or landing page, but quickly adapt their structure to your business objects and conversion path. Avoid mixing multiple component, form, and table libraries; consistent frontend conventions make AI-generated code easier to review and maintain.
