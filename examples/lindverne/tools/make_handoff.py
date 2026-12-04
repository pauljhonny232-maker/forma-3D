#!/usr/bin/env python3
"""
Builds ONE self-contained HTML file for handoff:

    out/Lindverne_Handoff.html

It contains, inlined so the single file works anywhere with no internet:
  * the full handoff document (markdown -> html),
  * the comparison sheet as a base64 PNG,
  * the model itself (out/lindverne.glb) as base64, exposed through a
    "download .glb" button, so a Blender-capable chat gets the model too.

Usage:  python3 tools/make_handoff.py
"""
import base64, html, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
MD = os.path.join(ROOT, "HANDOFF_BLENDER.md")
GLB = os.path.join(ROOT, "out", "lindverne.glb")
HERO = os.path.join(ROOT, "out", "lindverne_hero.png")
OUT = os.path.join(ROOT, "out", "Lindverne_Handoff.html")


# ---------------------------------------------------------------- inline md
def inline(text):
    t = html.escape(text)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"\[([^\]]+)\]\(([^)]+)\)", r'<a href="\2">\1</a>', t)
    return t


def md_to_html(md):
    lines = md.split("\n")
    out, i = [], 0
    toc = []

    def flush_list(tag, items):
        if items:
            out.append(f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in items) + f"</{tag}>")

    while i < len(lines):
        raw = lines[i]
        line = raw.rstrip()
        stripped = line.strip()

        # fenced code
        if stripped.startswith("```"):
            i += 1
            buf = []
            while i < len(lines) and not lines[i].strip().startswith("```"):
                buf.append(lines[i])
                i += 1
            i += 1
            out.append("<pre><code>" + html.escape("\n".join(buf)) + "</code></pre>")
            continue

        # table
        if stripped.startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            head = [c.strip() for c in stripped.strip("|").split("|")]
            i += 2
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
                i += 1
            t = "<table><thead><tr>" + "".join(f"<th>{inline(c)}</th>" for c in head) + "</tr></thead><tbody>"
            for r in rows:
                t += "<tr>" + "".join(f"<td>{inline(c)}</td>" for c in r) + "</tr>"
            out.append(t + "</tbody></table>")
            continue

        # headings
        m = re.match(r"^(#{1,4})\s+(.*)$", stripped)
        if m:
            lvl = len(m.group(1))
            txt = m.group(2)
            anchor = re.sub(r"[^a-z0-9]+", "-", txt.lower()).strip("-")
            if lvl == 2:
                toc.append((anchor, txt))
            out.append(f'<h{lvl} id="{anchor}">{inline(txt)}</h{lvl}>')
            i += 1
            continue

        # horizontal rule
        if stripped == "---":
            out.append("<hr>")
            i += 1
            continue

        # blockquote
        if stripped.startswith(">"):
            buf = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                buf.append(lines[i].strip().lstrip(">").strip())
                i += 1
            out.append("<blockquote>" + inline(" ".join(buf)) + "</blockquote>")
            continue

        # lists
        if re.match(r"^\s*[-*]\s+", line):
            items = []
            while i < len(lines) and re.match(r"^\s*[-*]\s+", lines[i]):
                items.append(re.sub(r"^\s*[-*]\s+", "", lines[i]).strip())
                i += 1
            flush_list("ul", items)
            continue
        if re.match(r"^\s*\d+\.\s+", line):
            items = []
            while i < len(lines) and re.match(r"^\s*\d+\.\s+", lines[i]):
                items.append(re.sub(r"^\s*\d+\.\s+", "", lines[i]).strip())
                i += 1
            flush_list("ol", items)
            continue

        # paragraph
        if stripped:
            buf = [stripped]
            i += 1
            while i < len(lines) and lines[i].strip() and not re.match(
                r"^\s*([-*]\s|\d+\.\s|#{1,4}\s|\||>|```)", lines[i]
            ) and lines[i].strip() != "---":
                buf.append(lines[i].strip())
                i += 1
            out.append("<p>" + inline(" ".join(buf)) + "</p>")
            continue

        i += 1

    return "\n".join(out), toc


