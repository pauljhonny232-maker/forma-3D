# Horned Girl — figura 3D paramétrica (Forma-Pipe)

Modelo 3D detallado de la ilustración adjunta: una chica demonio de pelo plateado
largo, dos cuernos negros curvos, heterocromía (ojo izquierdo dorado / derecho azul),
bufanda roja de punto, abrigo camel abierto, suéter crema, falda plisada a cuadros,
botas altas de caña con puño de piel, bolso bandolera y bolsa de papel con un
croissant. Todo está generado con geometría paramétrica de **Forma** (sin mallas
externas, sin Blender): 111 piezas independientes, cada una watertight (`WT=ok NM=0`).

![Vista 3/4](out/horned_girl_iso.png)

## Cómo visualizarlo

Hay cuatro formas, de la más rápida a la más "profesional":

**1. Vista previa en vivo (visor three.js, sin instalar nada)**

La vista previa de esta sesión ya está sirviendo la carpeta en el puerto **8000**:

- Visor interactivo: `https://<tu-host-de-vista-previa>/viewer.html`
- La raíz `/` redirige sola al visor.

Si lo abres en local (o el servidor se detuvo), arráncalo tú:

```bash
cd examples/horned_girl
python3 -m http.server 8000 --bind 0.0.0.0
# abre http://localhost:8000/
```

El visor trae three.js incluido en `vendor/`, así que **no necesita internet ni CDN**.
Controles: arrastrar = orbitar, rueda = zoom, y botones para 3/4, frente, perfil,
espalda, primer plano del rostro y rotación automática.

**2. Renders estáticos (no requieren servidor ni WebGL)**

Solo abre los PNG de `out/`:

| Vista | Archivo |
|---|---|
| 3/4 | `out/horned_girl_iso.png` |
| Frente | `out/horned_girl_front.png` |
| Perfil derecho / izquierdo | `out/horned_girl_right.png`, `out/horned_girl_left.png` |
| Espalda | `out/horned_girl_back.png` |
| Planta | `out/horned_girl_top.png` |
| Hoja 2×2 (F/R/T/ISO) | `out/horned_girl_quad.png` |
| Composición 3/4 + frente | `out/horned_girl_hero.png` |
| Plano técnico vectorial | `out/horned_girl.svg` |

**3. Abrir el GLB en un visor 3D de escritorio**

`out/horned_girl.glb` es glTF 2.0 estándar con materiales PBR y 111 nodos, así que abre
en cualquiera de estos:

