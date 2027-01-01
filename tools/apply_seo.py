#!/usr/bin/env python3
"""One-shot/idempotent updater for the site's social metadata and structured data."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INDEX = ROOT / "index.html"
MARKER = "<!-- atelier:seo -->"

NEW_BLOCK = """<!-- atelier:seo -->
<meta name="description" content="Atelier-Official（异世界工坊）是 Kaesong-Nan 的 Minecraft 服务端工作室，专注服务端玩法系统、核心框架与技能特效。" />
<meta name="author" content="Atelier-Official" />
<meta name="theme-color" content="#0b0706" />
<link rel="canonical" href="https://atelier-official.github.io/" />
<meta property="og:site_name" content="Atelier-Official · 异世界工坊" />
<meta property="og:locale" content="zh_CN" />
<meta property="og:title" content="Atelier-Official · 异世界工坊" />
<meta property="og:description" content="把中二幻想，写成能跑的玩法系统。五域原创项目、工坊社区与工坊信条，尽在异世界工坊。" />
<meta property="og:type" content="website" />
<meta property="og:url" content="https://atelier-official.github.io/" />
<meta property="og:image" content="https://atelier-official.github.io/assets/og-cover.png" />
<meta property="og:image:type" content="image/png" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Atelier-Official · 异世界工坊：把中二幻想，写成能跑的玩法系统。" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="Atelier-Official · 异世界工坊" />
<meta name="twitter:description" content="把中二幻想，写成能跑的玩法系统。五域原创项目、工坊社区与工坊信条，尽在异世界工坊。" />
<meta name="twitter:image" content="https://atelier-official.github.io/assets/og-cover.png" />
<meta name="twitter:image:alt" content="Atelier-Official · 异世界工坊：把中二幻想，写成能跑的玩法系统。" />
<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Atelier-Official",
  "alternateName": ["异世界工坊", "Atelier Official · 异世界工坊"],
  "url": "https://atelier-official.github.io/",
  "description": "Atelier-Official（异世界工坊）是 Kaesong-Nan 的 Minecraft 服务端工作室，专注服务端玩法系统、核心框架与技能特效。",
  "logo": "https://atelier-official.github.io/assets/favicon.svg",
  "image": "https://atelier-official.github.io/assets/og-cover.png",
  "sameAs": [
    "https://github.com/Atelier-Official",
    "https://github.com/orgs/Atelier-Official/discussions",
    "https://github.com/Atelier-Official/Atelier-Official.github.io"
  ],
  "founder": {
    "@type": "Person",
    "name": "Kaesong-Nan",
    "url": "https://github.com/Kaesong-Nan"
  },
  "knowsAbout": ["Minecraft", "Paper", "Spigot", "RPG 技能系统", "服务端框架", "骨骼动画", "技能特效"]
}
</script>
"""


def main() -> None:
    html = INDEX.read_text(encoding="utf-8")
    if MARKER in html:
        print("SEO metadata already applied; nothing to do.")
        return

    start = html.index('<meta name="description"')
    end = html.index('<link rel="icon"')
    if not (0 <= start < end):
        raise SystemExit("unexpected head structure: cannot locate metadata block")

    html = html[:start] + NEW_BLOCK + html[end:]
    INDEX.write_text(html, encoding="utf-8", newline="\n")
    print(f"Updated {INDEX.relative_to(ROOT)}: social metadata + JSON-LD added.")


if __name__ == "__main__":
    main()
