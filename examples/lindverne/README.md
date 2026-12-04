# Lindverne Sunbringer — figura 3D paramétrica (Forma-Pipe)

Réplica en 3D de **Lindverne Sunbringer** (*Zenless Zone Zero*), reconstruida a
partir de la ilustración de referencia midiendo las proporciones pixel a pixel.

Todo es geometría paramétrica de **Forma**: no hay mallas externas ni Blender.
La versión actual son **165 piezas** cerradas (*watertight*, `NM=0`) repartidas
en 3 archivos fuente generados por script.

![Referencia vs frontal, 3/4 y espalda](out/lindverne_hero.png)

## Cómo se construyó (v3)

La v1 (primas pegadas) y la v2 (lofts sueltos) no daban el personaje. Esta
versión parte de tres decisiones de modelado:

1. **Medición antes de modelar.** Se midió la ilustración con máscaras de color
   (piel, rojo, cuero, camel, crema) y una rejilla de 100 px sobre el original
   de 3000×4000 para obtener las alturas reales, normalizadas a 1.79 m:
   planta 0.00 · tobillo 0.10 · caña de bota 0.36 · rodilla 0.47 · bajo falda
   0.79 · cadera 0.93 · cintura 1.02 · busto 1.24 · hombro 1.395 · barbilla
   1.478 · línea de ojos 1.552 · coronilla 1.752 · puntas de cuernos 1.90.
2. **Cara "anime 3D", no esferas pegadas.** El cráneo es un loft cuya mitad
   frontal es una **placa plana** (superelipse) donde se apoyan los ojos. Los
   ojos, iris, brillos, pestañas, cejas, boca y colmillos son **decalcomanías
   planas extruidas** (`extrude2d`) apiladas por capas, no bolitas: así el ojo
   se lee como en el arte y no como una canica.
3. **Pelo por mechones, no por cortina.** Debajo hay una masa interior curva
   que da volumen; encima, 9 mechones gruesos con onda en S, más flequillo de
   puntas y mechones que enmarcan la cara.

## Qué se modeló (diseño canónico)

| Elemento | Detalle |
|---|---|
| **Cuernos** | Corona de cuernos negros facetados, tres puntas por lado (delantera grande, media y prong corto), placas en la raíz y **gemas rojo-magenta**; banda dorada sobre la línea del pelo |
| **Pelo** | Blanco plateado, largo y ondulado hasta la cadera, flequillo de puntas, mechones laterales, *ahoge* y **lazo rojo** detrás del cuerno izquierdo |
| **Ojos** | Heterocromía: **derecho dorado / izquierdo azul**; pestaña gruesa con *flick*, dos brillos por ojo, colmillo al sonreír, rubor |
| **Bufanda** | Roja de punto con **lazo al cuello** y cola larga |
| **Abrigo** | Camel oversize y abierto, con **solapas** notched, ribete en el borde y cuello alto |
| **Suéter** | Crema acanalado (18 canales), cuello y bajo con elástico |
| **Falda** | Mini plisada de **cuadros** marrones: 16 pliegues de cuchillo + bandas tartán tejidas + capa interior |
| **Extras** | Cinturón negro con hebilla, collar con cruz, **bolso bandolera**, bolsa de papel con **croissant**, pendientes rojos, botas slouchy con **borrego blanco**, puño de punto y **tacón + puntera plateados** |

## Cómo visualizarlo

**1. Visor interactivo (three.js, sin instalar nada)**

```bash
cd examples/lindverne
python3 -m http.server 8001 --bind 0.0.0.0
# abre http://localhost:8001/  (redirige al visor)
```

**2. Renders listos** — `out/lindverne_quad.png` (4 vistas),
`out/lindverne_front.png`, `out/lindverne_iso.png`, `out/lindverne_back.png`,
`out/lindverne_left.png`, `out/lindverne_top.png`, y la hoja comparativa
`out/lindverne_hero.png` (referencia al lado del render).

**3. GLB en cualquier visor 3D** — `out/lindverne.glb` (3.7 MB) se abre en el
Visor 3D de Windows, Vista Previa de macOS, Blender (glTF),
<https://gltf-viewer.donmccurdy.com> o con `<model-viewer>`.

**4. SVG vectorial** — `out/lindverne.svg` (plano acotado de las piezas).

## Reconstruir el modelo

```bash
cd examples/lindverne
python3 tools/gen_head.py     # -> src/01_head.forma
python3 tools/gen_hair.py     # -> src/02_hair.forma
python3 tools/gen_body.py     # -> src/03_body.forma
node build.mjs                # concatena src/*.forma y escribe out/*
```

Salida esperada: `OK […] parts=165`.

### Organización del código

```
src/01_head.forma   cráneo, cara, ojos, boca, orejas
src/02_hair.forma   pelo, flequillo, cuernos, banda dorada, lazo
src/03_body.forma   piernas, botas, torso, suéter, falda, abrigo, brazos, bufanda, props
tools/gen_*.py      generadores (toda la matemática de curvas vive aquí)
build.mjs           concatena y exporta PNG/GLB/SVG
check.mjs           iteración rápida: node check.mjs <dir> "front,iso" <archivos...>
```

Los `.forma` de `src/` son **salida generada**; para cambiar formas hay que
editar los scripts de `tools/`. El archivo monolítico `lindverne.forma` (v1) se
conserva solo como referencia histórica.

## Licencia / créditos

El personaje **Lindverne Sunbringer** y su diseño pertenecen a **HoYoverse**
(*Zenless Zone Zero*). Este repositorio contiene únicamente geometría original
generada por código con fines de estudio y demostración técnica de Forma; no
incluye ningún recurso extraído del juego.
