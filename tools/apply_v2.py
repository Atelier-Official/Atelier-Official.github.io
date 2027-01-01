#!/usr/bin/env python3
"""One-off patch: add Journal and FAQ sections to the single-page site."""
from pathlib import Path
import sys

path = Path(sys.argv[1] if len(sys.argv) > 1 else "index.html")
html = path.read_text(encoding="utf-8")

if 'id="journal"' in html and 'id="faq"' in html:
    print("Journal and FAQ already present; nothing to do.")
    sys.exit(0)

css = r'''
/* ===== Journal ===== */
.journal-list { position: relative; display: grid; gap: 22px; max-width: 1000px; }
.journal-list::before {
  content: "";
  position: absolute;
  left: 170px;
  top: 18px;
  bottom: 18px;
  width: 1px;
  background: linear-gradient(180deg, transparent, var(--line-strong) 10%, var(--line-strong) 90%, transparent);
}
.journal-item { position: relative; display: grid; grid-template-columns: 140px 24px minmax(0, 1fr); column-gap: 18px; align-items: start; }
.journal-meta { display: flex; flex-direction: column; align-items: flex-end; gap: 8px; padding-top: 24px; }
.journal-date { color: var(--gold); font-family: var(--font-mono); font-size: 12px; letter-spacing: 0.08em; }
.journal-tag {
  display: inline-flex;
  padding: 3px 10px;
  border: 1px solid var(--line);
  border-radius: 999px;
  color: var(--faint);
  font-size: 11px;
  letter-spacing: 0.12em;
}
.journal-dot {
  position: relative;
  z-index: 1;
  justify-self: center;
  margin-top: 28px;
  width: 12px;
  height: 12px;
  border-radius: 50%;
  background: var(--crimson);
  border: 2px solid var(--bg);
  box-shadow: 0 0 0 1px var(--line-strong), 0 0 18px rgba(210, 85, 59, 0.45);
}
.journal-card {
  padding: 22px 26px;
  border: 1px solid var(--card-border);
  border-radius: 16px;
  background: var(--card-bg);
  transition: transform 0.3s ease, border-color 0.3s ease, box-shadow 0.3s ease;
}
.journal-card:hover { transform: translateY(-3px); border-color: var(--line-strong); box-shadow: var(--shadow); }
.journal-card h3 { margin: 0 0 8px; font-family: var(--font-serif); font-size: 21px; font-weight: 700; line-height: 1.4; }
.journal-card p { margin: 0; color: var(--muted); font-size: 14.5px; line-height: 1.85; }
.journal-card a, .journal-more a { color: var(--gold); text-decoration: none; border-bottom: 1px solid var(--line); }
.journal-card a:hover, .journal-more a:hover { border-color: var(--gold); }
.journal-more { margin: 28px 0 0 200px; color: var(--faint); font-size: 13px; }

/* ===== FAQ ===== */
.faq-layout { display: grid; grid-template-columns: minmax(0, 0.78fr) minmax(0, 1.22fr); gap: 54px; align-items: start; }
.faq-layout .section-head { position: sticky; top: 108px; margin-bottom: 0; }
.faq-cta {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin-top: 22px;
  padding-bottom: 4px;
  color: var(--gold);
  font-family: var(--font-mono);
  font-size: 11.5px;
  letter-spacing: 0.12em;
  text-decoration: none;
  border-bottom: 1px solid var(--line);
}
.faq-cta svg { width: 13px; height: 13px; transition: transform 0.25s ease; }
.faq-cta:hover { border-color: var(--gold); }
.faq-cta:hover svg { transform: translate(3px, -3px); }
.faq-list { display: grid; gap: 12px; }
.faq-item {
  border: 1px solid var(--card-border);
  border-radius: 16px;
  background: var(--card-bg);
  overflow: hidden;
  transition: border-color 0.25s ease, box-shadow 0.25s ease;
}
.faq-item[open] { border-color: var(--line-strong); box-shadow: var(--shadow); }
.faq-item summary {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding: 18px 22px;
  cursor: pointer;
  list-style: none;
  font-family: var(--font-serif);
  font-size: 18px;
  font-weight: 700;
  line-height: 1.5;
  transition: color 0.2s ease;
}
.faq-item summary::-webkit-details-marker { display: none; }
.faq-item summary::after {
  content: "+";
  flex-shrink: 0;
  display: grid;
  place-items: center;
  width: 26px;
  height: 26px;
  border: 1px solid var(--line);
  border-radius: 50%;
  color: var(--gold);
  font-family: var(--font-mono);
  font-size: 16px;
  font-weight: 400;
  transition: transform 0.25s ease, background-color 0.25s ease;
}
.faq-item[open] summary::after { content: "−"; transform: rotate(180deg); background: var(--gold-soft); }
.faq-item summary:hover { color: var(--gold); }
.faq-item p { margin: 0; padding: 0 22px 20px; color: var(--muted); font-size: 14.5px; line-height: 1.9; }
.faq-item code { padding: 1px 6px; border-radius: 5px; background: var(--gold-soft); color: var(--gold); font-family: var(--font-mono); font-size: 0.9em; }
.faq-item a { color: var(--gold); text-decoration: none; border-bottom: 1px solid var(--line); }
.faq-item a:hover { border-color: var(--gold); }

@media (max-width: 1120px) and (min-width: 961px) {
  .nav-shell { gap: 14px; }
  .nav-link { padding: 8px 10px; font-size: 13px; }
}
@media (max-width: 900px) {
  .faq-layout { grid-template-columns: 1fr; gap: 30px; }
  .faq-layout .section-head { position: static; }
}
@media (max-width: 760px) {
  .journal-list::before { left: 7px; }
  .journal-item { grid-template-columns: 24px minmax(0, 1fr); column-gap: 14px; }
  .journal-meta { grid-column: 2; grid-row: 1; flex-direction: row; align-items: center; padding-top: 0; margin-bottom: 10px; }
  .journal-dot { grid-column: 1; grid-row: 1 / span 2; justify-self: start; margin: 4px 0 0 1px; }
  .journal-card { grid-column: 2; grid-row: 2; padding: 18px 18px; }
  .journal-more { margin-left: 38px; }
}

'''