- **Windows**: visor 3D integrado (doble clic) o Blender.
- **macOS**: Vista Previa / Safari (arrastrar el archivo), o Blender.
- **Multiplataforma**: [Blender](https://www.blender.org) (Archivo → Importar → glTF 2.0),
  [gltf-viewer](https://gltf-viewer.donmccurdy.com/) arrastrando el GLB,
  [Three.js editor](https://threejs.org/editor/), Windows 3D Viewer, o Godot/Unity/Unreal.

En Blender verás cada pieza como objeto separado (`head`, `haircap`, `hornL`, `skirt`,
`bootL_shaft`, …), listo para ocultar, mover o re-texturizar.

**4. En el móvil**

Descarga el GLB y ábrelo con la app **"3D Viewer"** (Android) o **Reality Composer / Visor
de AR** (iOS); también funciona subiéndolo a [Sketchfab](https://sketchfab.com) o
[model-viewer](https://modelviewer.dev/editor/).

> **Google Drive**: no puedo subir archivos a tu Drive desde aquí (no hay herramienta de
> escritura habilitada), pero si quieres compartirlo, sube `out/horned_girl.glb` a Drive y
> ábrelo con la app de Drive → "Abrir con" → visor 3D, o pega el enlace en
> [model-viewer](https://modelviewer.dev/editor/). Dime si prefieres que prepare un
> paquete `.zip` con GLB + renders listo para subir.

## Archivos

| Archivo | Contenido |
|---|---|
| `horned_girl.forma` | Script único que reconstruye la figura completa (fuente principal). |
| `src/01_head.forma` | Cráneo, cuello, ojos heterocromos, pestañas, cejas, boca con colmillo, rubor, casquete de pelo, flequillo, cuernos y diadema metálica. |
| `src/02_body.forma` | Piernas, botas con puño, falda plisada con cuadros, suéter acanalado, cinturón y lazada roja. |
| `src/03_arms_hair.forma` | Brazos y manos (una en la sien, otra sujetando la bolsa), abrigo camel, cordones de pelo laterales, melena trasera y flequillo. |
| `src/04_props.forma` | Bufanda y lazo, colas de bufanda, collar con cruz, bolso bandolera, bolsa de papel y croissant, placas de la tiara con gemas. |
| `build.mjs` | Evalúa el script en modo `strict` y exporta GLB + SVG técnico + 7 vistas PNG. |
| `check.mjs` | Utilidad de iteración: evalúa solo una parte y guarda las vistas indicadas. |
| `viewer.html` | Visor web con three.js: órbita, zoom y vistas predefinidas (3/4, frente, perfil, espalda, rostro, girar). |
| `out/` | Artefactos generados: `horned_girl.glb`, `horned_girl.svg` y renders PNG de 1200 px. |

## Reconstruir

```bash
cd examples/horned_girl
node build.mjs                       # usa horned_girl.forma → out/
# o por partes:
node check.mjs /tmp/x "front,iso" src/01_head.forma src/04_props.forma
```

El motor viene incluido en el repositorio (`lib/` + `wasm/forma.wasm`), así que no hace
falta `cargo` ni dependencias de npm.

## Visor

El `viewer.html` carga `out/horned_girl.glb` con three.js **incluido localmente** en
`vendor/three/` (three r160 + OrbitControls + GLTFLoader, licencia MIT), así que funciona
sin conexión. Como el navegador no puede leer `file://` para el GLB, sírvelo con un
servidor estático:

```bash
python3 -m http.server 8000        # luego abre http://localhost:8000/viewer.html
```

El visor permite orbitar, hacer zoom y saltar a vistas 3/4, frente, perfil, espalda,
primer plano del rostro o rotación automática.

## Convenciones del modelo

- **Z-up**, unidades en metros, altura total ≈ 1.73 m (con cuernos ≈ 1.79 m).
- La figura **mira hacia −Y**, por eso las vistas `front` de Forma muestran el rostro.
- Paleta: pelo `#EEF0F9`, piel `#FEE2D5`, cuernos `#1A1A1F`, bufanda `#B8302F`,
  abrigo `#BD9E7D`, suéter `#F0EDE6`, falda `#66504A`, botas `#453633`.

## Técnica

- Los volúmenes orgánicos (cráneo, torso, piernas, botas, falda) son **lofts** con
  secciones elípticas generadas por macros y suavizados con `subsurf`/`smooth`.
- Los brazos y mechones son **sweeps** sobre **bezier** con `scale_end` para afinar
  muñecas y puntas de pelo.
- Los cuernos son sweeps hexagonales/octogonales con perfil decreciente y material
  metálico oscuro.
- El casquete del pelo se abre con un **boolean subtract** de una caja biselada que
  talla la ventana del rostro, y se cubre con una placa de flequillo más mechones
  puntiagudos.
- Los ojos son elipsoides achatados con iris/pupila/brillo separados para conservar la
  heterocromía incluso en el GLB.
- El GLB mantiene cada pieza como nodo propio con su material PBR, por lo que se puede
  editar/ocultar por partes en Blender, three.js o cualquier visor glTF.

## Iteración siguiente (ideas)

- Añadir textura de cuadros real (UV + imagen) en la falda en vez de bandas geométricas.
- Sustituir el croissant por un `torus` parcial texturizado y añadir migas.
- Rig básico por piezas (pivotes en hombro, codo y muñeca) para poses alternativas.
