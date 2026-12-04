# Lindverne Sunbringer — resumen del trabajo (para pasar a otro chat)

Personaje: **Lindverne Sunbringer** (*Zenless Zone Zero*, HoYoverse), replicado a
partir de una ilustración de referencia. Hecho con **Forma**, un motor 3D
paramétrico por código (sin Blender). Todo el modelo es geometría original
generada por script.

**Estado actual: ✅ compila limpio — `OK parts=165`, todas las piezas
`WT=ok NM=0` (cerradas, sin errores).**

---

## 1. Cómo conseguir el modelo (sin subir archivos)

El modelo ya está publicado en el repositorio. El chat nuevo puede descargarlo
directamente:

**GLB del modelo (3.1 MB, 165 objetos con nombres y materiales):**
```
https://raw.githubusercontent.com/pauljhonny232-maker/forma-3D/arena/13e5f190-forma-3d/examples/lindverne/out/lindverne.glb
```

**Documento técnico completo (plan de Blender, medidas, errores a evitar):**
```
https://raw.githubusercontent.com/pauljhonny232-maker/forma-3D/arena/13e5f190-forma-3d/examples/lindverne/HANDOFF_BLENDER.md
```

**Hoja comparativa (arte original ‖ frontal ‖ 3/4 ‖ espalda):**
```
https://raw.githubusercontent.com/pauljhonny232-maker/forma-3D/arena/13e5f190-forma-3d/examples/lindverne/out/lindverne_hero.png
```

Repo: `pauljhonny232-maker/forma-3D` · rama `arena/13e5f190-forma-3d`

En Blender: `File ▸ Import ▸ glTF 2.0`. Escala 1 unidad = 1 metro (mide 1.79 m).

---

## 2. Métricas del modelo

```
165 piezas · 36.581 caras · 37.937 vértices · todas watertight
  cabeza  3.740 caras   (cráneo = 722)
  pelo   15.707 caras   (8.587 repartidas en 37 mechones)
  cuerpo 17.134 caras   (abrigo = 790)
```

Las piezas llegan a Blender con nombre propio (`head`, `coat`, `skirt`, `bk0`…),
lo que permite trabajarlas por separado y agruparlas en colecciones.

---

## 3. Medidas del personaje (lo más valioso del trabajo)

Obtenidas midiendo la ilustración original (3000×4000 px) con máscaras de color
(piel / rojo / cuero / camel / crema) y una rejilla de 100 px. Normalizadas a
**1.79 m**. Son la base de todo; no cambiarlas sin motivo.

| Punto | z (m) |
|---|---|
| planta | 0.000 |
| tobillo | 0.100 |
| caña de bota (arriba) | 0.360 |
| banda de borrego | 0.352–0.412 |
| puño de punto | 0.408–0.482 |
| rodilla | 0.470 |
| bajo de falda | 0.790 |
| horquilla | 0.830 |
| cadera | 0.930 |
| **cintura** | 1.020 |
| busto | 1.240 |
| hombro | 1.395 |
| **barbilla** | 1.478 |
| boca | 1.5055 |
| **línea de ojos** | 1.552 (IPD 0.0745) |
| ceja | 1.576 |
| **coronilla** | 1.752 |
| puntas de cuernos | ~1.900 |

Otras cotas: ancho de cara **0.142** · ojo **0.051 × 0.033** (almendrado, más
ancho que alto) · cadera 0.224 · hombros ~0.26 · pie 0.13.

### Paleta (RGB normalizado)

```
piel        0.995 0.885 0.840
piel sombra 0.972 0.850 0.810
pelo        0.968 0.972 0.988
pelo sombra 0.862 0.875 0.928
crema       0.945 0.925 0.885
crema canalé0.905 0.885 0.845
camel       0.735 0.610 0.455
camel oscuro0.665 0.540 0.395
camel claro 0.805 0.685 0.520
cuadros     0.415 0.310 0.275
cuadros osc 0.285 0.200 0.175
cuadros luz 0.545 0.440 0.385
rojo        0.690 0.180 0.205
rojo oscuro 0.605 0.150 0.180
cuero       0.290 0.222 0.205
cuero oscuro0.215 0.160 0.150
borrego     0.945 0.930 0.905
punto gris  0.470 0.410 0.400
oro         0.860 0.700 0.320
plata       0.760 0.755 0.760
cuerno      0.115 0.112 0.135  (metallic 0.85 · roughness 0.22)
gema        0.850 0.140 0.340
```

---

