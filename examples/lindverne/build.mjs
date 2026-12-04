// Lindverne Sunbringer — build from the generated sources.
// usage: node build.mjs [outdir]
import { readFileSync, writeFileSync, mkdirSync, readdirSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";
import { loadForma } from "../../lib/index.mjs";

const here = dirname(fileURLToPath(import.meta.url));
const outDir = process.argv[2] ?? join(here, "out");
mkdirSync(outDir, { recursive: true });

const srcDir = join(here, "src");
const files = readdirSync(srcDir).filter((f) => f.endsWith(".forma")).sort();
const code = files.map((f) => readFileSync(join(srcDir, f), "utf-8")).join("\n");
writeFileSync(join(outDir, "lindverne.forma"), code);

const engine = await loadForma();
const s = engine.createSession();
const obs = s.eval(code, { strict: true });
console.log(obs.text);
if (!obs.ok) process.exit(1);

const views = ["quad", "front", "iso", "left", "back", "top"];
for (const v of views) {
  writeFileSync(join(outDir, `lindverne_${v}.png`),
    s.exportViewPngBytes({ scene: true, view: v, size: 1400 }));
}
writeFileSync(join(outDir, "lindverne.glb"), s.exportSceneBytes());
writeFileSync(join(outDir, "lindverne.svg"), s.exportSceneSvg());
console.log(`built ${files.length} source files -> ${outDir}`);
