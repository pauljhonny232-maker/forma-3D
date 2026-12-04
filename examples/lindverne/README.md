# Lindverne Sunbringer — figura 3D paramétrica (Forma-Pipe)

Réplica en 3D de **Lindverne Sunbringer**, la *Sunbringer* de Roscaelifer y
Directora de la Patrulla del Espacio Aéreo de *Zenless Zone Zero* (versión 3.1),
tomando como referencia la ilustración que me pasaste.

Todo está generado con geometría paramétrica de **Forma**: no hay mallas
externas ni Blender. Son **142 piezas** independientes, cada una cerrada
(*watertight*), agrupadas en un solo archivo `lindverne.forma`.

![Vista 3/4 y frontal](out/lindverne_hero.png)

## Qué se modeló (diseño canónico)

| Elemento | Detalle |
|---|---|
| **Cuernos** | Corona de cuernos de metal negro facetado, dos puntas por lado (principal curvada hacia arriba y una delantera corta), placas de armadura en la raíz y **gemas rojo-magenta** |
| **Pelo** | Plateado casi blanco, muy largo y ondulado, flequillo en puntas, mechones laterales hasta la cintura, *ahoge* y **lazo rojo** detrás del cuerno izquierdo |
| **Ojos** | Heterocromía: **derecho dorado / izquierdo azul-plata**; pestañas marcadas, colmillo al sonreír |
| **Bufanda** | Roja de punto, con **lazo grande al cuello** y cola larga por la espalda |
| **Abrigo** | Camel oversize, abierto, con solapas, ribete y botones |
| **Suéter** | Crema acanalado, puño y cuello con elástico |
| **Falda** | Mini plisada de **cuadros marrones** (líneas tartán finas) |
| **Extras** | Cinturón con lazo, **bolso bandolera negro**, bolsa de papel con **croissant**, pendientes rojos, botas altas con **puño de borrego** y tacón |

## Cómo visualizarlo

**1. Visor interactivo (three.js, sin instalar nada)**

```bash
cd examples/lindverne
python3 -m http.server 8001 --bind 0.0.0.0
# abre http://localhost:8001/  (redirige al visor)
```

En esta sesión la vista previa ya está sirviendo la carpeta, así que también
puedes abrir `/viewer.html` en el navegador de la vista previa.

**2. Renders listos** — `out/lindverne_quad.png` (4 vistas),
`out/lindverne_front.png`, `out/lindverne_iso.png`, `out/lindverne_back.png`,
`out/lindverne_hero.png`.

**3. GLB en cualquier visor 3D** — `out/lindverne.glb` se abre en el Visor 3D de
Windows, en la Vista Previa de macOS, en Blender (glTF), en
<https://gltf-viewer.donmccurdy.com> o con `<model-viewer>`.

**4. SVG vectorial** — `out/lindverne.svg` (plano acotado de las piezas).

## Reconstruir el modelo

```bash
cd examples/lindverne
node build.mjs          # evalúa lindverne.forma, escribe out/*.png, .glb y .svg
```

Salida esperada: `OK [ms] parts=142`.

### Organización del código

`lindverne.forma` está dividido en bloques comentados: helpers → cabeza/cara →
pelo y cuernos → piernas y botas → falda y torso → brazos y abrigo → bufanda,
bolso y pan. Las piezas temporales van con prefijo `_` para que no entren en la
escena exportada.

## Licencia / créditos

El personaje **Lindverne Sunbringer** y su diseño pertenecen a **HoYoverse**
(*Zenless Zone Zero*). Este repositorio contiene únicamente geometría original
generada por código con fines de estudio y demostración técnica de Forma; no
incluye ningún recurso extraído del juego.