## 4. Decisiones de modelado (por qué está así)

1. **Cara anime 3D, no esferas pegadas.** El cráneo es un loft cuya mitad
   frontal es una **placa plana** (superelipse, exponente 10) para que los ojos
   se apoyen bien. Poner esferas en una cara elíptica produce "canicas
   flotantes": fue el error de la versión anterior y no hay que repetirlo.
2. **Ojos como capas planas.** Ojo, iris, brillo inferior, pupila, dos
   highlights, pestaña gruesa con *flick*, párpado inferior, ceja, boca,
   dientes, lengua y rubor son polígonos 2D extruidos apilados. Es lo que hace
   que se lean como anime.
3. **Pelo por mechones.** Masa interior curva (rellena huecos entre mechones) +
   9 mechones gruesos con onda en S + flequillo de puntas + *ahoge*.
4. **Ropa con relieve.** `roll()` genera canales y pliegues (punto del suéter:
   18 canales; falda: 16 pliegues; borrego: 9) en lugar de superficies lisas.
5. **Todo cerrado.** El motor hace *rollback* si una pieza no es manifold;
   `strict:true` es la red de seguridad.

### Diseño del personaje que hay que preservar

- **Cuernos**: corona negra facetada, 3 puntas por lado (delantera grande,
  media y prong corto), placas en la raíz, **gemas rojo-magenta**, banda dorada
  sobre la línea del pelo, lazo rojo detrás del cuerno izquierdo.
- **Ojos heterocromos**: derecho **dorado**, izquierdo **azul**. Pestaña gruesa,
  dos brillos por ojo, colmillo al sonreír, rubor.
- **Pelo**: blanco plateado, largo hasta la cadera, flequillo en puntas,
  mechones que enmarcan la cara, ahoge.
- **Vestuario**: bufanda roja de punto con lazo · abrigo camel oversize abierto
  con solapas · suéter crema acanalado · cinturón negro · falda mini plisada de
  cuadros marrones · collar con cruz · bolso bandolera · bolsa de papel con
  croissant · botas slouchy con banda de borrego, puño de punto y **tacón y
  puntera plateados**.

---

## 5. Errores ya pagados (no repetir)

| Síntoma | Causa | Solución |
|---|---|---|
| Piezas invisibles en el render | resultado sin asignar a variable | siempre `nombre = …` |
| Decals detrás de la cabeza | `rot(-90)` espeja la extrusión a −y | usar `rot(90,0,0)` |
| Mechones fundidos en una pared | `sweep()` usa el ancho como **radio**, no diámetro | dividir el ancho entre 2 |
| Rayas longitudinales | `smooth()` bajo | `smooth(150–180)` |
| Loft colapsa a huso | `subsurf(1)` con pocos anillos | solo tras densificar |
| `non-manifold` al cortar | cortador más pequeño que la pieza | cortador más alto y sin bevel |
| Anillo hueco al cortar | el corte deja cáscara abierta | añadir relleno interior |
| `sweep self-intersects` | radio ≈ curvatura del arco | bajar el radio |
| `solidify` falla | grosor > curvatura local | grosor ≤ 0.003 |
| Tartán como cruces gruesos | líneas > 0.001 m | bandas de 0.0014 |

Reglas del DSL: `def` de una línea, sin `%`, helpers antes de usarse, sin
comprensiones anidadas, sin indexar tuplas dentro de `def`.

---

## 6. Qué NO puede hacer este motor (y por eso el salto a Blender)

Auditado en el repo: **no tiene** rig, bones, skinning, blendshapes/morph
targets, ni control de luces/sombras/ray-tracing. El render es un rasterizado de
estudio fijo.

| Pedido de calidad AAA | Estado en Forma |
|---|---|
| 50.000+ triángulos solo cuerpo | ⚠️ 36.581 en total |
| 1.000+ strands de pelo | ❌ 37 mechones |
| Hair particles + física | ❌ imposible aquí |
| Cloth simulation | ❌ imposible aquí |
| Face rig 52 blendshapes | ❌ imposible aquí |
| Body rig + IK | ❌ imposible aquí |
| Render 4K | ⚠️ exporta 3840 px, sin RT ni DOF real |
| SSS, AO, outlines selectivos | ❌ no hay shaders |
| Texturas 4K + normal maps | ❌ solo color/rough/metallic |

Todo eso **sí** es nativo de Blender. El GLB es un punto de partida limpio.

---

## 7. Plan en Blender (orden recomendado)