def b64(path):
    with open(path, "rb") as fh:
        return base64.b64encode(fh.read()).decode("ascii")


def main():
    for p in (MD, GLB, HERO):
        if not os.path.exists(p):
            sys.exit(f"missing input: {p}")

    body, toc = md_to_html(open(MD, encoding="utf-8").read())
    glb_b64 = b64(GLB)
    hero_b64 = b64(HERO)
    glb_mb = os.path.getsize(GLB) / 1e6

    nav = "".join(f'<a href="#{a}">{html.escape(t)}</a>' for a, t in toc)

    page = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lindverne Sunbringer — Handoff a Blender</title>
<style>
  :root {{ --ink:#171a21; --mut:#5a6270; --line:#e2e5ea; --accent:#7a4b3a; --bg:#fbfaf8; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:var(--bg); color:var(--ink);
    font:16px/1.65 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif; }}
  .wrap {{ max-width:900px; margin:0 auto; padding:48px 24px 96px; }}
  header.top {{ border-bottom:3px solid var(--ink); padding-bottom:24px; margin-bottom:8px; }}
  h1 {{ font-size:38px; line-height:1.1; margin:0 0 10px; letter-spacing:-.5px; }}
  .sub {{ color:var(--mut); font-size:15px; }}
  .badges {{ display:flex; gap:8px; flex-wrap:wrap; margin:18px 0 0; }}
  .badge {{ font-size:12.5px; font-weight:600; padding:5px 11px; border-radius:999px;
    background:#eef1f4; color:#39424f; }}
  .badge.ok {{ background:#e6f4ea; color:#1e6b34; }}
  .dl {{ display:flex; gap:14px; align-items:center; flex-wrap:wrap;
    background:#fff; border:1px solid var(--line); border-radius:14px;
    padding:18px 20px; margin:26px 0 34px; box-shadow:0 1px 2px rgba(0,0,0,.04); }}
  .dl .txt {{ flex:1 1 260px; font-size:14px; color:var(--mut); }}
  .dl .txt strong {{ color:var(--ink); display:block; font-size:15px; margin-bottom:3px; }}
  a.btn {{ background:var(--ink); color:#fff; text-decoration:none; font-weight:600;
    font-size:14.5px; padding:12px 22px; border-radius:10px; white-space:nowrap; }}
  a.btn:hover {{ background:#000; }}
  figure {{ margin:0 0 34px; }}
  figure img {{ width:100%; border-radius:14px; border:1px solid var(--line); display:block; }}
  figcaption {{ font-size:13px; color:var(--mut); margin-top:8px; text-align:center; }}
  nav.toc {{ background:#fff; border:1px solid var(--line); border-radius:14px;
    padding:16px 20px; margin-bottom:34px; }}
  nav.toc b {{ font-size:12px; letter-spacing:.08em; text-transform:uppercase; color:var(--mut); }}
  nav.toc a {{ display:inline-block; font-size:13.5px; color:var(--accent);
    text-decoration:none; margin:6px 14px 0 0; }}
  nav.toc a:hover {{ text-decoration:underline; }}
  h2 {{ font-size:25px; margin:44px 0 12px; padding-top:8px; letter-spacing:-.3px; }}
  h3 {{ font-size:18.5px; margin:26px 0 8px; }}
  h4 {{ font-size:16px; margin:20px 0 6px; }}
  p {{ margin:11px 0; }}
  ul,ol {{ margin:11px 0; padding-left:24px; }}
  li {{ margin:5px 0; }}
  code {{ background:#eef1f4; padding:1.5px 5px; border-radius:5px;
    font:.88em ui-monospace,SFMono-Regular,Menlo,monospace; }}
  pre {{ background:#1c2027; color:#e6e9ef; padding:16px 18px; border-radius:11px;
    overflow:auto; font-size:13px; line-height:1.55; }}
  pre code {{ background:none; padding:0; color:inherit; }}
  table {{ width:100%; border-collapse:collapse; margin:16px 0; font-size:14.5px;
    background:#fff; border:1px solid var(--line); border-radius:10px; overflow:hidden; }}
  th {{ background:#f1f3f6; text-align:left; font-size:12.5px; letter-spacing:.05em;
    text-transform:uppercase; color:#4b5461; padding:10px 13px; }}
  td {{ padding:9px 13px; border-top:1px solid var(--line); vertical-align:top; }}
  tr:nth-child(even) td {{ background:#fcfcfd; }}
  blockquote {{ margin:16px 0; padding:13px 18px; background:#f4f1ed;
    border-left:4px solid var(--accent); border-radius:0 9px 9px 0; }}
  hr {{ border:0; border-top:1px solid var(--line); margin:34px 0; }}
  a {{ color:var(--accent); }}
  footer {{ margin-top:56px; padding-top:22px; border-top:1px solid var(--line);
    font-size:13px; color:var(--mut); }}
  @media print {{ body {{ background:#fff; }} .dl,nav.toc {{ display:none; }} }}
</style></head>
<body><div class="wrap">

<header class="top">
  <h1>Lindverne Sunbringer</h1>
  <div class="sub">Traspaso de modelo 3D paramétrico → Blender · calidad anime AAA</div>
  <div class="badges">
    <span class="badge ok">165 piezas</span>
    <span class="badge ok">36.581 caras</span>
    <span class="badge ok">WT=ok NM=0</span>
    <span class="badge">1.79 m</span>
    <span class="badge">rama arena/13e5f190-forma-3d</span>
    <span class="badge">commit 750696d</span>
  </div>
</header>

<div class="dl">
  <div class="txt">
    <strong>El modelo, dentro de este mismo archivo</strong>
    Botón para guardar <code>lindverne.glb</code> ({glb_mb:.1f} MB, 165 objetos
    nombrados con materiales). Se importa en Blender con
    <code>File ▸ Import ▸ glTF 2.0</code>; 1 unidad = 1 metro.
  </div>
  <a class="btn" id="dl" download="lindverne.glb" href="#">Descargar .glb</a>
</div>

<figure>
  <img alt="Comparativa: arte original, frontal, 3/4 y espalda"
       src="data:image/png;base64,{hero_b64}">
  <figcaption>Arte original ‖ render frontal ‖ 3/4 ‖ espalda</figcaption>
</figure>

<nav class="toc"><b>Contenido</b><br>{nav}</nav>

{body}

<footer>
  Documento generado desde <code>examples/lindverne/HANDOFF_BLENDER.md</code> con
  <code>tools/make_handoff.py</code>. El personaje Lindverne Sunbringer pertenece
  a HoYoverse (<em>Zenless Zone Zero</em>); este material es geometría original
  generada por código con fines de estudio técnico.
</footer>

<script type="application/octet-stream" id="glbdata">{glb_b64}</script>
<script>
(function () {{
  var raw = document.getElementById("glbdata").textContent.trim();
  var bin = atob(raw);
  var buf = new Uint8Array(bin.length);
  for (var i = 0; i < bin.length; i++) buf[i] = bin.charCodeAt(i);
  var url = URL.createObjectURL(new Blob([buf], {{ type: "model/gltf-binary" }}));
  var a = document.getElementById("dl");
  a.href = url;
  a.addEventListener("click", function () {{
    a.textContent = "Descargando…";
    setTimeout(function () {{ a.textContent = "Descargar .glb"; }}, 2500);
  }});
}})();
</script>
</div></body></html>
"""
    with open(OUT, "w", encoding="utf-8") as fh:
        fh.write(page)
    print(f"wrote {OUT}  ({os.path.getsize(OUT)/1e6:.1f} MB)")


if __name__ == "__main__":
    main()
