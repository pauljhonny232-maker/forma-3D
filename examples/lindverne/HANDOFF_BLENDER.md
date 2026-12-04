# Handoff — Lindverne Sunbringer (Forma → Blender)

Documento de traspaso para continuar el trabajo en **otro chat con acceso a
Blender**. Contiene el estado exacto, las medidas, las decisiones de modelado,
los errores ya pagados y el plan concreto para saltar de "figura paramétrica"
a "personaje anime AAA".

- **Repo:** `pauljhonny232-maker/forma-3D`
- **Rama:** `arena/13e5f190-forma-3d` (activa)
- **Último commit con el modelo bueno:** `d2f03c7`
- **Carpeta de trabajo:** `examples/lindverne/`
- **Estado:** ✅ compila limpio — `OK parts=165`, todas las piezas `WT=ok NM=0`

---

## 1. Qué hay hoy

| Archivo | Rol |
|---|---|
| `src/01_head.forma` | cráneo, cara, ojos, cejas, boca, orejas — **generado** |
| `src/02_hair.forma` | pelo, flequillo, cuernos, banda dorada, lazo — **generado** |
| `src/03_body.forma` | piernas, botas, torso, suéter, falda, abrigo, brazos, bufanda, props — **generado** |
| `tools/gen_head.py` | generador de la cabeza (toda la matemática de la cara) |
| `tools/gen_hair.py` | generador del pelo/cuernos |
| `tools/gen_body.py` | generador del cuerpo/ropa |
| `build.mjs` | concatena `src/*.forma` → exporta GLB + PNG + SVG |
| `check.mjs` | iteración rápida: `node check.mjs <dir> "front,iso" <archivos…>` |
| `out/lindverne.glb` | **3.1 MB, 165 nodos nombrados** — este es el que se abre en Blender |
| `out/lindverne_hero.png` | hoja comparativa: arte original ‖ frontal ‖ 3/4 ‖ espalda |
| `lindverne.forma` | **obsoleto** (v1). Solo referencia histórica, no usar |
| `lindverne_model.zip` | paquete completo de la v3 |

### Métricas actuales

```
165 piezas · 36.581 caras · 37.937 vértices
  head  3.740 caras   (cráneo = 722)
  hair 15.707 caras   (8.587 en 37 mechones)
  body 17.134 caras   (abrigo = 790)
```

### Reconstruir desde cero

```bash
cd examples/lindverne
python3 tools/gen_head.py && python3 tools/gen_hair.py && python3 tools/gen_body.py
node build.mjs          # → out/lindverne.glb + png + svg
```

Visor en vivo: `python3 -m http.server 8000 --bind 0.0.0.0` desde
`examples/lindverne/` → `/viewer.html` (three.js con OrbitControls).

---

## 2. Medidas del personaje (la parte más valiosa)

Obtenidas midiendo la ilustración original (3000×4000) con máscaras de color
(piel / rojo / cuero / camel / crema) más una rejilla de 100 px.
Normalizadas a **1.79 m**. Escala todo el proyecto: no las cambies sin motivo.

| Punto | z (m) | Nota |
|---|---|---|
| planta | 0.000 | |
| tobillo | 0.100 | |
| caña de bota (arriba) | 0.360 | cuero |
| banda de borrego | 0.352–0.412 | |
| puño de punto | 0.408–0.482 | |
| rodilla | 0.470 | |
| bajo de falda | 0.790 | mini, mitad de muslo |
| horquilla | 0.830 | |
| cadera | 0.930 | |
| **cintura** | 1.020 | cinturón |
| busto | 1.240 | |
| hombro | 1.395 | |
| **barbilla** | 1.478 | |
| boca | 1.5055 | |
| **línea de ojos** | 1.552 | IPD 0.0745 |
| ceja | 1.576 | |
| **coronilla** | 1.752 | |
| puntas de cuernos | ~1.900 | |