**Paso 0 — Importar.** `File ▸ Import ▸ glTF 2.0`. Crear colecciones: `CARA`,
`PELO`, `ROPA`, `ACCESORIOS`.

**Paso 1 — Densidad (objetivo 150k–300k tris).** Subdivision Surface nivel 2 +
`Shade Smooth` en cabeza y prendas. Mejor aún: **unir el cuerpo** (legs + torso +
arms), aplicar `Remesh (Voxel, 0.004)` y `Smooth`. Ese es el paso que convierte
"piezas pegadas" en "un cuerpo".

**Paso 2 — Cara (punto débil actual: 722 caras).** Duplicar, `Multiresolution`
y esculpir párpados con volumen, cuenca nasal, filtrum, labios con grosor.
Alternativa muy efectiva: **ojos como esferas dentro de cuencas talladas con
Boolean**, iris como textura.

**Paso 3 — Pelo.** Convertir los 37 mechones a curvas Bézier (`Convert ▸ Curve`)
con `Bevel` + `Taper`. Añadir Geometry Nodes o particle hair (cientos de miles
de hebras) con `Children` y `Clumping`, más `Hair Dynamics` para viento.

**Paso 4 — Ropa.** Falda y abrigo → **Cloth modifier** con `Pin Group` en
cintura/hombros y colisión con el cuerpo. Tartán como **textura procedural**
(`Checker` + `Wave`) en vez de geometría. Suéter con `Displacement` de canalé.

**Paso 5 — Rig.** `Rigify ▸ Human (Meta-Rig)`, ajustar huesos a la tabla del
punto 3, `Generate Rig`, `Automatic Weights` y corregir cara/manos a mano.
Shape Keys para parpadeo y labios (12–16 bien hechos bastan). **Manos**: las
actuales son dedos sueltos; remodelar con `Skin modifier` o esculpir.

**Paso 6 — Look.** `Principled BSDF` con SSS en piel (`Subsurface Weight` 0.15),
anisotropía en pelo (0.6), `Sheen` en lana, `Coat` en cuero. Cel-shading NPR con
`Shader to RGB` + `ColorRamp` de 3 pasos. Outlines con `Solidify` invertido +
backface culling, o `Freestyle`. Luz de 3 puntos: key cálida 45°, fill fría
suave, rim fuerte. Cámara 50–85 mm a altura de ojos, DOF f/2.8. Render Cycles
3840×2160, 256 samples + denoise.

**Paso 7 — Entregables.** Turnaround 360° (12 frames), 5 expresiones (risa,
sorpresa, enfado, tristeza, concentración), idle (respiración + parpadeo), GLB
final con animaciones.

### Prioridades si hay poco tiempo
1. Cara: párpados con volumen + ojos esféricos en cuenca (lo que más rompe el
   efecto "muñeco").
2. Pelo con mechones finos (curvas).
3. Cuerpo continuo: unir + remallar (elimina costuras entre piezas).
4. Manos con 5 dedos creíbles.
5. Pliegues por cloth sim en falda y abrigo.
6. Look final (cel-shading + outlines + 3 puntos): multiplica la percepción de
   calidad con poco coste.

---

## 8. Lo que NO hay que rehacer

- Las **medidas** del punto 3 (verificadas contra el arte).
- La **paleta**.
- La **construcción de la cara por capas planas**: es correcta en concepto; en
  Blender solo hay que darle grosor y curvatura.
- El **diseño del vestuario**, ya identificado pieza por pieza.
- La **hoja comparativa** como referencia de fidelidad.

---

## 9. Mensaje listo para el chat nuevo

> Tengo un modelo 3D de un personaje anime (1.79 m, 165 piezas, 36.581 caras)
> generado con un motor paramétrico. Descárgalo de:
> `https://raw.githubusercontent.com/pauljhonny232-maker/forma-3D/arena/13e5f190-forma-3d/examples/lindverne/out/lindverne.glb`
> y el plan completo de:
> `https://raw.githubusercontent.com/pauljhonny232-maker/forma-3D/arena/13e5f190-forma-3d/examples/lindverne/HANDOFF_BLENDER.md`
>
> Quiero llevarlo a calidad AAA anime en Blender. Empieza por importar, agrupar
> en colecciones, unir el cuerpo y remallar (Voxel 0.004). Avísame antes de
> tocar la cara.

---

*Personaje de HoYoverse (Zenless Zone Zero). Geometría original generada por
código con fines de estudio técnico; no incluye recursos del juego.*
