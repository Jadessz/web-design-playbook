"""Build guide.html from the Markdown files in this folder.

Usage:  python build_guide.py
No third-party dependencies. The .md files are the source of truth;
re-run this after editing them.
"""
import html, os, re, datetime

HERE = os.path.dirname(os.path.abspath(__file__))

SECTIONS = [  # (file, nav label, group)
    ("01-visual-ui-design.md", "Visual & UI", "Design"),
    ("02-ux-interaction-motion.md", "UX & Motion", "Design"),
    ("03-performance.md", "Feeling Fast", "Design"),
    ("04-premium-effects-3d.md", "Premium Effects & 3D", "Design"),
    ("05-resources-libraries.md", "Tools & Libraries", "Toolbox"),
    ("06-ai-design-workflow.md", "Designing with AI", "Toolbox"),
    ("11-marketing-traps.md", "Spotting Marketing Traps", "Toolbox"),
    ("07-launch-seo-checklist.md", "Launch & SEO", "Shipping"),
    ("08-security-reliability.md", "Security & Reliability", "Shipping"),
    ("09-legal-compliance.md", "Legal & Compliance", "Shipping"),
    ("10-business-clients.md", "Business & Clients", "Business"),
    ("agent-rules/DESIGN_RULES.md", "DESIGN_RULES.md", "Reuse in projects"),
    ("agent-rules/SHIP_CHECKLIST.md", "SHIP_CHECKLIST.md", "Reuse in projects"),
    ("12-glossary.md", "Glossary", "Reference"),
]


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


SEC_ID = {f: "s-" + slug(os.path.splitext(os.path.basename(f))[0]) for f, _, _ in SECTIONS}


def inline(text, sid):
    codes = []

    def keep_code(m):
        codes.append(html.escape(m.group(1)))
        return f"\x00{len(codes) - 1}\x00"

    text = re.sub(r"`([^`]+)`", keep_code, text)
    text = html.escape(text, quote=False)

    def link(m):
        label, url = m.group(1), m.group(2)
        base = url.split("#")[0]
        key = next((f for f in SEC_ID if f.endswith(base) and base.endswith(".md")), None)
        if key:
            return f'<a href="#{SEC_ID[key]}">{label}</a>'
        if not re.match(r"https?://", url):
            return f"<code>{label}</code>"
        return f'<a href="{url}" target="_blank" rel="noopener">{label}</a>'

    text = re.sub(r"\[([^\]]+)\]\(([^)\s]+)\)", link, text)
    text = re.sub(r"\[\^([\w-]+)\]", lambda m: f'<sup class="fn"><a href="#{sid}-fn-{m.group(1)}">†</a></sup>', text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<![\w*])\*(?!\s)(.+?)(?<!\s)\*(?![\w*])", r"<em>\1</em>", text)
    text = re.sub(r"\x00(\d+)\x00", lambda m: f"<code>{codes[int(m.group(1))]}</code>", text)
    return text


LIST_RE = re.compile(r"^( {0,1})([-*]|\d+\.)\s+(.*)$")
CHECKS = {}


def indent_of(line):
    return len(line) - len(line.lstrip(" "))