marker_responsive = "/* ===== Responsive ===== */"
if marker_responsive not in html:
    raise SystemExit("responsive marker not found")
html = html.replace(marker_responsive, css + marker_responsive, 1)

old_nav = '      <a class="nav-link" href="#creed">工坊信条</a>'
new_nav = '''      <a class="nav-link" href="#journal">工坊日志</a>
      <a class="nav-link" href="#faq">常见问题</a>
      <a class="nav-link" href="#creed">工坊信条</a>'''
if old_nav not in html:
    raise SystemExit("nav marker not found")
html = html.replace(old_nav, new_nav, 1)

sections = '''  <!-- ===== View: 工坊日志 Journal ===== -->
  <section class="section journal" id="journal">
    <div class="shell">
      <header class="section-head reveal">
        <p class="section-kicker">04 / 日志 · JOURNAL</p>
        <h2 class="section-title">工坊炉火，<em>按日留痕</em></h2>
        <p class="section-desc">公开记录工坊的重要节点、站点更新与五域项目的阶段性进展。长篇公告会同步发到 Discussions。</p>
      </header>

      <div class="journal-list">
        <article class="journal-item reveal" style="--delay:0ms">
          <div class="journal-meta"><span class="journal-date">2027.01.01</span><span class="journal-tag">启幕</span></div>
          <div class="journal-dot" aria-hidden="true"></div>
          <div class="journal-card">
            <h3>异世界工坊官网与社区正式启幕</h3>
            <p>组织主页、独立官网 <a href="https://atelier-official.github.io/" target="_blank" rel="noopener noreferrer">atelier-official.github.io</a> 与 GitHub Discussions 六个分区同步开放；五域项目、工坊信条与社区入口首次公开。</p>
          </div>
        </article>

        <article class="journal-item reveal" style="--delay:90ms">
          <div class="journal-meta"><span class="journal-date">2027.01.01</span><span class="journal-tag">站点</span></div>
          <div class="journal-dot" aria-hidden="true"></div>
          <div class="journal-card">
            <h3>分享卡片与站点自检上线</h3>
            <p>官网补齐 Open Graph、Twitter Card 与 Organization 结构化数据，启用 1200×630 赤金折扇分享封面；GitHub Actions 自动检查元数据、本地资源与链接。</p>
          </div>
        </article>

        <article class="journal-item reveal" style="--delay:180ms">
          <div class="journal-meta"><span class="journal-date">进行中</span><span class="journal-tag">五域</span></div>
          <div class="journal-dot" aria-hidden="true"></div>
          <div class="journal-card">
            <h3>五域项目持续锻造</h3>
            <p>Aetheris · 以太本源、Octant · 核心框架库、Veyra · 本源之契、Scoria · 异火与 Gestalt · 御形众影按各自路线推进；里程碑将先在本日志与 Announcements 公布。</p>
          </div>
        </article>
      </div>

      <p class="journal-more reveal">更多日常讨论与进度碎片，见 <a href="https://github.com/orgs/Atelier-Official/discussions/categories/announcements" target="_blank" rel="noopener noreferrer">Announcements</a>。</p>
    </div>
  </section>

  <!-- ===== View: 常见问题 FAQ ===== -->
  <section class="section faq" id="faq">
    <div class="shell">
      <div class="faq-layout">
        <header class="section-head reveal">
          <p class="section-kicker">05 / 问答 · FAQ</p>
          <h2 class="section-title">入坊之前，<br><em>先读这一页</em></h2>
          <p class="section-desc">关于工坊、项目获取、反馈与安全报告的常见问题。没有找到答案？去 Q&amp;A 分区发帖。</p>
          <a class="faq-cta" href="https://github.com/orgs/Atelier-Official/discussions/categories/q-a" target="_blank" rel="noopener noreferrer">去 Q&amp;A 提问 <svg aria-hidden="true"><use href="#i-arrow"></use></svg></a>
        </header>

        <div class="faq-list reveal">
          <details class="faq-item">
            <summary>Atelier-Official 是什么？</summary>
            <p>Atelier-Official（异世界工坊）是 Kaesong-Nan 的 Minecraft 服务端工作室，专注把「异世界」的设定做成能编译、能运行的玩法系统，覆盖核心框架、五维属性与装备、契约玩法、异火体系以及技能动作与特效。</p>
          </details>
          <details class="faq-item">
            <summary>目前有哪些公开内容？</summary>
            <p>官网、组织主页、公共配置仓库与 GitHub Discussions 是公开的；五域项目仍在持续开发，暂不提供公开仓库访问。正式发布与获取方式会在 Announcements 分区公布。</p>
          </details>
          <details class="faq-item">
            <summary>为什么官网没有公开邮箱？</summary>
            <p>为了保护隐私并避免垃圾邮件，工坊不公开个人邮箱。日常交流统一使用 GitHub Discussions；安全问题请走私密漏洞报告。</p>
          </details>
          <details class="faq-item">
            <summary>遇到 Bug、想法或安全问题该去哪里？</summary>
            <p>玩法点子与功能建议发到 Ideas，使用与安装问题发到 Q&amp;A；安全漏洞请到对应仓库的 <code>Security</code> → <code>Report a vulnerability</code> 私密上报，不要公开提交 Issue。</p>
          </details>
          <details class="faq-item">
            <summary>可以参与贡献或加入工坊吗？</summary>
            <p>工坊目前以个人工作室形式运作。欢迎先在 Discussions 分享作品、提出想法或参与讨论，也欢迎阅读 <a href="https://github.com/Atelier-Official/.github/blob/main/CONTRIBUTING.md" target="_blank" rel="noopener noreferrer">贡献指南</a> 了解协作约定。</p>
          </details>
          <details class="faq-item">
            <summary>官网会加载统计脚本或外部图片吗？</summary>
            <p>站点是纯静态 GitHub Pages，不加载统计脚本、外部图片或广告；唯一外部资源是可选字体，加载失败时会自动回退到系统字体。</p>
          </details>
        </div>
      </div>
    </div>
  </section>

'''
marker_creed = "  <!-- ===== View: 工坊信条 Creed ===== -->"
if marker_creed not in html:
    raise SystemExit("creed marker not found")
html = html.replace(marker_creed, sections + marker_creed, 1)

old_footer = '          <li><a href="#creed">工坊信条</a></li>'
new_footer = '''          <li><a href="#journal">工坊日志</a></li>
          <li><a href="#faq">常见问题</a></li>
          <li><a href="#creed">工坊信条</a></li>'''
if old_footer not in html:
    raise SystemExit("footer marker not found")
html = html.replace(old_footer, new_footer, 1)

old_media = "@media (max-width: 820px) {"
if old_media not in html:
    raise SystemExit("820px media query not found")
html = html.replace(old_media, "@media (max-width: 960px) {", 1)

path.write_text(html, encoding="utf-8")
print(f"Patched {path}: {len(html)} chars")