Otras cotas: ancho de cara **0.142** · ojo **0.051 × 0.033** (más ancho que
alto, almendrado) · cadera 0.224 · hombros ~0.26 · pie 0.13.

### Paleta (RGB normalizado)

```
piel       0.995 0.885 0.840      pelo      0.968 0.972 0.988
piel sombra0.972 0.850 0.810      pelo sombra0.862 0.875 0.928
crema      0.945 0.925 0.885      camel     0.735 0.610 0.455
crema rib  0.905 0.885 0.845      camel osc 0.665 0.540 0.395
cuadros    0.415 0.310 0.275      camel luz 0.805 0.685 0.520
cuadros osc0.285 0.200 0.175      cuero     0.290 0.222 0.205
cuadros luz0.545 0.440 0.385      cuero osc 0.215 0.160 0.150
rojo       0.690 0.180 0.205      borrego  0.945 0.930 0.905
rojo osc   0.605 0.150 0.180      punto     0.470 0.410 0.400
oro        0.860 0.700 0.320      plata     0.760 0.755 0.760
cuerno     0.115 0.112 0.135  (metallic 0.85 · rough 0.22)
gema       0.850 0.140 0.340
```

---

## 3. Decisiones de modelado (por qué está así)

1. **Cara "anime 3D", no esferas pegadas.** El cráneo es un loft cuya mitad
   frontal es una **placa plana** (superelipse, exponente 10) para que los ojos
   se apoyen bien. Metí esferas en una cara elíptica y salieron "canicas
   flotantes": ese fue el error de la v2, no repetirlo.
2. **Ojos = decals planos.** Ojo, iris, brillo inferior, pupila, dos
   highlight, pestaña gruesa con *flick*, párpado inferior, ceja, boca, dientes,
   lengua, rubor: todo son polígonos 2D extruidos (`extrude2d`) apilados por
   capas de `lift`. Es lo que hace que se lean como anime.
3. **Pelo por mechones.** Masa interior curva (rellena huecos) + 9 mechones
   gruesos con onda en S + flequillo de puntas + *ahoge*. La v2 era una cortina
   porque cada mechón medía 0.086 de **radio** (ver errores).
4. **Ropa por capas con relieve.** `roll()` genera canales (punto del suéter:
   18; pliegues de falda: 16; borrego: 9) en vez de superficies lisas.
5. **Todo watertight.** El motor hace *rollback* si una pieza no es manifold;
   `strict:true` es la red de seguridad del pipeline.

---

## 4. Errores ya pagados (no repetir)

| Síntoma | Causa real | Solución |
|---|---|---|
| Piezas invisibles en el render | resultado de `extrude2d` sin asignar a variable | siempre `nombre = …` |
| Decals detrás de la cabeza | `rot(-90)` espeja la extrusión hacia −y | usar `rot(90,0,0)` |
| Mechones que se funden en una pared | `sweep(profile)` usa el ancho como **radio**, no diámetro | dividir el ancho pensado entre 2 |
| Rayas longitudinales | `smooth(N)` bajo | usar `smooth(150–180)` |
| Loft colapsa a huso | `subsurf(1)` sobre pocos anillos | sólo tras densificar mucho |
| `non-manifold result` al cortar | cortador más pequeño que la pieza | cortador más alto y sin bevel |
| Anillo hueco tras cortar la cabeza | el corte deja cáscara abierta | añadir relleno interior |
| `sweep self-intersects` | radio ≈ curvatura del arco | bajar radio |
| `solidify` falla | grosor > curvatura local | grosor ≤ 0.003 o `0.0` (sin cáscara) |
| `arc()` no existe | la función es `darc()` propia | definirla antes de usarla |
| Tartán como cruces gruesos | líneas > 0.001 m | bandas de 0.0014 |
| Tabla de anillos destruida | regex sobre `]` interno de listas anidadas | editar por nº de línea |

