from pathlib import Path

p = Path("index.html")
s = p.read_text(encoding="utf-8")

replacements = [
    ('<div class="hero-meta" aria-label="工坊关键词">', '<div class="hero-meta">'),
    ('<div class="about-pillars" aria-label="工坊专注方向">', '<div class="about-pillars">'),
    (
        '<a class="brand" href="#atelier" aria-label="Atelier-Official 异世界工坊 · 回到卷首">',
        '<a class="brand" href="#atelier">',
    ),
    (
        '<a class="brand" href="#atelier" aria-label="回到卷首">',
        '<a class="brand" href="#atelier">',
    ),
    ('.footer-col h4 {', '.footer-col h3 {'),
    ('<h4>EXPLORE</h4>', '<h3>EXPLORE</h3>'),
    ('<h4>COMMUNITY</h4>', '<h3>COMMUNITY</h3>'),
    ('<h4>ATELIER NETWORK</h4>', '<h3>ATELIER NETWORK</h3>'),
]
for old, new in replacements:
    if old not in s:
        raise SystemExit(f"expected snippet not found: {old!r}")
    s = s.replace(old, new)

stage_start = s.index('<div class="forge-stage">')
stage_end = s.index('<div class="forge-foot"', stage_start)
stage = s[stage_start:stage_end]
if stage.count('<article class="project-panel"') != 5 or stage.count('</article>') != 5:
    raise SystemExit("unexpected project-panel article markup")
stage = stage.replace('<article class="project-panel"', '<div class="project-panel"')
stage = stage.replace('</article>', '</div>')
s = s[:stage_start] + stage + s[stage_end:]

p.write_text(s, encoding="utf-8", newline="")
print("patched index.html: accessibility attributes, footer heading level, tabpanel elements")
