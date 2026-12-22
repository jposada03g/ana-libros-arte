# Biblia de Estilo y Uniformidad — Colección Ana

Este documento es la **regla maestra** que deben seguir **todas** las imágenes generadas para los 4 libros de pasatiempos de regalo para Ana. Si ChatGPT lee una orden (`ordenes/HP101.md`, etc.), **debe respetar primero esta Biblia**.

---

## 1. Reglas técnicas inviolables (los 4 libros)

| Propiedad | Especificación exacta |
|---|---|
| **Formato** | Vertical **A5 (`148:210 ≈ 0,705`)**. En ChatGPT pedir **vertical `2:3` (`1024×1536`)** salvo en solapas N5. |
| **Color** | **Blanco y negro puro** (tinta negra / grafito fino sobre `#FFFFFF` sólido). Cero color, cero sepia, cero crema, cero textura de papel, cero acuarela, cero lavado gris de fondo. |
| **Borde exterior** | **PROHIBIDO** dibujar rectángulo negro exterior o línea de recuadro. Dejar al menos **3 % de margen blanco puro** en los cuatro bordes exteriores. |
| **Texto / símbolos** | **CERO texto**, cero letras, cero números (ni siquiera en relojes, cartas, letreros, lápidas o libros), cero firmas, cero marcas de agua, cero cuadrículas de sudoku o crucigrama. |
| **Objetos completos** | Ninguna criatura, casco, objeto o personaje puede aparecer cortado de forma antinatural por el borde interior. |
| **Salida esperada** | Guardar como `descargas/<ID>.png` (ej. `descargas/HP101.png`). |

---

## 2. Los 5 niveles de geometría exacta (adiós a los fallos de tamaño)

Todos los problemas de tamaños pequeños en ediciones anteriores venían de meter dibujos grandes arriba y abajo que dejaban menos de 100 mm útiles. A partir de ahora **toda orden declara uno de estos 5 niveles**:

| Nivel | Uso en el libro | Zona de tinta permitida | Zona blanca 100 % pura garantizada |
|---|---|---|---|
| **N1 · Franja / Aire** | Cuatro sudokus (`4×50 mm`) y crucigramas grandes (`≥5,6 mm/casilla`) | Solo franja superior **≤ 6 %** e inferior **≤ 7 %**, centradas. **Nada en laterales ni esquinas.** | **`y = 8 % .. 92 %`**, ancho `100 %` (`~148×173 mm`) |
| **N2 · Asimétrico Ligero** | Sudokus individuales (`84–88 mm`), palabras cruzadas, completar, anagramas | Foco principal **abajo-izquierda** (`≤14 %` alto × `≤34 %` ancho) + contrapeso **arriba-derecha** (`≤10 %` alto × `≤28 %` ancho) + filigrana finísima en borde derecho (`≤7 %`). **Prohibida la simetría en espejo.** | **`x = 10 % .. 90 %`, `y = 10 % .. 87 %`** (`~124×133 mm` mínimo) |
| **N3 · Escena Perimetral Cargada** | Momentos clave, preguntas de película, cifrados, lógicas y sudokus emblemáticos | Banda sup **≤ 10 %**, laterales estrechos **≤ 9 %**, panorama narrativo inferior **≤ 15 %** desvanecido limpio hacia el blanco. | **`x = 11 % .. 89 %`, `y = 11 % .. 83 %`** (`~95×135 mm` mínimo) |
| **N4 · Lámina completa de Colorear** | Cierre de cada película / arco (para colorear con lápices o rotuladores finos) | Escena vertical continua **sin hueco blanco central**, margen exterior blanco **5 %**, **contornos negros limpios y formas abiertas blancas** (sin grandes masas negras ni sombreados grises cerrados). | No aplica (no lleva texto ni cuadrícula encima) |
| **N5 · Solapa física de cubierta** | Solapa delantera y trasera de encuadernación | Composición vertical esbelta (`2:3` centrada en banda estrecha o `1:3`), 4 objetos/hitos icónicos enlazados orgánicamente de arriba a abajo, sin texto ni recuadro. | Sin texto interior |