**Regla de oro del DSL:** `def` de una línea, sin `%`, helpers antes de usarse,
sin comprensiones anidadas, sin indexar tuplas dentro de `def`.

---

## 5. Qué NO puede hacer este motor (y por eso Blender)

El brief pedía cosas que Forma no tiene. Confirmado por auditoría del repo:
no hay `rig`, `bones`, `skinning`, `blendshapes`/morph targets, ni control de
luces/sombras/ray-tracing; el render es un rasterizado de estudio fijo.

| Pedido del brief | Estado |
|---|---|
| 50.000+ triángulos sólo cuerpo | ⚠️ 36.581 en total (hay que subir) |
| 1.000+ strands de pelo | ❌ 37 mechones |
| Hair particles + física | ❌ imposible aquí |
| Cloth simulation | ❌ imposible aquí |
| Face rig 52 blendshapes | ❌ imposible aquí |
| Body rig + IK | ❌ imposible aquí |
| Render 4K con ray tracing | ⚠️ exporta 4K (3840 px) pero sin RT ni DOF real |
| SSS, AO, outlines selectivos | ❌ no hay shaders |
| Texturas 4K + normal maps | ❌ sólo color/rough/metallic por material |

Todo eso **sí** es nativo de Blender. El GLB ya trae 165 objetos nombrados con
materiales, así que es un punto de partida limpio.

---

## 6. Plan en Blender (orden recomendado)

### Paso 0 — Importar
`File ▸ Import ▸ glTF 2.0` → `out/lindverne.glb`.
Escala: 1 unidad Blender = 1 m. El personaje mide 1.79 m; verificar con `N`.
Los 165 objetos llegan con nombre (`head`, `coat`, `skirt`, `bk0`…), lo que
permite trabajar por partes. Se recomienda agrupar en colecciones:
`CARA`, `PELO`, `ROPA`, `ACCESORIOS`.

### Paso 1 — Subir densidad (objetivo: 150k–300k tris)
- `head`: añadir modificador **Subdivision Surface** nivel 2 + `Shade Smooth`.
  El loft tiene 16 anillos × 96 segmentos, aguanta bien.
- `torso`, `legs`, `coat`, `skirt`: Subsurf 1–2 y luego `Remesh` suave si hace
  falta uniformidad para esculpir.
- Alternativa recomendada: **unir el cuerpo** (legs + torso + arms) y aplicar
  `Remesh (Voxel, 0.004)` + `Smooth` para tener una malla continua esculpible.
  Es el paso que convierte "piezas pegadas" en "un cuerpo".

### Paso 2 — Cara (el punto débil actual: 722 caras)
- Duplicar la cabeza, `Multiresolution` y esculpir: párpados con volumen,
  cuenca nasal, filtrum, labios con grosor real.
- **Rehacer los decals como geometría de superficie**: en lugar de planos,
  proyectar (`Shrinkwrap`) el contorno del ojo sobre la cara y hundirlo
  (`Inset` + `Solidify`) para lograr párpado superior con grosor.
- Alternativa rápida y muy efectiva: **ojos como esferas dentro de cuencas**
  talladas con `Boolean` — es como se hace en anime 3D real — y el iris como
  textura, no como geometría.

### Paso 3 — Pelo
- Convertir los 37 mechones a **curvas Bézier** (`Object ▸ Convert ▸ Curve`) y
  darles `Bevel` con perfil de mechón + `Taper`.
- Añadir **Geometry Nodes** de pelo: distribución en el cuero cabelludo,
  `Curve to Mesh`, grosor por punta.
