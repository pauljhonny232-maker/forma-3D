// Build a subset of src/*.forma files and render views.
// usage: node check.mjs outdir view1,view2 file1 forma-marker ...
import { readFileSync, writeFileSync, mkdirSync } from "node:fs";
import { join } from "node:path";
import { loadForma } from "../../lib/index.mjs";
const [, , outDir, viewArg, ...files] = process.argv;
const code = files.map((f) => readFileSync(f, "utf-8")).join("\n");
mkdirSync(outDir, { recursive: true });
const engine = await loadForma();
const s = engine.createSession();
const obs = s.eval(code, { strict: true });
console.log(obs.text);
if (!obs.ok) process.exit(1);
for (const v of viewArg.split(",")) {
  writeFileSync(join(outDir, `view_${v}.png`), s.exportViewPngBytes({ scene: true, view: v, size: 900 }));
}