---

## 3. Bloqueos de Uniformidad por Universo (`STYLE & CHARACTER LOCKS`)

> **Regla de oro de estabilidad:** Cuando una orden cite un `CHARACTER LOCK` o `STYLE LOCK`, **no reinventar el diseño de ese personaje, criatura u objeto**. Usar exactamente el aspecto de las imágenes en `referencias/` y `hechos/`.

### A. Harry Potter (`HP_STYLE_LOCK`)
- **Estilo único**: Grabado fino editorial a grafito/pluma de edición ilustrada clásica británica, sombreado delicado con *crosshatching* limpio.
- **Referencias obligatorias de estilo**:
  - `referencias/hp_portada.png` (arquitectura escocesa de Hogwarts y tono de grafito)
  - `hechos/HP102.png` (estándar exacto de marco N2 asimétrico)
  - `hechos/HP301.png` (estándar exacto de marco N1 franja mínima)
  - `hechos/HP305.png` (estándar exacto de lámina N4 de colorear con formas abiertas)
- **Bloqueo de arquitectura y objetos**:
  - **Castillo de Hogwarts, Gran Comedor, Expreso en el viaducto, Callejón Diagon, Cámara Secreta y Atrio del Ministerio**: coherentes con `referencias/hp_principales_01.png` y `referencias/hp_principales_02.png`.
  - **Objetos icónicos (Giratiempo, Cáliz de Fuego, Pensadero, Diario+colmillo, Guardapelo, Copa de Hufflepuff, Diadema de Ravenclaw, Varita de Saúco+Piedra+Capa, Nagini, Espada de Gryffindor, Espejo de Oesed)**: seguir fielmente las formas de `referencias/hp_objetos_03.png`, `referencias/hp_objetos_04.png` y `referencias/hp_objetos_05.png`.
- **Bloqueo de criaturas y personas**:
  - Evitar retratos realistas de actores. Las escenas narrativas hablan mediante arquitectura, objetos y criaturas elegantes con anatomía realista: **Hedwig** (lechuza nival), **Fawkes** (fénix majestuoso), **Buckbeak** (hipogrifo de alas largas), **Colacuerno Húngaro** (**único**, esbelto, escamas oscuras y cuernos largos, **nunca** dos dragones en espejo ni dragón simpático infantil), **Ciervo Patronus** (exactamente el ciervo de `hechos/HP305.png`), **Thestrals** (delgados, alados, nobles, nunca caricaturescos).

### B. Marvel (`MV_STYLE_LOCK`)
- **Estilo único**: Grabado editorial de cómic adulto a tinta negra fina con *crosshatching* selectivo (novela gráfica clásica / libro ilustrado de lujo). **Prohibido** estilo cartoon grueso, pegatinas, póster cinematográfico o cajas de viñeta.
- **Referencias obligatorias de estilo**:
  - `referencias/mv_tva.png` (estética burocrática retrofuturista años 60 de la TVA)
  - `referencias/mv_arbol_temporal.png` (ramas del Árbol Temporal y Ciudadela al Final del Tiempo)
  - `referencias/mv_asgard_stark.png` (equilibrio mito Asgard + ingeniería Stark)
  - `referencias/mv_sakaar.png` (arena alienígena y casco gladiador de Hulk)
  - `referencias/mv_nueva_york.png` (Manhattan, puente de Brooklyn, telarañas finas)
  - `hechos/MV101.png` (estándar exacto de marco N1 franja mínima para Marvel)
