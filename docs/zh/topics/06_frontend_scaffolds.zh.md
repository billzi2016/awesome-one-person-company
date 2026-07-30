# 06. 前端脚手架

前端脚手架决定用户第一眼看到什么，也决定你后面改页面、加表单、做后台和接 API 的速度。一人公司不适合在前端栈上来回换：框架、组件库、表单、表格、图表和落地页模板一旦混乱，AI 生成代码会更难审查。选前端工具时，先看自己能否长期维护，再看生态和模板数量。

## 06.1 应用框架和构建起点

框架不是越新越好。SaaS 前端通常要处理登录状态、表单、表格、路由、SEO、文档和后台页面。一个人做项目时，选框架要优先考虑熟悉度、部署路径、社区资料和现成模板。AI 可以补代码，但不能替你承受错误框架选择带来的长期维护成本。

- [Vite](https://vite.dev/)：Vite 是现代前端构建工具，适合快速启动 React、Vue、Svelte 等前端项目。它适合单页应用、内部工具和不需要复杂服务端渲染的项目。使用 Vite 时，后端 API、认证和部署要另行设计。

- [Next.js](https://nextjs.org/)：Next.js 适合 React 全栈应用，能处理路由、服务端渲染、静态生成、API 路由和部署。它适合 SaaS、内容站、仪表盘和需要 SEO 的产品。缺点是框架能力多，缓存、服务端组件和部署行为需要认真理解。

- [Nuxt](https://nuxt.com/)：Nuxt 是 Vue 方向的全栈框架，适合喜欢 Vue 生态并需要服务端渲染或静态站点的项目。它适合内容和应用混合的产品，也适合用 Vue 做后台和客户门户。采用前要确认团队或自己是否更熟悉 Vue，而不是因为模板好看就选。

- [Astro](https://astro.build/)：Astro 适合内容站、文档、营销页和以静态页面为主的产品。它可以按需引入 React、Vue 或 Svelte 组件，页面默认很轻。它不适合把复杂 SaaS 后台全部塞进去，应用部分通常要配合 API 或其他前端框架。

- [Remix](https://remix.run/)：Remix 适合重视 Web 标准、表单提交、数据加载和服务端渲染的应用。它适合业务表单较多、页面和后端边界清晰的产品。选择它时要看部署环境和生态是否符合自己的长期维护习惯。

- [SvelteKit](https://svelte.dev/docs/kit/introduction)：SvelteKit 适合用 Svelte 构建全栈 Web 应用，代码通常比较轻。它适合交互页面、内容应用和小团队快速迭代。限制是商业 SaaS starter 和大型生态资料相对 React 少。

- [TanStack Start](https://tanstack.com/start/latest)：TanStack Start 是基于 TanStack Router 等工具的 React 全栈框架。它适合已经喜欢 TanStack 生态、希望明确掌控路由、数据加载和服务端函数的人。它的生态还在发展中，早期采用要接受文档和模板变化。

## 06.2 UI 组件和设计系统起点

组件库能省掉按钮、弹窗、表格、菜单和表单控件的重复工作。问题是组件库一旦选定，页面风格、可访问性、主题和定制方式都会跟着它走。一个人项目最好选一个自己能读懂源码或文档的方案，不要把三个组件库混在同一个后台里。

- [shadcn/ui](https://ui.shadcn.com/docs)：shadcn/ui 不是传统组件库，而是把组件源码复制进你的项目。它适合想拥有组件代码、需要深度定制、并且使用 React、Tailwind CSS 和 Radix UI 思路的人。好处是可控，限制是组件进入仓库后，更新和一致性就要自己维护。

- [Radix UI](https://www.radix-ui.com/)：Radix UI 提供无样式、可访问性较好的 React 组件 primitives。它适合想自己设计视觉风格、但不想从零处理弹窗、下拉、标签页等交互细节的项目。它不提供完整视觉主题，需要配合 Tailwind、CSS 或自己的设计系统。

- [Tailwind CSS](https://tailwindcss.com/)：Tailwind CSS 用原子类组织样式，适合快速搭页面、组件和响应式布局。它适合 AI 编码，因为样式直接写在组件附近，diff 比较容易看。缺点是类名多，团队或长期维护时要约束组件抽象和设计 token。

- [DaisyUI](https://daisyui.com/)：DaisyUI 是 Tailwind CSS 的组件库，提供按钮、卡片、表单、导航等常用样式。它适合想用 Tailwind 但不想从零写所有组件的人。它有明确视觉风格，采用前要看是否符合产品定位。

- [Mantine](https://mantine.dev/)：Mantine 是 React 组件库，覆盖表单、弹窗、通知、布局、数据展示和 hooks。它适合快速做后台、仪表盘和管理页面。采用时要接受它的组件 API 和主题体系，不要再混太多同类组件库。

- [Ant Design](https://ant.design/)：Ant Design 是成熟的 React 企业级组件库，适合后台、表格、表单和复杂管理系统。它适合需要大量现成业务组件的项目。它的视觉风格比较强，想做高度差异化界面时需要额外设计工作。

- [Material UI](https://mui.com/)：Material UI 是 React 生态常用组件库，围绕 Material Design 提供丰富组件。它适合需要稳定组件、主题系统和企业后台的项目。它功能多，也容易让小项目变得笨重。

- [Chakra UI](https://www.chakra-ui.com/)：Chakra UI 提供 React 组件和样式 props，适合快速搭应用 UI。它适合中小型后台和产品界面。采用前要确认它的样式方式是否符合团队习惯。

- [Headless UI](https://headlessui.com/)：Headless UI 提供无样式的可访问组件，适合 Tailwind CSS 项目。它适合自己控制视觉，但希望交互基础正确的人。它组件范围有限，复杂数据表格和业务组件仍要另找方案。

- [Flowbite](https://flowbite.com/)：Flowbite 提供基于 Tailwind CSS 的组件和模板。它适合快速搭营销页、后台基础页面和常见 UI。使用时要注意模板风格是否过于通用，避免所有页面看起来像默认模板。

商业 UI 套件和模板可作为对照，但不提供商业链接。Tailwind UI 偏 Tailwind CSS 官方风格组件和页面模板；SaaS UI Pro 偏 React SaaS 应用界面；Tremor Blocks 偏数据应用和 dashboard 区块；Untitled UI 偏设计系统、Figma 和组件资产；Relume 偏网站结构、wireframe 和营销页生成。

## 06.3 后台前端和仪表盘

后台不是漂亮仪表盘截图，而是表格、筛选、表单、权限、导入导出、错误反馈和大量边界状态。用后台模板能省时间，但也容易把产品变成“模板里有什么就做什么”。一人项目应先明确业务对象和操作流程，再选择后台框架。

- [react-admin](https://github.com/marmelab/react-admin)：react-admin 是 React 单页后台框架，可以连接 REST 或 GraphQL API，并提供列表、表单、权限、过滤、通知和数据 provider。它适合已有 API、需要快速搭管理后台的项目。它不是通用营销页面模板，价值主要在业务后台 CRUD 和数据操作。

- [vue-element-admin](https://github.com/PanJiaChen/vue-element-admin)：vue-element-admin 是经典 Vue 后台前端模板，适合学习权限路由、菜单、布局和后台页面组织。它适合已有后端、需要 Vue 管理端起点的项目。技术栈较老时要注意 Vue 版本和依赖维护。

- [Vben Admin](https://github.com/vbenjs/vue-vben-admin)：Vben Admin 是 Vue 方向的后台模板，适合权限、菜单、表格和表单较多的管理端。它适合需要现代 Vue 后台体验的人。采用前要确认技术栈版本、组件库和项目结构是否符合自己维护能力。

- [SoybeanAdmin](https://github.com/soybeanjs/soybean-admin)：SoybeanAdmin 使用 Vue 3、Vite 和 TypeScript，适合快速搭建管理后台。它适合想要较新 Vue 技术栈和完整后台结构的项目。后端权限、数据接口和业务流程仍要自己设计。

- [Ant Design Pro](https://github.com/ant-design/ant-design-pro)：Ant Design Pro 是 React 方向的企业级后台前端模板。它适合仪表盘、管理系统和需要统一设计语言的内部工具。它不会替你处理租户、角色和后端权限，只解决前端后台组织。

- [Tabler](https://tabler.io/)：Tabler 提供开源 dashboard UI kit 和模板。它适合需要 Bootstrap 风格后台、指标页和管理界面的项目。采用时要看清自己是否要 Bootstrap 生态，而不是只看页面截图。

- [AdminLTE](https://adminlte.io/)：AdminLTE 是经典后台模板，适合传统管理系统和快速内部工具。它历史长、资料多，但视觉和技术风格也更传统。新项目采用前要确认是否符合当前前端栈。

商业后台模板可作为对照，但不提供商业链接。Metronic 偏企业后台和大量页面模板；TailAdmin Pro 偏 Tailwind 后台界面；Flatlogic 偏多技术栈后台和应用模板；Creative Tim premium templates 偏 Bootstrap、React、Vue 等视觉模板。

## 06.4 表单、校验、表格和图表

SaaS 前端里最容易堆复杂度的是表单和表格。用户注册、设置、账单、筛选、批量操作、导入导出都离不开它们。AI 很容易生成能显示但很难维护的表单代码；所以表单状态、校验 schema、表格列定义和错误反馈最好用稳定工具统一下来。

- [React Hook Form](https://react-hook-form.com/)：React Hook Form 用来管理 React 表单状态和校验。它适合设置页、注册流程、后台表单和复杂输入。和 Zod 等 schema 工具配合时，前后端数据规则更容易保持一致。

- [Formik](https://formik.org/)：Formik 是 React 表单库，适合传统表单状态、验证和提交流程。它资料多，老项目里常见。新项目采用前可以和 React Hook Form 比较一下性能、API 和团队熟悉度。

- [Zod](https://zod.dev/)：Zod 是 TypeScript schema 校验库，适合定义表单、接口输入、环境变量和配置数据。它适合 AI 编码，因为 schema 能清楚告诉模型字段和类型。它不能替代业务权限，只负责数据形状和基础约束。

- [Valibot](https://valibot.dev/)：Valibot 是轻量 schema 校验库，适合 TypeScript 项目。它适合在意 bundle 体积或希望用组合式 API 管理校验的人。采用前要看生态适配器是否覆盖自己的表单工具。

- [TanStack Form](https://tanstack.com/form/latest)：TanStack Form 用来处理类型安全表单状态。它适合复杂表单、动态字段和希望更强类型推导的项目。生态相对还在发展，采用前要确认文档和示例能覆盖自己的需求。

- [TanStack Table](https://tanstack.com/table/latest)：TanStack Table 是 headless 表格工具，适合复杂表格、排序、筛选、分页和自定义渲染。它不提供默认视觉样式，适合自己控制 UI 的项目。业务后台里用它能避免手写一堆难维护表格状态。

- [AG Grid Community](https://www.ag-grid.com/community/)：AG Grid Community 提供功能丰富的数据表格，适合大量行列、编辑、排序、过滤和企业后台。它功能强，但 API 和许可证边界要看清。只需要简单表格时不必上这么重的工具。

- [Recharts](https://recharts.org/)：Recharts 是 React 图表库，适合仪表盘、趋势图和简单数据可视化。它适合业务后台里的折线图、柱状图和饼图。复杂交互或大规模数据可视化需要再评估性能和能力。

- [Apache ECharts](https://echarts.apache.org/)：ECharts 是功能丰富的图表库，适合仪表盘、地图、关系图和复杂可视化。它适合需要更多图表类型和配置能力的项目。配置项很强，也意味着要控制复杂度，避免图表代码不可读。

## 06.5 落地页和内容页面模板

一人公司需要把产品讲清楚，落地页经常比后台更早上线。模板能帮你快速做 hero、功能、价格、FAQ、博客和文档入口。问题是模板很容易变成同质化页面；真正要改的是产品定位、截图、案例、价格和转化路径，不是只换颜色。

- [AstroWind](https://github.com/onwidget/astrowind)：AstroWind 是 Astro 和 Tailwind CSS 的开源网站模板，适合 SaaS 官网、博客、文档入口和营销页。它适合内容和 SEO 比较重要的项目。采用时要删掉不需要的演示区块，避免页面像模板展示站。

- [Astro themes](https://astro.build/themes/)：Astro 官方主题目录收录不同类型的免费和付费主题。它适合找落地页、博客、作品集和文档站起点。选择主题时要先看许可证和维护状态，不要只看截图。

- [Tailwind Landing Page Template](https://github.com/cruip/tailwind-landing-page-template)：这个模板使用 Tailwind CSS、React 和 Next.js，适合快速搭产品首页或活动页。它适合验证定位、收集早期用户和展示产品价值。使用时要替换所有通用文案和示例图，否则 SEO 和可信度都会很弱。

- [Astrolus](https://github.com/Tailus-UI/astrolus)：Astrolus 是 Astro 和 Tailwind CSS 的开源落地页模板，适合 startup 或 SaaS 官网。它提供常见页面区块，适合快速组织产品介绍。采用时要注意区块顺序和文案不能照搬模板。

- [Tailkits Astro](https://github.com/tailkits/tailkits-astro)：Tailkits Astro 是 Astro 和 Tailwind 的开源起点，适合轻量、高性能落地页。它适合需要简单产品页而不是完整应用前端的项目。它提供的是网站骨架，业务页面和后台仍要另建。

- [shadcn-dashboard-landing-template](https://github.com/shadcnstore/shadcn-dashboard-landing-template)：这个模板把 dashboard 和 landing page 放在一起，使用 React、Vite、Next.js、Tailwind CSS 和 shadcn/ui。它适合想同时有后台界面和产品首页参考的人。采用时要注意项目来源带有商业模板生态，公开页面不要保留任何推广痕迹。

商业落地页模板和生成器可作为对照，但不提供商业链接。Framer templates 偏可视化网站和快速发布；Webflow templates 偏无代码营销站和 CMS；Relume 偏站点地图、wireframe 和文案结构；Launch UI Pro 偏 React/Next.js 落地页组件；Cruip paid templates 偏 SaaS 和 startup 官网模板。

## 06.6 选择顺序

先选一个主框架，再选一个 UI 体系，然后补表单、表格和图表。后台和落地页可以用模板起步，但要尽快把模板结构改成自己的业务对象和转化路径。不要同时混用多个组件库、多个表单库和多个表格方案；AI 写代码时，前端规范越统一，后续越容易审查和维护。
