// Horned Girl — build, render and export.
// usage: node build.mjs [script.forma] [outdir]
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join, basename } from "node:path";
import { loadForma } from "../../lib/index.mjs";

const script = process.argv[2] ?? new URL("./horned_girl.forma", import.meta.url).pathname;
const outDir = process.argv[3] ?? new URL("./out/", import.meta.url).pathname;
mkdirSync(outDir, { recursive: true });

const engine = await loadForma();
const s = engine.createSession();
const obs = s.eval(readFileSync(script, "utf-8"), { strict: true });
console.log(obs.text);
if (!obs.ok) process.exit(1);

const base = basename(script, ".forma");
const views = ["quad", "front", "iso", "right", "left", "back", "top"];
for (const v of views) {
  writeFileSync(join(outDir, `${base}_${v}.png`), s.exportViewPngBytes({ scene: true, view: v, size: 1200 }));
}
writeFileSync(join(outDir, `${base}.glb`), s.exportSceneBytes());
writeFileSync(join(outDir, `${base}.svg`), s.exportSceneSvg());
console.log(`wrote ${outDir}${base}.{glb,svg} + ${views.length} PNG views`);
