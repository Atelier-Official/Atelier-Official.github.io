# Atelier-Official · 异世界工坊官网

[![Site checks](https://github.com/Atelier-Official/Atelier-Official.github.io/actions/workflows/site-checks.yml/badge.svg?branch=main)](https://github.com/Atelier-Official/Atelier-Official.github.io/actions/workflows/site-checks.yml)

Atelier-Official 组织的独立 GitHub Pages 首页。

- 线上地址：<https://atelier-official.github.io/>
- 组织主页：<https://github.com/Atelier-Official>
- 工坊社区：<https://github.com/orgs/Atelier-Official/discussions>

## 站点结构

| 文件 | 说明 |
| :--- | :--- |
| `index.html` | 单页官网：卷首、工坊卷宗、五域项目、工坊社区、工坊日志、常见问题、工坊信条与邀约；内联样式与脚本，含完整 SEO / Open Graph / Twitter Card / Organization JSON-LD |
| `404.html` | 工坊风格的 404 页面 |
| `assets/favicon.svg` | A 徽章站点图标（SVG，内嵌 PNG） |
| `assets/emblem-medallion.png` | 卷首 A 徽章铭牌（640×640 圆形 PNG，供首页徽记 SVG 引用） |
| `assets/org-hero.svg` | 组织横幅备份（A 徽章版） |
| `assets/og-cover.svg` | 1200×630 社交分享封面源文件 |
| `assets/og-cover.png` | 由工作流从 SVG 渲染出的分享封面（1200×630 PNG） |
| `assets/qq-group.png` | 工坊 QQ 群品牌化二维码（群号 1140561126） |
| `tools/render-og.sh` | 本地渲染分享封面的脚本（`rsvg-convert` + 思源黑体） |
| `tools/check_site.py` | 站点健康检查：必需文件、OG 尺寸、公开联系方式、SEO 字段、JSON-LD、日志/FAQ 区块、本地链接锚点、favicon、404 页面约定、robots/sitemap 与外部链接 |
| `.htmlvalidate.json` | HTML 格式校验配置（`html-validate`，关闭纯风格规则 `void-style`） |
| `.markdownlint.json` | Markdown 格式校验配置（关闭行长度规则 `MD013`） |
| `lighthouserc.json` | Lighthouse CI 配置：线上站点性能 / 无障碍 / 最佳实践 / SEO 断言与报告输出 |
| `.github/workflows/render-og.yml` | 当 `og-cover.svg` 变化时自动渲染并提交 `og-cover.png` |
| `.github/workflows/site-checks.yml` | 推送、PR、每周定时与手动触发的站点质量检查（资源与链接、HTML/Markdown 格式、定时 Lighthouse） |
| `robots.txt` / `sitemap.xml` | 基础搜索引擎配置 |
| `.nojekyll` | 关闭 Jekyll 处理，原样发布静态文件 |
| `LICENSE` | MIT 许可证 |

## 设计说明

- **视觉**：墨色 / 宣纸双主题（页首「墨色 / 宣纸」按钮或右上角按钮可切换并记住偏好），A 徽章铭牌、流金线条与朱砂印章。
- **交互**：五域项目标签页（支持方向键 / Home / End）、工坊日志时间线、原生 `<details>` FAQ 手风琴、滚动显现、滚动章节高亮、徽记指针视差、余烬与柔光跟随（均遵循 `prefers-reduced-motion`）。
- **无依赖**：不引入任何前端框架、统计脚本或外部图片，唯一外部资源为可选字体，失败时自动回退到系统字体。
- **公开信息**：全站不展示公开邮箱，联系入口为 GitHub Discussions、QQ 群与 GitHub 组织。

## 更新与校验

- 直接修改 `index.html` 并推送到 `main`，GitHub Pages 会自动重新发布。
- 修改分享封面源文件 `assets/og-cover.svg` 后，工作流会自动生成并提交 `assets/og-cover.png`；本地等效命令为 `bash tools/render-og.sh`。
- 本地校验：`python tools/check_site.py`；仅做离线校验时加 `--no-external`。
- 本地格式校验：`npx --yes html-validate@11.29.0 index.html 404.html` 与 `npx --yes markdownlint-cli2@0.25.0 "**/*.md"`。
- GitHub Actions 中的 `Site checks` 会在推送、PR 与手动触发时运行站点检查（含外部链接、favicon、404 与格式校验）；每周一 03:17 UTC 额外运行 Lighthouse CI 审核线上站点（性能 ≥ 90、无障碍 ≥ 95、最佳实践 ≥ 90、SEO ≥ 95），报告作为构建产物保留 14 天。也可在 Actions 页面手动运行 `Site checks` 触发完整检查。

## 许可

站点源码与文档以 [MIT License](LICENSE) 发布；`Atelier-Official` 名称、A 徽章与品牌视觉不随代码许可授予商标权。