def parse_list(lines, i, sid):
    """Parse a (possibly nested) Markdown list starting at lines[i]."""
    first = LIST_RE.match(lines[i])
    ordered = first.group(2)[0].isdigit()
    start = int(first.group(2)[:-1]) if ordered else 1
    items = []  # [text, [child lines]]
    prev_blank = False
    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            j = i + 1
            while j < len(lines) and not lines[j].strip():
                j += 1
            if j >= len(lines):
                i = j
                break
            nxt = lines[j]
            m = LIST_RE.match(nxt)
            if indent_of(nxt) >= 2 and items:
                items[-1][1].append("")
                i += 1
                prev_blank = True
                continue
            if m and m.group(2)[0].isdigit() == ordered:
                i = j
                continue
            break
        m = LIST_RE.match(ln)
        if m and m.group(2)[0].isdigit() == ordered:
            items.append([m.group(3), []])
        elif indent_of(ln) >= 2 and items:
            # child content: strip the parent item's indentation (3 for "1. ", 2 for "- ")
            items[-1][1].append(ln[min(indent_of(ln), 3 if ordered else 2):])
        elif items and not prev_blank and not LIST_RE.match(ln):
            items[-1][0] += " " + ln.strip()
        else:
            break
        prev_blank = False
        i += 1
    has_check = any(re.match(r"\[[ xX]\]\s", it[0]) for it in items)
    tag = "ol" if ordered else "ul"
    attrs = (' class="checklist"' if has_check else "") + (f' start="{start}"' if ordered and start != 1 else "")
    buf = [f"<{tag}{attrs}>"]
    for text, child in items:
        child_html = md_to_html("\n".join(child), sid) if any(c.strip() for c in child) else ""
        cm = re.match(r"\[([ xX])\]\s+(.*)", text)
        if cm:
            CHECKS[sid] = CHECKS.get(sid, 0) + 1
            cid = f"{sid}-c{CHECKS[sid]}"
            buf.append(f'<li><label><input type="checkbox" data-id="{cid}"><span>{inline(cm.group(2), sid)}</span></label>{child_html}</li>')
        else:
            buf.append(f"<li>{inline(text, sid)}{child_html}</li>")
    buf.append(f"</{tag}>")
    return "".join(buf), i


