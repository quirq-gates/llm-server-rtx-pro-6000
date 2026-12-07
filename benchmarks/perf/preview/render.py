"""Local preview of the dashboard page, with a minimal stand-in for the `dash` API fed from the summary CSVs.
usage: render.py <summary-dir> <index.html> <out.png> [width] [light|dark]"""
import os, sys
from playwright.sync_api import sync_playwright

summary, page, out = sys.argv[1:4]
width = int(sys.argv[4]) if len(sys.argv) > 4 else 1200
dark = len(sys.argv) > 5 and sys.argv[5] == "dark"


def csv(n):
    p = os.path.join(summary, n + ".csv")
    return open(p).read() if os.path.exists(p) else ""


raw = {k: csv(k) for k in ("users", "context", "longdocs", "timeline")}
body = open(page).read()
L = lambda light, drk: drk if dark else light
css = f"""
:root{{--color-fg:{L('#191919','#efefef')};--color-fg-muted:{L('#666','#9c9c9c')};--color-bg:{L('#f9f9f9','#0b0b0b')};--color-panel:{L('#fff','#191919')};
--color-border-line:{L('#e7e7e7','#303030')};--color-ok:#0aac23;--color-warn:#fbb315;--color-bad:#dc3c3d;--font-anthropic-sans:system-ui,sans-serif;--font-anthropic-serif:Georgia,serif;
--cds-font-size-caption:12px;--cds-font-size-body:16px;--cds-font-size-heading:20px;--cds-font-size-title:32px;--cds-font-weight-medium:600;
--cds-gap-xs:4px;--cds-gap-sm:8px;--cds-gap-md:16px;--cds-gap-lg:24px;--cds-gap-xl:40px;--cds-pad-lg:20px;--cds-radius:10px;
--cds-chart-grid:{L('#e7e7e7','#303030')};--cds-chart-axis:{L('#c2c2c2','#474747')};--cds-chart-reference:{L('#999','#777')};--cds-text-secondary:{L('#666','#9c9c9c')};
--cds-surface-popover:{L('#fff','#222')};--cds-border:{L('#ddd','#333')};--cds-shadow-popover:0 4px 12px rgba(0,0,0,.15)}}
body{{margin:0;background:var(--color-bg);color:var(--color-fg);font-family:system-ui}} #dash-root{{padding:24px}}
.dash-skeleton{{display:inline-block;min-width:3ch;min-height:1em;background:#8884;border-radius:4px}}"""
shell = f"""<!DOCTYPE html><html><head><meta charset="utf-8">
<script src="https://cdnjs.cloudflare.com/ajax/libs/d3/7.9.0/d3.min.js"></script><style>{css}</style></head>
<body><div id="dash-root"></div></body></html>"""

MOUNT = """({raw, body, dark}) => {
  const parsed = {}; for (const k in raw) parsed[k] = raw[k] ? d3.csvParse(raw[k]) : null;
  const calcs = {}; window.__draws = [];
  window.dash = {
    colors: dark ? ['#338ced', '#e76624', '#00a888', '#d28e05'] : ['#257de0', '#f47230', '#00b894', '#f2a600'],
    data(id) {
      if (calcs[id]) { const c = calcs[id]; return {status: 'ok', data: c.fn(...c.inputs.map((i) => parsed[i] || []))}; }
      const rows = parsed[id]; if (!rows) return {status: 'error', data: [], message: 'missing'};
      return {status: 'ok', data: rows, columns: rows.columns};
    },
    calc(id, spec) { calcs[id] = spec; },
    draw(name, fn) { window.__draws.push([name, fn]); },
    onData(fn) { fn(); }, params: () => ({}), setParams() {}, setLink() {},
  };
  const root = document.getElementById('dash-root');
  root.innerHTML = body;
  for (const s of root.querySelectorAll('script')) {
    try { new Function(s.textContent)(); } catch (e) { console.error('script threw: ' + e.message); }
  }
  for (let pass = 0; pass < 2; pass++) {   // twice: a drawing must leave one chart, not two
    for (const [name, fn] of window.__draws)
      for (const el of root.querySelectorAll(`[data-draw="${name}"]`)) {
        try { fn(el); } catch (e) { console.error(`draw ${name} threw: ${e.message}`); }
      }
  }
}"""

with sync_playwright() as pw:
    b = pw.chromium.launch()
    p = b.new_page(viewport={"width": width, "height": 900}, device_scale_factor=1)
    errs = []
    p.on("pageerror", lambda e: errs.append("pageerror: " + str(e)))
    p.on("console", lambda m: errs.append(m.text) if m.type == "error" else None)
    p.set_content(shell, wait_until="networkidle")
    p.evaluate(MOUNT, {"raw": raw, "body": body, "dark": dark})
    p.wait_for_timeout(400)
    rect = p.locator('[data-draw="c-speed"] svg rect').last
    try:
        bb = rect.bounding_box()
        p.mouse.move(bb["x"] + bb["width"] * 0.62, bb["y"] + bb["height"] / 2)
        p.wait_for_timeout(150)
    except Exception as e:
        errs.append("hover: " + str(e))
    print(p.evaluate("""() => [...document.querySelectorAll('.chart')].map(c => `${c.dataset.draw}:${c.querySelectorAll('svg').length}`).join(' ')"""))
    print("tooltip:", p.evaluate("""() => { const t = document.querySelector('[data-draw="c-speed"] .tip'); return t ? [t.style.opacity, t.style.left, t.textContent] : 'none'; }"""))
    print("too wide:", p.evaluate("""() => [...document.querySelectorAll('#dash-root *')].filter(e => e.getBoundingClientRect().right > innerWidth + 1).slice(0, 5).map(e => e.tagName + '.' + (e.className.baseVal ?? e.className) + ' right=' + Math.round(e.getBoundingClientRect().right) + ' vw=' + innerWidth)"""))
    p.screenshot(path=out, full_page=True)
    print("ERRORS:\n" + "\n".join(errs) if errs else "no errors")
    b.close()
