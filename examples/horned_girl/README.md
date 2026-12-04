# Horned Girl — figura 3D paramétrica (Forma-Pipe)

Modelo 3D detallado de la ilustración adjunta: una chica demonio de pelo plateado
largo, dos cuernos negros curvos, heterocromía (ojo izquierdo dorado / derecho azul),
bufanda roja de punto, abrigo camel abierto, suéter crema, falda plisada a cuadros,
botas altas de caña con puño de piel, bolso bandolera y bolsa de papel con un
croissant. Todo está generado con geometría paramétrica de **Forma** (sin mallas
externas, sin Blender): 111 piezas independientes, cada una watertight (`WT=ok NM=0`).

![Vista 3/4](out/horned_girl_iso.png)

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