- O directamente **particle hair** de Blender (más cercano al brief: "cientos
  de miles de hebras") con `Children` y `Clumping`.
- Añadir `Hair Dynamics` para viento.

### Paso 4 — Ropa
- `skirt` y `coat` → **Cloth modifier** con `Pin Group` en la cintura/hombros,
  colisión con el cuerpo, y simular unos frames para pliegues naturales.
- Añadir costuras con `Bevel` + `Solidify`, botones, y el patrón tartán como
  **textura procedural** (`Checker Texture` + `Wave`) en vez de geometría.
- El suéter: `Displacement` con textura de canalé.

### Paso 5 — Rig y expresiones
- `Rigify` → `Human (Meta-Rig)` → ajustar huesos a los landmarks de la tabla
  del punto 2 → `Generate Rig`.
- Skinning: `Automatic Weights`, corregir cara y manos a mano.
- **52 blendshapes**: crear `Shape Keys` base (ARKit) + drivers. Para
  parpadeo y labios basta con 12–16 bien hechos.
- Manos: las actuales son dedos sueltos tipo salchicha; remodelar con
  `Skin modifier` o esculpir. El brief prohíbe manos sin dedos.

### Paso 6 — Look final
- **Materiales PBR**: `Principled BSDF` con SSS en piel (`Subsurface Weight`
  0.15, radio rojizo), anisotropía en el pelo (`Anisotropic` 0.6 + tangente),
  `Sheen` en la lana, `Coat` en el cuero.
- **Cel-shading NPR**: `Shader to RGB` en EEVEE + `ColorRamp` de 3 pasos +
  `Diffuse BSDF` para el look anime con gradiente (no plano).
- **Outlines**: `Solidify` invertido + material *backface culling* negro, o
  `Freestyle` con grosor por distancia.
- **Iluminación 3 puntos**: key (area 45°, cálida), fill (suave, fría),
  rim (backlight fuerte para separar del fondo). Fondo con gradiente neutro.
- **Cámara**: 50–85 mm, a altura de ojos, DOF f/2.8 enfocado al rostro.
- **Render**: Cycles, 3840×2160, 256 samples + denoise, o EEVEE Next para
  iterar rápido.

### Paso 7 — Entregables
Turnaround 360° (12 frames), 5 expresiones (risa, sorpresa, enfado, tristeza,
concentración), idle (respiración + parpadeo), y el GLB final con
`Export ▸ glTF` incluyendo animaciones.

---

## 7. Prioridades si hay poco tiempo

1. **Cara**: párpados con volumen + ojos esféricos en cuenca (es lo que más
   rompe el efecto "muñeco").
2. **Pelo**: curvas con mechones finos, no mallas gruesas.
3. **Cuerpo continuo**: unir y remallar; elimina las costuras visibles entre
   piezas.
4. **Manos**: 5 dedos creíbles.
5. **Ropa**: pliegues por cloth sim en falda y abrigo.
6. Look (cel-shading + outlines + 3 puntos) — multiplica la percepción de
   calidad con poco coste.

---

## 8. Lo que NO hay que rehacer

- Las **medidas** del punto 2: están verificadas contra el arte.
- La **paleta**.
- La **construcción de la cara por capas planas**: es correcta conceptualmente;
  en Blender sólo hay que darle grosor y curvatura.
- El **diseño del vestuario**: ya está identificado pieza por pieza y es fiel
  (abrigo camel con solapas, suéter acanalado, falda plisada de cuadros,
  bufanda con lazo, botas con borrego y tacón plateado, bolso, croissant).
- La **composición de la hoja comparativa** (`out/lindverne_hero.png`).

---

## 9. Cómo retomar el hilo en el chat nuevo

Pega esto tal cual:

> Tengo un modelo 3D en `examples/lindverne/out/lindverne.glb` (165 piezas,
> 36.581 caras, personaje anime de 1.79 m) generado con un motor paramétrico.
> Quiero llevarlo a calidad AAA en Blender siguiendo el plan de
> `examples/lindverne/HANDOFF_BLENDER.md`. Empieza por el Paso 0 y 1
> (importar, agrupar en colecciones, unir el cuerpo y remallar), y avísame
> antes de tocar la cara. Adjunto el GLB y el documento.
