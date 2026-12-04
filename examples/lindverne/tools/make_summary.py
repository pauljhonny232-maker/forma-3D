#!/usr/bin/env python3
"""
Builds out/Lindverne_Resumen.html — a MINIMAL one-file page:
only the summary + a direct download button for the model.

The .glb travels embedded (base64) so the file is self-contained and the
button works offline, with no server.

Usage: python3 tools/make_summary.py
"""
import base64, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
GLB = os.path.join(ROOT, "out", "lindverne.glb")
OUT = os.path.join(ROOT, "out", "Lindverne_Resumen.html")

if not os.path.exists(GLB):
    sys.exit(f"missing {GLB}")

with open(GLB, "rb") as fh:
    raw = fh.read()
glb64 = base64.b64encode(raw).decode("ascii")
mb = len(raw) / 1e6

page = f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Lindverne — resumen</title>
<style>
  :root {{ --ink:#171a21; --mut:#5f6774; --line:#e4e7ec; --accent:#8a4b33; }}
  * {{ box-sizing:border-box; }}
  body {{ margin:0; background:#fbfaf8; color:var(--ink);
    font:16px/1.6 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,Roboto,sans-serif; }}
  .wrap {{ max-width:720px; margin:0 auto; padding:56px 24px 80px; }}
  h1 {{ font-size:34px; line-height:1.15; margin:0 0 6px; letter-spacing:-.6px; }}
  .sub {{ color:var(--mut); font-size:15px; margin-bottom:26px; }}
  .card {{ background:#fff; border:1px solid var(--line); border-radius:16px;
    padding:26px 28px; margin-bottom:22px; box-shadow:0 1px 3px rgba(0,0,0,.04); }}
  .stats {{ display:grid; grid-template-columns:repeat(auto-fit,minmax(110px,1fr));
    gap:14px; margin:0; }}
  .stat b {{ display:block; font-size:22px; letter-spacing:-.4px; }}
  .stat span {{ font-size:12px; color:var(--mut); text-transform:uppercase;
    letter-spacing:.07em; }}
  h2 {{ font-size:13px; text-transform:uppercase; letter-spacing:.09em;
    color:var(--mut); margin:0 0 14px; font-weight:700; }}
  ul {{ margin:0; padding-left:20px; }}
  li {{ margin:7px 0; }}
  code {{ background:#eef1f4; padding:1.5px 5px; border-radius:5px; font-size:.87em;
    font-family:ui-monospace,SFMono-Regular,Menlo,monospace; }}
  .cta {{ text-align:center; background:#fff; border:2px solid var(--ink);
    border-radius:16px; padding:30px 26px; margin:30px 0 24px; }}
  .cta p {{ margin:0 0 18px; font-size:14.5px; color:var(--mut); }}
  a.btn {{ display:inline-block; background:var(--ink); color:#fff; text-decoration:none;
    font-weight:700; font-size:16px; padding:15px 34px; border-radius:11px;
    letter-spacing:.01em; }}
  a.btn:hover {{ background:#000; }}
  a.btn:active {{ transform:translateY(1px); }}
  .hint {{ font-size:12.5px; color:var(--mut); margin-top:14px; }}
  .next li {{ color:var(--ink); }}
  footer {{ margin-top:34px; font-size:12.5px; color:var(--mut); text-align:center; }}
</style></head>
<body><div class="wrap">

  <h1>Lindverne Sunbringer</h1>
  <div class="sub">Modelo 3D paramétrico · listo para continuar en Blender</div>

  <div class="card">
    <div class="stats">
      <div class="stat"><b>165</b><span>piezas</span></div>
      <div class="stat"><b>36.581</b><span>caras</span></div>
      <div class="stat"><b>1.79 m</b><span>estatura</span></div>
      <div class="stat"><b>0</b><span>errores</span></div>
    </div>
  </div>

  <div class="card">
    <h2>Qué está hecho</h2>
    <ul>
      <li><b>Proporciones medidas</b> del arte original: cintura 1.02 · hombro 1.395 ·
          barbilla 1.478 · ojos 1.552 · coronilla 1.752.</li>
      <li><b>Cara anime</b>: cráneo con placa facial plana y ojos/iris/pestañas/boca
          como capas planas, no esferas pegadas.</li>
      <li><b>Pelo</b>: masa interior + 9 mechones con onda, flequillo de puntas,
          ahoge, corona de cuernos negros con gemas y banda dorada.</li>
      <li><b>Vestuario completo</b>: abrigo camel con solapas, suéter acanalado,
          falda plisada de cuadros, bufanda con lazo, botas con borrego y tacón
          plateado, bolso y croissant.</li>
      <li>Todas las piezas <b>cerradas</b> (<code>WT=ok NM=0</code>).</li>
    </ul>
  </div>

  <div class="cta">
    <p>El modelo va dentro de este mismo archivo (165 objetos con nombres y materiales).</p>
    <a class="btn" id="dl" download="lindverne.glb" href="#">⬇ &nbsp;Descargar modelo .glb</a>
    <div class="hint">{mb:.1f} MB · se abre en Blender con <code>File ▸ Import ▸ glTF 2.0</code></div>
  </div>

  <div class="card next">
    <h2>Siguiente paso en Blender</h2>
    <ul>
      <li>Importar y agrupar en colecciones (cara / pelo / ropa / accesorios).</li>
      <li>Unir el cuerpo y remallar (<code>Voxel 0.004</code>) para tener una malla continua.</li>
      <li>Subdividir cabeza y prendas; después esculpir cara y manos.</li>
      <li>Pelo a curvas Bézier, ropa con cloth sim, luego rig y expresiones.</li>
    </ul>
  </div>

  <footer>
    Personaje de HoYoverse (<em>Zenless Zone Zero</em>). Geometría original generada por código.
  </footer>
</div>

<script type="application/octet-stream" id="glbdata">{glb64}</script>
<script>
(function () {{
  var raw = document.getElementById("glbdata").textContent.trim();
  var bin = atob(raw);
  var buf = new Uint8Array(bin.length);
  for (var i = 0; i < bin.length; i++) buf[i] = bin.charCodeAt(i);
  var a = document.getElementById("dl");
  a.href = URL.createObjectURL(new Blob([buf], {{ type: "model/gltf-binary" }}));
  a.addEventListener("click", function () {{
    if (a.dataset.busy) return;
    a.dataset.busy = "1";
    var t = a.textContent;
    a.textContent = "Descargando…";
    setTimeout(function () {{ a.textContent = t; delete a.dataset.busy; }}, 2500);
  }});
}})();
</script>
</body></html>
"""

with open(OUT, "w", encoding="utf-8") as fh:
    fh.write(page)
print(f"wrote {OUT} ({os.path.getsize(OUT)/1e6:.1f} MB)")