def md_to_html(md, sid):
    lines = md.replace("\r\n", "\n").split("\n")
    out, i, fns = [], 0, []
    para = []

    def flush():
        if para:
            out.append("<p>" + inline(" ".join(para), sid) + "</p>")
            para.clear()

    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("```"):
            flush()
            lang = s[3:].strip()
            buf = []
            i += 1
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            out.append(f'<div class="code"><button class="copy" type="button">Copy</button><pre data-lang="{html.escape(lang)}"><code>{html.escape(chr(10).join(buf))}</code></pre></div>')
            i += 1
            continue
        m = re.match(r"\[\^([\w-]+)\]:\s*(.*)", s)
        if m:
            flush()
            fns.append(f'<li id="{sid}-fn-{m.group(1)}">{inline(m.group(2), sid)}</li>')
            i += 1
            continue
        if not s:
            flush(); i += 1; continue
        if s == "---":
            flush(); i += 1; continue
        m = re.match(r"(#{1,4})\s+(.*)", s)
        if m:
            flush()
            lvl = len(m.group(1))
            if lvl == 1:
                i += 1
                continue  # section title is rendered by the template
            tag = "h3" if lvl == 2 else "h4"
            out.append(f'<{tag} id="{sid}-{slug(m.group(2))}">{inline(m.group(2), sid)}</{tag}>')
            i += 1
            continue
        if s.startswith(">"):
            flush()
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(re.sub(r"^\s*> ?", "", lines[i]))
                i += 1
            out.append("<blockquote>" + md_to_html("\n".join(buf), sid) + "</blockquote>")
            continue
        if s.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s:|-]+\|$", lines[i + 1].strip()):
            flush()
            head = [c.strip() for c in s.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            t = ['<div class="table"><table><thead><tr>']
            t += [f"<th>{inline(c, sid)}</th>" for c in head]
            t.append("</tr></thead><tbody>")
            for r in rows:
                t.append("<tr>" + "".join(f"<td>{inline(c, sid)}</td>" for c in r) + "</tr>")
            t.append("</tbody></table></div>")
            out.append("".join(t))
            continue
        if LIST_RE.match(ln):
            flush()
            html_list, i = parse_list(lines, i, sid)
            out.append(html_list)
            continue
        para.append(s)
        i += 1
    flush()
    if fns:
        out.append('<details class="sources"><summary>Sources</summary><ol>' + "".join(fns) + "</ol></details>")
    return "\n".join(out)


def first_heading(md):
    m = re.search(r"^#\s+(.*)$", md, re.M)
    return m.group(1).strip() if m else ""


def build():
    nav, body, group = [], [], None
    for f, label, grp in SECTIONS:
        path = os.path.join(HERE, f)
        if not os.path.exists(path):
            continue
        md = open(path, encoding="utf-8").read()
        sid = SEC_ID[f]
        title = first_heading(md) or label
        num, _, name = title.partition(" · ")
        if not name:
            num, name = "", title
        if grp != group:
            nav.append(f'<div class="nav-group">{html.escape(grp)}</div>')
            group = grp
        nav.append(f'<a class="nav-link" href="#{sid}">{html.escape(label)}</a>')
        extra = ""
        body.append(
            f'<section id="{sid}" class="section{extra}" data-group="{html.escape(grp)}">'
            f'<header class="section-head"><span class="eyebrow">{html.escape(grp)}{" · " + html.escape(num) if num else ""}</span>'
            f"<h2>{inline(name, sid)}</h2></header>"
            f'<div class="prose">{md_to_html(md, sid)}</div></section>'
        )
    built = datetime.date.today().isoformat()
    all_md = "".join(open(os.path.join(HERE, f), encoding="utf-8").read() for f, _, _ in SECTIONS if os.path.exists(os.path.join(HERE, f)))
    n_checks = len(re.findall(r"^\s*- \[ \]", all_md, re.M))
    gl = os.path.join(HERE, "12-glossary.md")
    n_terms = len(re.findall(r"^\| \*\*", open(gl, encoding="utf-8").read(), re.M)) if os.path.exists(gl) else 0
    n_chapters = len(re.findall(r"^\d\d-", "\n".join(f for f, _, _ in SECTIONS), re.M))
    page = TEMPLATE.replace("{{N_CHAPTERS}}", str(n_chapters)).replace("{{N_CHECKS}}", str(n_checks)).replace("{{N_TERMS}}", str(n_terms))
    page = page.replace("{{NAV}}", "\n".join(nav)).replace("{{BODY}}", "\n".join(body)).replace("{{BUILT}}", built)
    open(os.path.join(HERE, "guide.html"), "w", encoding="utf-8").write(page)
    print("Wrote", os.path.join(HERE, "guide.html"))


TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Web Design Playbook</title>
<style>
:root{
  --bg: oklch(0.985 0.004 85); --surface: oklch(1 0 0); --ink: oklch(0.22 0.01 260);
  --muted: oklch(0.52 0.01 260); --line: rgb(0 0 0 / 0.09); --accent: oklch(0.55 0.15 35);
  --accent-soft: oklch(0.95 0.03 45); --code-bg: oklch(0.96 0.005 260); --shadow: 0 1px 2px rgb(0 0 0/.04), 0 8px 24px rgb(0 0 0/.04);
  --serif: "Iowan Old Style","Palatino Linotype",Palatino,"Book Antiqua",Georgia,ui-serif,serif;
  --sans: ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;
  --mono: ui-monospace,"Cascadia Code","SF Mono",Consolas,monospace;
}
[data-theme="dark"]{
  --bg: oklch(0.18 0.008 260); --surface: oklch(0.22 0.01 260); --ink: oklch(0.93 0.005 85);
  --muted: oklch(0.68 0.01 260); --line: rgb(255 255 255 / 0.09); --accent: oklch(0.75 0.13 50);
  --accent-soft: oklch(0.28 0.03 50); --code-bg: oklch(0.16 0.008 260); --shadow: none;
}
*{box-sizing:border-box}
html{scroll-behavior:smooth;scroll-padding-top:24px}
@media (prefers-reduced-motion: reduce){html{scroll-behavior:auto}}
body{margin:0;background:var(--bg);color:var(--ink);font:16px/1.65 var(--sans);-webkit-font-smoothing:antialiased}
a{color:var(--accent);text-decoration:none;text-underline-offset:3px}
a:hover{text-decoration:underline}
.layout{display:grid;grid-template-columns:280px minmax(0,1fr);min-height:100dvh}
aside{position:sticky;top:0;height:100dvh;overflow:auto;padding:28px 22px;border-right:1px solid var(--line);background:var(--surface)}
.brand{font:600 22px/1.15 var(--serif);letter-spacing:-.01em;margin:0 0 4px}
.brand-sub{color:var(--muted);font-size:13px;margin:0 0 20px}
.search{width:100%;padding:10px 12px;border-radius:10px;border:1px solid var(--line);background:var(--bg);color:var(--ink);font:inherit;font-size:14px;outline:none}
.search:focus{border-color:var(--accent);box-shadow:0 0 0 3px var(--accent-soft)}
.nav-group{margin:22px 0 6px;font-size:11px;font-weight:600;letter-spacing:.12em;text-transform:uppercase;color:var(--muted)}
.nav-link{display:block;padding:6px 10px;margin:0 -10px;border-radius:8px;color:var(--ink);font-size:14.5px}
.nav-link:hover{background:var(--accent-soft);text-decoration:none}
.nav-link.active{background:var(--accent-soft);color:var(--accent);font-weight:600}
.theme{margin-top:26px;width:100%;padding:9px;border-radius:10px;border:1px solid var(--line);background:transparent;color:var(--muted);font:inherit;font-size:13px;cursor:pointer}
.theme:hover{color:var(--ink)}
main{padding:0 clamp(20px,5vw,72px) 120px;max-width:1040px}
.hero{padding:72px 0 40px;border-bottom:1px solid var(--line);margin-bottom:12px}
.hero .kicker{color:var(--accent);font-weight:600;font-size:13px;letter-spacing:.14em;text-transform:uppercase}
.hero h1{font:500 clamp(40px,6vw,68px)/1.02 var(--serif);letter-spacing:-.025em;margin:14px 0 18px}
.hero p{color:var(--muted);font-size:18px;max-width:62ch;margin:0}
.stats{display:flex;gap:36px;flex-wrap:wrap;margin-top:34px}
.stat b{display:block;font:500 34px/1 var(--serif);color:var(--ink)}
.stat span{font-size:13px;color:var(--muted)}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(210px,1fr));gap:12px;margin-top:38px}
.card{display:block;padding:16px 18px;border:1px solid var(--line);border-radius:14px;background:var(--surface);color:var(--ink);box-shadow:var(--shadow);transition:transform .2s,border-color .2s}
.card:hover{transform:translateY(-2px);border-color:var(--accent);text-decoration:none}
.card small{display:block;color:var(--muted);font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.card strong{font:500 19px/1.25 var(--serif)}
.section{padding:56px 0 8px;border-bottom:1px solid var(--line)}
.section-head .eyebrow{color:var(--accent);font-weight:600;font-size:12px;letter-spacing:.14em;text-transform:uppercase}
.section-head h2{font:500 clamp(30px,4vw,42px)/1.1 var(--serif);letter-spacing:-.02em;margin:8px 0 18px}
.prose h3{font:600 20px/1.3 var(--serif);margin:36px 0 10px}
.prose h4{font-size:16px;margin:24px 0 8px}
.prose p,.prose li{max-width:75ch}
.prose ul,.prose ol{padding-left:22px}
.prose li{margin:5px 0}
.prose li::marker{color:var(--muted)}
code{font:0.88em var(--mono);background:var(--code-bg);padding:2px 6px;border-radius:6px;border:1px solid var(--line)}
.code{position:relative;margin:18px 0}
pre{margin:0;padding:18px 20px;background:var(--code-bg);border:1px solid var(--line);border-radius:12px;overflow:auto;font:13.5px/1.6 var(--mono)}
pre code{background:none;border:0;padding:0}
.copy{position:absolute;top:10px;right:10px;padding:4px 10px;font:12px var(--sans);border-radius:7px;border:1px solid var(--line);background:var(--surface);color:var(--muted);cursor:pointer}
.copy:hover{color:var(--ink)}
.table{overflow-x:auto;margin:18px 0;border:1px solid var(--line);border-radius:12px;background:var(--surface)}
table{border-collapse:collapse;width:100%;font-size:14.5px}
th{text-align:left;font-weight:600;font-size:12px;letter-spacing:.06em;text-transform:uppercase;color:var(--muted);background:var(--bg)}
th,td{padding:10px 14px;border-bottom:1px solid var(--line);vertical-align:top}
tr:last-child td{border-bottom:0}
blockquote{margin:18px 0;padding:14px 18px;border-left:3px solid var(--accent);background:var(--accent-soft);border-radius:0 10px 10px 0}
ul.checklist{list-style:none;padding-left:0}
ul.checklist label{display:flex;gap:10px;align-items:flex-start;cursor:pointer;padding:3px 0}
ul.checklist input{margin-top:5px;accent-color:var(--accent);width:16px;height:16px;flex:none}
ul.checklist input:checked+span{color:var(--muted);text-decoration:line-through}
sup.fn a{font-size:11px;padding:0 2px}
details.sources{margin:28px 0 0;font-size:13.5px;color:var(--muted)}
details.sources summary{cursor:pointer;font-weight:600}
details.sources ol{padding-left:20px}
.collapsible .prose h3{font-size:17px}
.hidden{display:none!important}
.no-results{color:var(--muted);padding:40px 0}
footer{padding:40px 0;color:var(--muted);font-size:13px}
@media (max-width: 880px){
  .layout{grid-template-columns:1fr}
  aside{position:static;height:auto;border-right:0;border-bottom:1px solid var(--line)}
  #nav{display:flex;flex-wrap:wrap;gap:4px}
  .nav-group{width:100%}
  .nav-link{margin:0}
}
@media print{aside,.copy,.theme{display:none}.layout{display:block}.section{break-inside:avoid-page}}
</style>
</head>
<body>
<div class="layout">
<aside>
  <p class="brand">Web Design Playbook</p>
  <p class="brand-sub">Design · Build · Launch</p>
  <input class="search" id="q" type="search" placeholder="Search the guide…" aria-label="Search the guide">
  <nav id="nav">
{{NAV}}
  </nav>
  <button class="theme" id="theme" type="button">Toggle dark mode</button>
</aside>
<main>
  <section class="hero">
    <div class="kicker">Personal playbook</div>
    <h1>How I design, build<br>and launch websites.</h1>
    <p>Design rules, interaction patterns, performance techniques, premium effects, trusted tools, and the launch, security and legal checklists, all in one place and written in plain language. New to a term? Check the <a href="#s-12-glossary">glossary</a>.</p>
    <div class="stats">
      <div class="stat"><b>{{N_CHAPTERS}}</b><span>chapters</span></div>
      <div class="stat"><b>{{N_CHECKS}}</b><span>checklist items</span></div>
      <div class="stat"><b>{{N_TERMS}}</b><span>terms explained</span></div>
      <div class="stat"><b>Dec 2026</b><span>last fact-checked</span></div>
    </div>
    <div class="cards">
      <a class="card" href="#s-01-visual-ui-design"><small>Design</small><strong>Visual &amp; UI rules</strong></a>
      <a class="card" href="#s-02-ux-interaction-motion"><small>Design</small><strong>UX &amp; motion patterns</strong></a>
      <a class="card" href="#s-05-resources-libraries"><small>Toolbox</small><strong>Tools &amp; libraries</strong></a>
      <a class="card" href="#s-06-ai-design-workflow"><small>Toolbox</small><strong>Designing with AI</strong></a>
      <a class="card" href="#s-07-launch-seo-checklist"><small>Shipping</small><strong>Launch checklist</strong></a>
      <a class="card" href="#s-11-marketing-traps"><small>Toolbox</small><strong>Spotting marketing traps</strong></a>
    </div>
  </section>
  <div id="content">
{{BODY}}
  </div>
  <p class="no-results hidden" id="none">Nothing matches that search.</p>
  <footer>Built {{BUILT}} from the Markdown files in this folder. Edit them, then run <code>python build_guide.py</code>. Tool prices change, so check official sites. The legal chapter is not legal advice.</footer>
</main>
</div>
<script>
(() => {
  const mem = {};
  const store = {  // localStorage, with an in-memory fallback where storage is blocked
    get(k) { try { return localStorage.getItem(k); } catch { return mem[k] ?? null; } },
    set(k, v) { try { localStorage.setItem(k, v); } catch { mem[k] = v; } },
  };
  const root = document.documentElement, KEY = 'dfg-theme';
  const saved = store.get(KEY);
  if (saved ? saved === 'dark' : matchMedia('(prefers-color-scheme: dark)').matches) root.dataset.theme = 'dark';
  document.getElementById('theme').onclick = () => {
    root.dataset.theme = root.dataset.theme === 'dark' ? '' : 'dark';
    store.set(KEY, root.dataset.theme === 'dark' ? 'dark' : 'light');
  };
  // persistent checklists
  document.querySelectorAll('ul.checklist input').forEach(cb => {
    const k = 'dfg-' + cb.dataset.id;
    cb.checked = store.get(k) === '1';
    cb.onchange = () => store.set(k, cb.checked ? '1' : '0');
  });
  // copy buttons
  document.querySelectorAll('.copy').forEach(b => b.onclick = async () => {
    await navigator.clipboard.writeText(b.nextElementSibling.innerText);
    b.textContent = 'Copied'; setTimeout(() => b.textContent = 'Copy', 1400);
  });
  // active nav
  const links = [...document.querySelectorAll('.nav-link')];
  const io = new IntersectionObserver(es => es.forEach(e => {
    if (e.isIntersecting) links.forEach(l => l.classList.toggle('active', l.getAttribute('href') === '#' + e.target.id));
  }), { rootMargin: '-20% 0px -70% 0px' });
  document.querySelectorAll('.section').forEach(s => io.observe(s));
  // search: filters blocks inside sections
  const q = document.getElementById('q'), none = document.getElementById('none');
  q.addEventListener('input', () => {
    const term = q.value.trim().toLowerCase();
    let any = false;
    document.querySelectorAll('.prose li, .prose tbody tr, .prose > *').forEach(el => el.classList.remove('hidden'));
    document.querySelectorAll('.section').forEach(sec => {
      if (!term) { sec.classList.remove('hidden'); any = true; return; }
      let hit = false;
      sec.querySelectorAll('.prose li, .prose tbody tr').forEach(el => {
        const m = el.innerText.toLowerCase().includes(term); el.classList.toggle('hidden', !m); hit ||= m;
      });
      sec.querySelectorAll('.prose > p, .prose > blockquote, .prose > .code').forEach(el => {
        const m = el.innerText.toLowerCase().includes(term); el.classList.toggle('hidden', !m); hit ||= m;
      });
      sec.querySelectorAll('.prose > .table').forEach(t => t.classList.toggle('hidden', !t.querySelector('tbody tr:not(.hidden)')));
      sec.querySelectorAll('.prose > ul, .prose > ol').forEach(l => l.classList.toggle('hidden', !l.querySelector('li:not(.hidden)')));
      const titleHit = sec.querySelector('h2').innerText.toLowerCase().includes(term);
      if (titleHit) sec.querySelectorAll('.hidden').forEach(el => el.classList.remove('hidden'));
      sec.classList.toggle('hidden', !(hit || titleHit)); any ||= hit || titleHit;
    });
    none.classList.toggle('hidden', any);
  });
})();
</script>
</body>
</html>
"""

if __name__ == "__main__":
    build()
