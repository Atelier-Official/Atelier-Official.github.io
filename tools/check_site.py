#!/usr/bin/env python3
"""Static health checks for the Atelier-Official GitHub Pages site.

Runs with the Python standard library only. By default it also checks external
links; pass --no-external for an offline-only run.
"""
from __future__ import annotations

import argparse
import json
import sys
import time
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urldefrag, urljoin, urlsplit
from urllib.request import Request, urlopen

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://atelier-official.github.io/"
FORBIDDEN = ("cdpixel", "gmail.com", "mailto:")
REQUIRED_FILES = (
    "index.html",
    "404.html",
    "README.md",
    "LICENSE",
    "robots.txt",
    "sitemap.xml",
    ".nojekyll",
    "assets/favicon.svg",
    "assets/emblem-medallion.png",
    "assets/org-hero.svg",
    "assets/og-cover.svg",
    "assets/og-cover.png",
    "assets/qq-group.png",
)
PUBLIC_TEXT_FILES = (
    "index.html",
    "404.html",
    "README.md",
    "robots.txt",
    "sitemap.xml",
    "assets/favicon.svg",
    "assets/org-hero.svg",
    "assets/og-cover.svg",
)


class PageCollector(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.ids: set[str] = set()
        self.links: list[tuple[str, str, str, str]] = []
        self.meta: dict[str, str] = {}
        self.jsonld: list[str] = []
        self._in_jsonld = False
        self._jsonld_buf: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        data = {k: (v or "") for k, v in attrs}
        if "id" in data:
            self.ids.add(data["id"])
        for attr in ("href", "src"):
            if attr in data:
                self.links.append((tag, attr, data[attr], data.get("rel", "")))
        if tag == "meta":
            key = data.get("property") or data.get("name")
            if key:
                self.meta[key] = data.get("content", "")
        if tag == "script" and data.get("type") == "application/ld+json":
            self._in_jsonld = True
            self._jsonld_buf = []

    def handle_data(self, data: str) -> None:
        if self._in_jsonld:
            self._jsonld_buf.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag == "script" and self._in_jsonld:
            self.jsonld.append("".join(self._jsonld_buf))
            self._in_jsonld = False


def parse_page(path: Path) -> PageCollector:
    collector = PageCollector()
    collector.feed(path.read_text(encoding="utf-8"))
    collector.close()
    return collector


def png_size(path: Path) -> tuple[int, int]:
    data = path.read_bytes()
    if data[:8] != b"\x89PNG\r\n\x1a\n" or data[12:16] != b"IHDR":
        raise ValueError("not a valid PNG header")
    return int.from_bytes(data[16:20], "big"), int.from_bytes(data[20:24], "big")


def check_local_links(page_path: Path, collector: PageCollector, errors: list[str]) -> None:
    for tag, attr, raw, _rel in collector.links:
        link = raw.strip()
        if not link or link.startswith(("#", "http://", "https://", "//", "data:", "blob:", "javascript:")):
            continue
        path_part, _, fragment = link.partition("#")
        path_part = path_part.split("?", 1)[0]
        if path_part:
            if path_part.startswith("/"):
                target = ROOT / path_part.lstrip("/")
            else:
                target = (page_path.parent / path_part).resolve()
            if path_part.endswith("/"):
                target = target / "index.html"
            if not target.exists():
                errors.append(f"{page_path.name}: missing local target for <{tag} {attr}>={raw!r}")
        if fragment and path_part in ("", page_path.name):
            if fragment not in collector.ids:
                errors.append(f"{page_path.name}: missing anchor #{fragment} for <{tag} {attr}>={raw!r}")


def check_external(url: str, timeout: float = 15.0) -> tuple[bool, str]:
    headers = {"User-Agent": "Atelier-Site-Checker/1.0 (+https://atelier-official.github.io/)"}
    last = "unknown error"
    for attempt in range(2):
        for method in ("HEAD", "GET"):
            req = Request(url, method=method, headers=headers)
            try:
                with urlopen(req, timeout=timeout) as resp:
                    return True, f"{resp.status} ({method})"
            except HTTPError as exc:
                if exc.code in (403, 404, 405, 429) and method == "HEAD":
                    continue
                if exc.code in (404, 410):
                    return False, f"{exc.code} ({method})"
                return True, f"warning HTTP {exc.code} ({method})"
            except (URLError, TimeoutError, OSError) as exc:
                last = str(exc)
                continue
        if attempt == 0:
            time.sleep(1)
    return True, f"warning unreachable: {last}"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-external", action="store_true", help="skip external HTTP link checks")
    args = parser.parse_args()

    errors: list[str] = []
    warnings: list[str] = []

    for rel in REQUIRED_FILES:
        if not (ROOT / rel).exists():
            errors.append(f"missing required file: {rel}")

    if not errors:
        try:
            width, height = png_size(ROOT / "assets/og-cover.png")
            if (width, height) != (1200, 630):
                errors.append(f"assets/og-cover.png must be 1200x630, got {width}x{height}")
        except ValueError as exc:
            errors.append(f"assets/og-cover.png invalid: {exc}")

    for rel in PUBLIC_TEXT_FILES:
        path = ROOT / rel
        if not path.exists():
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        lowered = text.lower()
        for token in FORBIDDEN:
            if token in lowered:
                errors.append(f"{rel}: forbidden public contact token {token!r}")

    index = parse_page(ROOT / "index.html")
    page_404 = parse_page(ROOT / "404.html") if (ROOT / "404.html").exists() else None

    html_index = (ROOT / "index.html").read_text(encoding="utf-8")
    if '<html lang="zh-CN"' not in html_index:
        errors.append("index.html: expected <html lang=\"zh-CN\">")
    for key in (
        "description",
        "author",
        "og:site_name",
        "og:locale",
        "og:title",
        "og:description",
        "og:type",
        "og:url",
        "og:image",
        "og:image:type",
        "og:image:width",
        "og:image:height",
        "og:image:alt",
        "twitter:card",
        "twitter:title",
        "twitter:description",
        "twitter:image",
        "twitter:image:alt",
    ):
        if not index.meta.get(key):
            errors.append(f"index.html: missing meta {key}")
    expected = {
        "og:url": SITE,
        "og:image": SITE + "assets/og-cover.png",
        "og:image:type": "image/png",
        "og:image:width": "1200",
        "og:image:height": "630",
        "twitter:card": "summary_large_image",
        "twitter:image": SITE + "assets/og-cover.png",
    }
    for key, value in expected.items():
        if index.meta.get(key) != value:
            errors.append(f"index.html: meta {key} should be {value!r}, got {index.meta.get(key)!r}")
    if "canonical" not in html_index or f'<link rel="canonical" href="{SITE}"' not in html_index:
        errors.append("index.html: missing canonical link")

    for section_id, item_marker, minimum, label in (
        ("journal", 'class="journal-item', 3, "journal entries"),
        ("faq", 'class="faq-item', 6, "FAQ items"),
    ):
        if f'id="{section_id}"' not in html_index:
            errors.append(f'index.html: missing section id="{section_id}"')
        if html_index.count(item_marker) < minimum:
            errors.append(f"index.html: expected at least {minimum} {label}")
    for anchor in ("#journal", "#faq"):
        if f'href="{anchor}"' not in html_index:
            errors.append(f"index.html: missing navigation link {anchor}")

    if not index.jsonld:
        errors.append("index.html: missing JSON-LD structured data")
    else:
        try:
            org = json.loads("\n".join(index.jsonld))
            if isinstance(org, list):
                org = next((x for x in org if x.get("@type") == "Organization"), {})
            if org.get("@type") != "Organization" or org.get("url") != SITE:
                errors.append("index.html: JSON-LD Organization/url mismatch")
            same_as = org.get("sameAs") or []
            for needed in (
                "https://github.com/Atelier-Official",
                "https://github.com/orgs/Atelier-Official/discussions",
            ):
                if needed not in same_as:
                    errors.append(f"index.html: JSON-LD sameAs missing {needed}")
        except json.JSONDecodeError as exc:
            errors.append(f"index.html: invalid JSON-LD: {exc}")

    check_local_links(ROOT / "index.html", index, errors)

    def has_favicon_link(collector: PageCollector) -> bool:
        return any(
            tag == "link"
            and "icon" in rel.lower().split()
            and raw.strip() in ("assets/favicon.svg", "/assets/favicon.svg", "./assets/favicon.svg")
            for tag, _attr, raw, rel in collector.links
        )

    if not has_favicon_link(index):
        errors.append("index.html: missing favicon link to assets/favicon.svg")

    favicon_path = ROOT / "assets/favicon.svg"
    if favicon_path.exists() and "<svg" not in favicon_path.read_text(encoding="utf-8", errors="replace").lower():
        errors.append("assets/favicon.svg: not a valid SVG document")

    if page_404 is not None:
        html_404 = (ROOT / "404.html").read_text(encoding="utf-8")
        check_local_links(ROOT / "404.html", page_404, errors)
        if "404" not in html_404:
            errors.append("404.html: page does not mention 404")
        if not has_favicon_link(page_404):
            errors.append("404.html: missing favicon link to assets/favicon.svg")
        if page_404.meta.get("robots", "").lower() != "noindex":
            errors.append("404.html: expected meta robots noindex")
        if not any(
            tag == "a"
            and attr == "href"
            and raw.strip() in ("/", "./", "index.html", "./index.html")
            for tag, attr, raw, _rel in page_404.links
        ):
            errors.append("404.html: missing link back to home page")

    robots = (ROOT / "robots.txt").read_text(encoding="utf-8") if (ROOT / "robots.txt").exists() else ""
    if "Sitemap:" not in robots:
        errors.append("robots.txt: missing Sitemap directive")
    sitemap = (ROOT / "sitemap.xml").read_text(encoding="utf-8") if (ROOT / "sitemap.xml").exists() else ""
    if SITE not in sitemap:
        errors.append("sitemap.xml: missing site canonical URL")

    external_urls = sorted(
        {
            urljoin(SITE, raw.strip())
            for collector in [index] + ([page_404] if page_404 else [])
            for tag, attr, raw, rel in collector.links
            if attr in ("href", "src")
            and raw.strip().startswith(("http://", "https://"))
            and not (tag == "link" and any(tok in rel for tok in ("preconnect", "dns-prefetch", "canonical")))
        }
    )
    if not args.no_external:
        for url in external_urls:
            ok, detail = check_external(url)
            label = "ok" if ok else "FAIL"
            print(f"  [{label}] {url} -> {detail}")
            if not ok:
                errors.append(f"external link broken: {url} -> {detail}")
            elif detail.startswith("warning"):
                warnings.append(f"{url}: {detail}")

    print(f"Checked {len(REQUIRED_FILES)} required files, {len(index.jsonld)} JSON-LD block(s), {len(external_urls)} external links.")
    for warning in warnings:
        print(f"  [warn] {warning}")
    if errors:
        print("\nSite check failed:")
        for err in errors:
            print(f"  - {err}")
        return 1
    print("Site check passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
