# 22. Open-Source Licenses and License Comparison

A license determines whether others can use your code and whether you can put someone else's code into your product. It is not just a line to add casually to a README. For a one-person company, the important questions include commercial use, closed-source distribution, network services, release of modifications, patent grants, trademarks, content copyright, and data sources.

This page is an engineering decision guide, not legal advice. Before commercial launch, an acquisition, fundraising, enterprise procurement, or high-risk distribution, have a professional review the situation.

## 22.1 Get the License Name Right First

Do not identify a license only as “MIT-like” or “GPL.” A license family can have different versions: `GPL-3.0-only` and `GPL-3.0-or-later` are not the same, and AGPL can affect SaaS differently from ordinary GPL. The [SPDX License List](https://spdx.org/licenses/) helps write license names accurately so tools, SBOMs, and audit materials can recognize them.

[Choose a License](https://choosealicense.com/) is useful for a first look at common differences: which licenses are permissive, which require modified versions to remain open, and which affect network services. Then return to the project's own `LICENSE` file and confirm what it actually says.

[Open Source Initiative Licenses](https://opensource.org/licenses) can be used to confirm whether a license is recognized by OSI as open source. Be careful: source-available means only that the source can be viewed; it does not necessarily mean open source or unrestricted commercial use.

## 22.2 Common Software Licenses at a Glance

| License | Type | Commercial use | Closed-source distribution | Main obligations | One-person company note |
|---|---|---:|---:|---|---|
| MIT | Permissive | Usually allowed | Usually allowed | Retain copyright and license notices | Simple and common; suitable for tools, templates, and libraries |
| BSD-2-Clause | Permissive | Usually allowed | Usually allowed | Retain notice and disclaimer | Similar to MIT, with more formal wording |
| BSD-3-Clause | Permissive | Usually allowed | Usually allowed | Retain notice; do not use the author's name for endorsement | Pay attention to the endorsement clause |
| Apache-2.0 | Permissive + patent grant | Usually allowed | Usually allowed | Retain NOTICE, license, and modification notices | Suitable when an explicit patent grant matters |
| ISC | Permissive | Usually allowed | Usually allowed | Retain copyright and license notices | Common in small libraries and the Node ecosystem |
| MPL-2.0 | File-level copyleft | Usually allowed | Usually allowed | Modified MPL files must be made available | Gentler than GPL; useful when file-level openness is desired |
| LGPL-2.1 / LGPL-3.0 | Weak copyleft | Usually allowed | Usually allowed | Modifications to the library must be open; linking has conditions | Using a library is often safer than modifying it, but check linking and distribution |
| GPL-2.0 / GPL-3.0 | Strong copyleft | Allowed | Overall derivative works generally cannot remain closed when distributed | Distributed derivative works must provide source under the same license | Do not casually embed it in a closed product |
| AGPL-3.0 | Network copyleft | Allowed | Network-service modifications can trigger source-offering obligations | Modified versions offered over a network must provide source | Pay particular attention when building SaaS |
| EPL-2.0 | Weak copyleft | Usually allowed | Usually allowed | Modified EPL code must be made available under its conditions | Common in Java/Eclipse ecosystems; check compatibility |
| CDDL | File-level copyleft | Usually allowed | Usually allowed | Modified CDDL files must be made available | Compatibility with GPL is a common point of dispute; do not mix casually |
| Unlicense / 0BSD | Public-domain-style / very permissive | Usually allowed | Usually allowed | Few conditions | Public-domain concepts are handled differently in some jurisdictions |

## 22.3 Source-Available and Commercially Restrictive Licenses

| License | Traditional open source? | Common restrictions | One-person company note |
|---|---:|---|---|
| SSPL | Usually not treated as OSI open source | Providing a hosted service may require opening related service source | Do not treat it like ordinary GPL; SaaS risk is high |
| BUSL / BSL | Not traditional open source | Production or commercial use may be restricted for a period before a license change | Check the change date, conversion license, and additional permissions |
| Elastic License | Not traditional open source | May restrict hosting, commercial use, or competing products | Check the exact version and restrictions before use |
| Commons Clause | Not an independent open-source license | Adds commercial-sale restrictions to an open-source license | Do not look only at the underlying license name |
| PolyForm family | Source-available | Restrictions on commercial, competitive, or production use vary by license | Every variant differs; read the full terms |

[Business Source License](https://mariadb.com/bsl-faq-adopting/) is often used for a “source available first, open later” commercial strategy. It is not open source that can automatically be used commercially. If a commercial product encounters BSL/BUSL, SSPL, Elastic License, or Commons Clause, stop and read the terms.

## 22.4 Licenses for Content, Documents, Images, and Data

A software license does not automatically cover documents, images, data, fonts, or brand assets. An Awesome list usually links to resources; that is very different from copying full text, screenshots, or data tables.

| License | Common objects | Commercial use | Main obligations | Note |
|---|---|---:|---|---|
| CC0 | Content / data | Usually allowed | Waives or does not assert certain rights | Trademarks, privacy, and database rights may still matter |
| CC BY 4.0 | Content / images / materials | Usually allowed | Attribution | Preserve the required attribution format |
| CC BY-SA 4.0 | Content / images / materials | Usually allowed | Attribution and share alike | Derivative content may need the same license |
| CC BY-NC | Content / images / materials | Commercial use restricted | Attribution; non-commercial use only | Do not assume it can be used in a one-person company's product |
| CC BY-ND | Content / images / materials | Usually allowed as-is | Attribution; no derivatives | Translation, cropping, and rewriting may be problematic |
| ODbL | Databases | Usually allowed | Attribution and sharing derivative databases | Pay special attention for map and data projects |

[Creative Commons Licenses](https://creativecommons.org/share-your-work/cclicenses/) is useful for understanding content licenses. [Open Data Commons](https://opendatacommons.org/licenses/) is useful for database licenses. Do not treat “visible online” as “safe to copy into the repository.”

## 22.5 Dependency-Use Risks

Before using a library, at least check:

- Whether the root contains a `LICENSE`.
- Whether the license in package metadata matches the repository.
- Whether there are multiple license files.
- Whether it includes third-party code, fonts, models, images, or data.
- Whether it uses GPL, AGPL, LGPL, MPL, or another copyleft license.
- Whether it is source-available rather than open source.
- Whether it mentions patents, trademarks, data rights, or export controls.
- Whether it is still maintained.

[ScanCode Toolkit](https://github.com/nexB/scancode-toolkit) can scan licenses and copyrights. [Licensee](https://github.com/licensee/licensee) can detect repository licenses. [FOSSA CLI](https://github.com/fossas/fossa-cli) is another reference for license and dependency auditing.

## 22.6 Choosing a License for Your Own Project

For an open-source tool, template, or example whose users should be able to reuse it easily, MIT or Apache-2.0 is often straightforward. Apache-2.0 includes a clearer patent grant and NOTICE handling, which can be useful in enterprise settings.

If you want distributed modifications to remain open, consider GPL. If you want modified versions offered as network services to provide source as well, consider AGPL. AGPL is strong for SaaS, but it can deter some commercial users.

If you want modifications to individual files to remain open while allowing combination with closed-source code, MPL-2.0 is a middle option.

For documents, tutorials, images, and other materials, do not automatically use MIT; consider content licenses such as CC BY, CC BY-SA, or CC0.

For core source code of a commercial product that you do not want to truly open, a source-available approach may be appropriate, but do not call it open source.

## 22.7 A One-Person Company's License Checklist

Every project should at least have:

- A root-level `LICENSE`.
- A clear license statement in the README.
- Source notes for third-party resources.
- License records for images, fonts, data, and long-form text.
- An SBOM or dependency list.
- The source and license recorded for copied code snippets.
- The use and distribution method recorded for GPL, AGPL, LGPL, and MPL dependencies.
- Terms of service and an exit path recorded for commercial platform SDKs.

A license is not decoration to add at the end. It affects whether customers can accept your code, whether you can distribute it closed-source, whether you can publish it, whether enterprises can procure it, and whether it can later be transferred or financed.