- **Bloqueos estrictos de personajes (`CHARACTER LOCKS`)**:
  - **`HULK_CANON`**: **SIEMPRE el mismo Hulk adulto y realista**, anatomía poderosa pero proporcionada (no monstruo caricaturesco ni trazo grueso infantil), pelo corto oscuro revuelto, mandíbula firme, expresión seria/serena de fuerza contenida. En **Sakaar**, lleva exactamente el **casco gladiador con cresta** y la hombrera de `referencias/mv_sakaar.png`. En marcos N1–N3 priorizar sus símbolos (casco, martillo de arena, laboratorio gamma, frascos) y reservar su figura completa para la lámina de colorear `MV205`.
  - **`LOKI_CANON`**: **SIEMPRE el casco clásico con dos cuernos altos estilizados** de `referencias/mv_arbol_temporal.png` y `hechos/MV101.png` (hueco/vacío como objeto en marcos, sin rostro real). Nunca alternar con otros diseños de casco.
  - **`WAKANDA_CANON`**: máscara ceremonial vacía geométrica de Black Panther **más compacta y alta** que en `referencias/mv_wakanda_antiguo.png` (solo ≤11 % superior) + panorama afrofuturista de Birnin Zana abajo.
  - **`IRON_MAN / STARK_CANON`**: casco angular limpio y taller de ingeniería de `referencias/mv_asgard_stark.png`.
  - **`SPIDER_MAN_CANON`**: lanzatelarañas mecánico fino, azoteas de ladrillo y telarañas aéreas de `referencias/mv_nueva_york.png`.
  - **`DOCTOR_STRANGE_CANON`**: estética moderna (capa de levitación elegante, rosetón circular del Sanctum Sanctorum, mandalas finos geométricos). **Prohibido** dibujarlo con barba de mago medieval, orejas élficas o túnicas de fantasía.

### C. Crepúsculo (`CR_STYLE_LOCK`)
- **Estilo único**: Grabado botánico y romántico-gótico fino del Pacífico Noroeste (cedros, helechos, lluvia, niebla mínima sin lavado gris).
- **Referencias obligatorias**: `referencias/cr_portada.png`, `referencias/cr_prado_personajes.png`, `referencias/cr_luna_franja.png`, `referencias/cr_manzana_asimetrico.png`, `referencias/cr_volterra_perimetral.png`.
- **Bloqueos de personajes (`CHARACTER LOCKS`)**:
  - **`BELLA_CANON`**: joven de pelo largo ondulado oscuro, rasgos suaves, cazadora/chaqueta moderna sencilla (exacta a `referencias/cr_portada.png` y `referencias/cr_prado_personajes.png`).
  - **`EDWARD_CANON`**: joven esbelto de pelo corto despeinado hacia arriba, abrigo largo oscuro moderno (exacto a `referencias/cr_portada.png` y `referencias/cr_prado_personajes.png`).
  - **`JACOB_CANON`**: joven atlético de pelo corto oscuro y camiseta sencilla (exacto a `referencias/cr_portada.png`).
  - **`LOBO_CANON`**: lobo realista del bosque de Forks (no hombre-lobo bípedo de terror).

### D. Cómo entrenar a tu dragón (`DR_STYLE_LOCK`)
- **Estilo único**: Tinta negra expresiva a pluma con sombreado ligero y formas abiertas aptas para colorear, **SIN el antiguo rectángulo negro exterior** de la v6.
- **Referencias obligatorias**: `referencias/dr_romantico.png` y `referencias/dr_colorear_ref.png`.
- **Bloqueos de personajes (`CHARACTER LOCKS`)**:
  - **`DESDENTAO_CANON`**: exactas proporciones, ojos grandes expresivos, orejas/aletas traseras y aleta caudal con prótesis cuando proceda, fieles a `referencias/dr_romantico.png`. No convertirlo en dragón occidental reptiliano genérico.
  - **`FURIA_LUMINOSA_CANON`**: líneas suaves abiertas en blanco, alas elegantes y cola limpia, exactamente igual que la pareja de `referencias/dr_romantico.png`.
