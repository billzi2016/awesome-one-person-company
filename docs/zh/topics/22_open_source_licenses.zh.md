# 22. 开源协议与许可证对照

许可证决定别人能不能用你的代码，也决定你能不能把别人的代码放进自己的产品。它不是 README 里随便写的一行字。对一人公司来说，最重要的是商业使用、闭源分发、网络服务、修改发布、专利授权、商标、内容版权和数据来源。

本页是工程判断入口，不是法律意见。正式商用、并购、融资、企业采购或高风险分发前，应让专业人士检查。

## 22.1 先把许可证名字看准

许可证不能只看一句“MIT like”或者“GPL”。同一个家族里也有不同版本，`GPL-3.0-only` 和 `GPL-3.0-or-later` 不是一回事，`AGPL` 和普通 `GPL` 对 SaaS 的影响也不一样。[SPDX License List](https://spdx.org/licenses/) 的作用就是把这些名字写准，方便工具、SBOM 和审计材料识别。

[Choose a License](https://choosealicense.com/) 适合先看常见许可证的大概差异：哪些比较宽松，哪些要求修改后继续开源，哪些会影响网络服务。看完之后再回到项目自己的 `LICENSE` 文件，确认它到底写了什么。

[Open Source Initiative Licenses](https://opensource.org/licenses) 可以用来确认某个许可证是否被 OSI 承认为开源。这里要特别小心：source-available 只是“能看到源码”，不等于真正开源，也不等于可以随便商用。

## 22.2 常见软件许可证对照

| 许可证 | 类型 | 商业使用 | 闭源分发 | 主要义务 | 一人公司注意点 |
|---|---|---:|---:|---|---|
| MIT | 宽松 | 通常允许 | 通常允许 | 保留版权和许可证声明 | 简单、常见，适合工具、模板和库 |
| BSD-2-Clause | 宽松 | 通常允许 | 通常允许 | 保留版权和免责声明 | 和 MIT 类似，条款更正式一点 |
| BSD-3-Clause | 宽松 | 通常允许 | 通常允许 | 保留声明，不得用作者名背书 | 注意 endorsement 条款 |
| Apache-2.0 | 宽松 + 专利授权 | 通常允许 | 通常允许 | 保留 NOTICE、许可证、修改说明 | 适合需要明确专利授权的项目 |
| ISC | 宽松 | 通常允许 | 通常允许 | 保留版权和许可证声明 | 常见于小型库和 Node 生态 |
| MPL-2.0 | 文件级 copyleft | 通常允许 | 通常允许 | 修改 MPL 文件需开源 | 比 GPL 温和，适合想保留文件级开放的库 |
| LGPL-2.1 / LGPL-3.0 | 弱 copyleft | 通常允许 | 通常允许 | 修改库本身要开放，链接有要求 | 用库通常比改库安全，但要看链接和分发方式 |
| GPL-2.0 / GPL-3.0 | 强 copyleft | 允许 | 分发时通常不能闭源整体派生作品 | 分发派生作品需同许可证开放源码 | 不适合随便嵌进闭源产品 |
| AGPL-3.0 | 网络 copyleft | 允许 | 网络服务修改也触发源码提供义务 | 通过网络提供修改版服务也要开放源码 | 做 SaaS 时要特别小心 |
| EPL-2.0 | 弱 copyleft | 通常允许 | 通常允许 | 修改 EPL 代码需按条件开放 | Java/Eclipse 生态常见，兼容性要查 |
| CDDL | 文件级 copyleft | 通常允许 | 通常允许 | 修改 CDDL 文件需开放 | 和 GPL 兼容性常见争议，别混用 |
| Unlicense / 0BSD | 公共领域/极宽松 | 通常允许 | 通常允许 | 条件很少 | 某些地区公共领域概念处理不同 |

## 22.3 Source-available 和商业限制协议

| 协议 | 是否传统开源 | 常见限制 | 一人公司注意点 |
|---|---:|---|---|
| SSPL | 通常不按 OSI 开源处理 | 提供托管服务时可能要求开放服务相关源码 | 不要当普通 GPL 使用；SaaS 风险高 |
| BUSL / BSL | 不是传统开源 | 一段时间内限制生产或商业使用，之后转换许可证 | 看 change date、转换许可证和额外使用授权 |
| Elastic License | 不是传统开源 | 限制托管、商业使用或产品竞争 | 用前看具体版本和限制 |
| Commons Clause | 不是独立开源许可证 | 在开源许可证上增加商业销售限制 | 不能只看原许可证名 |
| PolyForm 系列 | source-available | 按具体条款限制商业、竞争或生产使用 | 每个变体差异大，必须逐条读 |

[Business Source License](https://mariadb.com/bsl-faq-adopting/) 常见于“先源可用、后开放”的商业策略。它不是“随便商用的开源”。如果你做商业产品，看到 BSL/BUSL、SSPL、Elastic License、Commons Clause，要先停下来读条款。

## 22.4 内容、文档、图片和数据许可证

代码许可证不能自动覆盖文档、图片、数据、字体和品牌素材。Awesome list 经常只收录链接，这和复制全文、复制截图、搬运数据表完全不同。

| 许可证 | 常见对象 | 可商用 | 主要义务 | 注意点 |
|---|---|---:|---|---|
| CC0 | 内容/数据 | 通常可以 | 放弃或不主张部分权利 | 仍要注意商标、隐私、数据库权利 |
| CC BY 4.0 | 内容/图片/资料 | 通常可以 | 署名 | 署名格式要保留 |
| CC BY-SA 4.0 | 内容/图片/资料 | 通常可以 | 署名，相同方式共享 | 派生内容可能要同许可证 |
| CC BY-NC | 内容/图片/资料 | 商业使用受限 | 署名，非商业 | 一人公司产品不要默认能用 |
| CC BY-ND | 内容/图片/资料 | 通常可以原样使用 | 署名，不允许改作 | 翻译、裁剪、改写可能有问题 |
| ODbL | 数据库 | 通常可以 | 署名，共享派生数据库 | 地图和数据项目要特别注意 |

[Creative Commons Licenses](https://creativecommons.org/share-your-work/cclicenses/) 适合理解内容许可证。[Open Data Commons](https://opendatacommons.org/licenses/) 适合查数据库许可证。不要把“网上能看到”当成“能复制进仓库”。

## 22.5 依赖使用风险

使用一个库前，至少看：

- 根目录有没有 LICENSE。
- package metadata 里的 license 是否和仓库一致。
- 是否有多个许可证文件。
- 是否包含第三方代码、字体、模型、图片或数据。
- 是否是 GPL/AGPL/LGPL/MPL 等 copyleft。
- 是否是 source-available 而不是 open source。
- 是否有 patent、trademark、data rights 或 export control 提示。
- 是否已经不维护。

[ScanCode Toolkit](https://github.com/nexB/scancode-toolkit) 可以扫描许可证和版权。[Licensee](https://github.com/licensee/licensee) 可以检测仓库许可证。[FOSSA CLI](https://github.com/fossas/fossa-cli) 可作为许可证和依赖审计工具参考。

## 22.6 发布自己项目怎么选

如果只是开源工具、模板、示例代码，希望别人方便使用，MIT 或 Apache-2.0 通常简单。Apache-2.0 多了明确专利授权和 NOTICE 处理，更适合企业环境。

如果你希望别人分发修改版时也开源，可以考虑 GPL。 如果你希望别人把修改版作为网络服务提供时也开放源码，可以考虑 AGPL。AGPL 对 SaaS 很强，但也会吓退一部分商业用户。

如果你想让单个文件的修改保持开放，但允许和闭源代码组合，MPL-2.0 是一个中间选择。

如果是文档、教程、图片、资料，不要直接套 MIT；可以考虑 CC BY、CC BY-SA、CC0 等内容许可证。

如果是商业产品的核心源码，不想真正开源，只想开放查看，可以考虑 source-available 方案，但不要把它叫 open source。

## 22.7 一人公司的许可证清单

每个项目至少要有：

- 根目录 `LICENSE`。
- README 里写清楚许可证。
- 第三方资源来源说明。
- 图片、字体、数据和长文本的许可证记录。
- SBOM 或依赖清单。
- 如果复制代码片段，记录来源和许可证。
- 如果使用 GPL/AGPL/LGPL/MPL，记录使用方式和分发方式。
- 如果使用商业平台 SDK，记录服务条款和退出路径。

许可证不是最后补的装饰。它决定你的代码能不能被客户接受、能不能闭源分发、能不能上架、能不能被企业采购，以及以后能不能顺利转让或融资。
