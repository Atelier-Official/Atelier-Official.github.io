# Atelier-Official · 异世界工坊官网

Atelier-Official 组织的独立 GitHub Pages 首页。

- 线上地址：<https://atelier-official.github.io/>
- 组织主页：<https://github.com/Atelier-Official>
- 工坊社区：<https://github.com/orgs/Atelier-Official/discussions>

## 站点结构

| 文件 | 说明 |
| :--- | :--- |
| `index.html` | 单页官网：卷首、工坊卷宗、五域项目、工坊社区、工坊信条与邀约，内联全部样式与脚本 |
| `404.html` | 工坊风格的 404 页面 |
| `assets/favicon.svg` | 折扇徽记站点图标（SVG） |
| `assets/org-hero.svg` | 组织横幅备份 |
| `robots.txt` / `sitemap.xml` | 基础搜索引擎配置 |
| `.nojekyll` | 关闭 Jekyll 处理，原样发布静态文件 |

## 设计说明

- **视觉**：墨色 / 宣纸双主题（页首「墨色 / 宣纸」按钮或右上角按钮可切换并记住偏好），赤金折扇徽记、流金线条与朱砂印章。
- **交互**：五域项目标签页（支持方向键 / Home / End）、滚动显现、滚动章节高亮、徽记指针视差、余烬与柔光跟随（均遵循 `prefers-reduced-motion`）。
- **无依赖**：不引入任何前端框架、统计脚本或外部图片，唯一外部资源为可选字体，失败时自动回退到系统字体。
- **公开信息**：全站不展示公开邮箱，联系入口统一指向 GitHub Discussions 与 GitHub 组织。

## 更新方式

直接修改 `index.html` 并推送到 `main` 分支，GitHub Pages 会自动重新发布。
