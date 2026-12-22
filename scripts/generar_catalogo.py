# -*- coding: utf-8 -*-
"""Genera las 62 ordenes individuales (ordenes/<ID>.md), los 4 indices y catalogo.json."""
import json
from pathlib import Path

ROOT = Path(r"C:\Users\Javier Posada\Ana\ana-libros-arte")
ORDENES = ROOT / "ordenes"
ORDENES.mkdir(parents=True, exist_ok=True)

LEVEL_SPECS = {
    "N1": {
        "nombre": "N1 · Franja / Aire",
        "uso": "Cuatro sudokus (4×50 mm) y crucigramas grandes",
        "zona_blanca": "y=8%..92%, x=0%..100% (100 % ancho libre)",
        "layout_en": (
            "LAYOUT — STRICT MINIMALIST TOP & BOTTOM HORIZONTAL STRIPS ONLY:\n"
            "- Draw ONLY two small horizontal engraved vignettes: one centered strictly inside the TOP 6% of height (max y=6%), and one centered strictly inside the BOTTOM 7% of height (y=93%..99%).\n"
            "- Leave the ENTIRE central region from y=8% to y=92% across 100% of the width 100% PURE SOLID WHITE EMPTY — ZERO side borders, ZERO corner vines, ZERO stray dots, ZERO mist.\n"
            "- Keep at least 3% clean white outer margin on all four edges."
        ),
        "aspect": "A5 vertical (148:210; pedir 2:3 vertical en ChatGPT)",
    },
    "N2": {
        "nombre": "N2 · Asimétrico Ligero",
        "uso": "Sudokus individuales (84–88 mm), palabras cruzadas, completar, anagramas",
        "zona_blanca": "x=10%..90%, y=10%..87%",
        "layout_en": (
            "LAYOUT — ASYMMETRIC LIGHT PERIMETER (DO NOT MAKE IT MIRROR-SYMMETRICAL):\n"
            "- Place the main focal vignette in the BOTTOM-LEFT corner (strictly within lowest 14% of height and left 34% of width).\n"
            "- Place a smaller complementary detail in the TOP-RIGHT corner (strictly within top 10% of height and right 28% of width).\n"
            "- Link lightly with ultra-thin organic filigree confined STRICTLY to the outermost 7% right edge (optional tiny subtle sprig in top-left corner only).\n"
            "- The ENTIRE central rectangle x=10%..90%, y=10%..87% MUST remain 100% PURE SOLID WHITE EMPTY. Nothing protrudes into it.\n"
            "- Keep at least 3% clean white outer margin on all four edges."
        ),
        "aspect": "A5 vertical (148:210; pedir 2:3 vertical en ChatGPT)",
    },
    "N3": {
        "nombre": "N3 · Escena Perimetral Cargada",
        "uso": "Preguntas de película, momentos icónicos, cifrados, lógicas y sudokus clave",
        "zona_blanca": "x=11%..89%, y=11%..83%",
        "layout_en": (
            "LAYOUT — RICH ASYMMETRIC PERIMETER WITH LARGE GUARANTEED WHITE CENTER:\n"
            "- Top band (strictly top 10% of height): delicate sky or architectural framing fading cleanly into white.\n"
            "- Narrow side strips (strictly outermost 9% left and 9% right): slim vertical framing motifs (stone pillars, hedges, trees, cables, architecture).\n"
            "- Bottom narrative strip (strictly lowest 15% of height): ONE continuous miniature panoramic vignette fading cleanly upward into pure white.\n"
            "- The ENTIRE central working rectangle x=11%..89%, y=11%..83% MUST be 100% PURE SOLID WHITE EMPTY with ZERO mist, ZERO shading, ZERO dangling objects.\n"
            "- Keep at least 3% clean white outer margin on all four edges."
        ),
        "aspect": "A5 vertical (148:210; pedir 2:3 vertical en ChatGPT)",
    },
    "N4": {
        "nombre": "N4 · Lámina completa de Colorear",
        "uso": "Cierre de película o arco (página completa para colorear con lápices/rotuladores)",
        "zona_blanca": "Escena continua completa (margen exterior 5 %)",
        "layout_en": (
            "LAYOUT — FULL-PAGE ADULT COLORING ILLUSTRATION (NO BLANK PUZZLE BOX):\n"
            "- Continuous balanced vertical scene filling the page harmoniously.\n"
            "- Clean crisp fine black ink contours with GENEROUS OPEN WHITE SHAPES designed specifically for coloring with colored pencils or fine markers.\n"
            "- DO NOT use solid black ink fills, heavy dark crosshatching, or dark gray washes that ruin coloring.\n"
            "- Leave a clean 5% pure white outer margin on all four outer edges with NO rectangular outer border box drawn."
        ),
        "aspect": "A5 vertical (148:210; pedir 2:3 vertical en ChatGPT)",
    },
    "N5": {
        "nombre": "N5 · Solapa física de cubierta",
        "uso": "Solapa delantera / trasera de encuadernación con línea temporal visual",
        "zona_blanca": "Sin texto interior (ilustración vertical esbelta)",
        "layout_en": (
            "LAYOUT — SLENDER VERTICAL BOOK FLAP ILLUSTRATION:\n"
            "- Vertical narrow editorial panel (centered with generous pure white outer margins, no rectangular outer border line).\n"
            "- Arrange 4 iconic story milestones/objects flowing organically from TOP to BOTTOM in chronological order, connected lightly by delicate botanical/atmospheric wisps.\n"
            "- Keep clean open spacing between the 4 milestones so each reads clearly at a glance when folded."
        ),
        "aspect": "Vertical estrecha (2:3 con composición esbelta centrada; recortable a solapa 1:3)",
    },
}

STYLE_LOCKS = {
    "HP": (
        "STYLE LOCK (HP_STYLE_LOCK): Classic British luxury illustrated-edition fine graphite/black-ink engraving on PURE SOLID WHITE (#FFFFFF), "
        "delicate selective crosshatching, crisp adult aesthetic matching `referencias/hp_portada.png`, `hechos/HP102.png`, `hechos/HP301.png`, and `hechos/HP305.png`. "
        "Strictly monochrome black-and-white (NO color, NO sepia, NO beige tint, NO paper grain, NO watercolor, NO cartoon outlines). "
        "Keep Hogwarts architecture and magical artifacts faithful to `referencias/hp_principales_01.png`, `hp_principales_02.png`, `hp_objetos_03.png`, `hp_objetos_04.png`, and `hp_objetos_05.png`. "
        "Avoid realistic actor portraits; tell the story through exact architecture, iconic artifacts, and realistic elegant magical creatures."
    ),
    "MV": (
        "STYLE LOCK (MV_STYLE_LOCK): Adult European graphic-novel / editorial comic bookplate ink engraving on PURE SOLID WHITE (#FFFFFF), "
        "refined varied pen line weights, selective crosshatching, mature proportions matching `referencias/mv_tva.png`, `mv_arbol_temporal.png`, `mv_asgard_stark.png`, `mv_sakaar.png`, `mv_nueva_york.png`, and `hechos/MV101.png`. "
        "Strictly monochrome (NO color, NO gray paper background, NO comic panel boxes, NO movie-poster gloss, NO chunky cartoon style). "
        "CHARACTER LOCKS: HULK_CANON = mature realistic adult anatomy (never cartoonish), short tousled dark hair, calm restrained expression, Sakaar gladiator helmet matching `referencias/mv_sakaar.png`. "
        "LOKI_CANON = classic tall two-horned helmet exact match to `referencias/mv_arbol_temporal.png` and `hechos/MV101.png`. "
        "DOCTOR_STRANGE_CANON = modern sorcerer aesthetic (never medieval elf/wizard robes)."
    ),
    "CR": (
        "STYLE LOCK (CR_STYLE_LOCK): Mature romantic-gothic Pacific Northwest fine black-ink botanical engraving on PURE SOLID WHITE (#FFFFFF), "
        "matching `referencias/cr_portada.png`, `cr_prado_personajes.png`, and `cr_volterra_perimetral.png`. "
        "CHARACTER LOCKS: exact consistent look of BELLA_CANON (long wavy dark hair, modern jacket), EDWARD_CANON (swept short hair, long modern coat), "
        "JACOB_CANON (short dark hair, plain t-shirt), and realistic forest wolves from `referencias/cr_portada.png`."
    ),
    "DR": (
        "STYLE LOCK (DR_STYLE_LOCK): Expressive hand-drawn black pen ink with light crosshatching and open white coloring-friendly shapes on PURE SOLID WHITE (#FFFFFF), "
        "matching `referencias/dr_romantico.png` and `referencias/dr_colorear_ref.png`. "
        "CHARACTER LOCKS: exact consistent proportions, large expressive eyes, head fins, and tail prosthetic of DESDENTAO_CANON (Toothless) and smooth open shapes of FURIA_LUMINOSA_CANON (Light Fury). "
        "IMPORTANT: NO outer black rectangular border line (unlike the old v6 edition)."
    ),
}

FORBIDDEN = (
    "STRICTLY FORBIDDEN: NO straight black rectangular outer border, NO enclosing frame box, NO text, NO letters, NO numbers "
    "(not even on clocks, letters, tombstones, signs, spines, or screens), NO logos, NO signatures, NO watermarks, NO puzzle grids."
)

# List of all 62 orders
ORDERS = [
    # ==================== HARRY POTTER (33) ====================
    # P1: La Piedra Filosofal
    {
        "id": "HP101", "saga": "HP", "grupo": "P1 · La Piedra Filosofal", "nivel": "N1",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Franja Snitch y barcas del Lago Negro",
        "refs": ["referencias/hp_portada.png", "hechos/HP301.png", "referencias/cr_luna_franja.png"],
        "motif": (
            "Top vignette (<=6% height): a tiny finely engraved Golden Snitch with outstretched delicate wings flanked by slender broom twigs and tiny subtle stars.\n"
            "Bottom vignette (<=7% height): miniature row of three wooden student boats with tiny glowing lanterns gliding softly across calm Black Lake ripples, fading cleanly into white."
        ),
    },
    {
        "id": "HP102", "saga": "HP", "grupo": "P1 · La Piedra Filosofal", "nivel": "N2",
        "prioridad": "✅ YA HECHO", "estado": "hecho", "archivo_hecho": "hechos/HP102.png",
        "titulo": "Asimétrico cartas selladas, gafas, llave alada y Snitch",
        "refs": ["referencias/hp_portada.png", "referencias/cr_manzana_asimetrico.png"],
        "motif": (
            "Bottom-left focal vignette: neat stack of blank wax-sealed Hogwarts envelopes, round spectacles, and one ornate winged key.\n"
            "Top-right complementary detail: small Golden Snitch and owl feather linked by an airy thin vine down the outer right 7% margin. Tiny holly sprig at top-left."
        ),
    },
    {
        "id": "HP103", "saga": "HP", "grupo": "P1 · La Piedra Filosofal", "nivel": "N3",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Perimetral Callejón Diagon y Expreso de Hogwarts",
        "refs": ["referencias/hp_portada.png", "referencias/hp_principales_01.png", "referencias/hp_principales_02.png", "referencias/cr_volterra_perimetral.png"],
        "motif": (
            "Side margins (<=9% each): crooked charming Diagon Alley shopfronts with blank swinging signboards, stacked cauldrons, brooms, and tiny glowing street lanterns.\n"
            "Top band (<=10%): wispy steam clouds and distant Scottish Highlands silhouettes at upper corners.\n"
            "Bottom panorama (<=15%): miniature Hogwarts Express steam locomotive crossing the curved stone viaduct arches beside the misty lake, fading cleanly upward to pure white."
        ),
    },
    {
        "id": "HP104", "saga": "HP", "grupo": "P1 · La Piedra Filosofal", "nivel": "N3",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Perimetral Gran Comedor, Espejo de Oesed y ajedrez mágico",
        "refs": ["referencias/hp_principales_01.png", "referencias/hp_objetos_05.png", "referencias/cr_volterra_perimetral.png"],
        "motif": (
            "Top band (<=10%): slender Gothic stone archways and tiny floating candles at the upper outer corners only.\n"
            "Side margins (<=9% each): tall carved stone columns with subtle ivy; bottom-left miniature Mirror of Erised ornate frame (empty glass), bottom-right carved stone chess knight and queen.\n"
            "Bottom panorama (<=15%): perspective glimpse of checkered wizard chessboard floor fading softly into the center white."
        ),
    },
    {
        "id": "HP105", "saga": "HP", "grupo": "P1 · La Piedra Filosofal", "nivel": "N4",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Colorear · Gran Comedor, velas flotantes y Sombrero Seleccionador",
        "refs": ["referencias/hp_principales_01.png", "referencias/hp_portada.png", "hechos/HP305.png"],
        "motif": (
            "Full-page continuous scene designed for adult coloring (open white shapes, crisp black lines): inside the soaring Gothic Great Hall of Hogwarts, "
            "the detailed patched Sorting Hat resting on a wooden stool in the foreground beside a round spectacle pair, two blank rolled parchments, and an ornate brass hourglass; "
            "long wooden banquet tables lined with goblets and plates receding toward the tall stained-glass Gothic window under dozens of floating glowing candles and starry ceiling rafters. "
            "Keep banners blank (no words/letters)."
        ),
    },
    # P2: La Cámara Secreta
    {
        "id": "HP201", "saga": "HP", "grupo": "P2 · La Cámara Secreta", "nivel": "N1",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Franja pluma de fénix y Ford Anglia volador",
        "refs": ["referencias/hp_portada.png", "hechos/HP301.png"],
        "motif": (
            "Top vignette (<=6% height): a single graceful phoenix tail feather flanked by tiny subtle sparkling stars and delicate willow twigs.\n"
            "Bottom vignette (<=7% height): tiny classic flying retro British sedan silhouette gliding between light wispy cloud curls over tiny tree tops, zero license-plate text."
        ),
    },
    {
        "id": "HP202", "saga": "HP", "grupo": "P2 · La Cámara Secreta", "nivel": "N2",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Asimétrico diario con colmillo y La Madriguera",
        "refs": ["referencias/hp_objetos_04.png", "hechos/HP102.png"],
        "motif": (
            "Bottom-left focal vignette: leather-bound blank diary pierced cleanly by one curved basilisk fang (faithful to top-left quadrant of `referencias/hp_objetos_04.png`), resting beside a tiny potted mandrake leaf.\n"
            "Top-right complementary detail: tiny whimsical stacked crooked cottage roof silhouettes inspired by The Burrow, with a delicate thin vine running down the outer right 7% edge."
        ),
    },
    {
        "id": "HP203", "saga": "HP", "grupo": "P2 · La Cámara Secreta", "nivel": "N3",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Perimetral columnas de serpientes de la Cámara Secreta",
        "refs": ["referencias/hp_principales_02.png", "referencias/hp_objetos_05.png", "referencias/cr_volterra_perimetral.png"],
        "motif": (
            "Left & right narrow side margins (<=9% each): carved ancient stone serpent pillars echoing the middle vignette of `referencias/hp_principales_02.png`, wrapped with carved coils.\n"
            "Top band (<=10%): damp vaulted cavern stone ribs at upper corners.\n"
            "Bottom strip (<=15%): calm shallow stone pool reflections with the small gleaming Sword of Gryffindor resting on a rocky ledge beside a single phoenix feather."
        ),
    },
    {
        "id": "HP205", "saga": "HP", "grupo": "P2 · La Cámara Secreta", "nivel": "N4",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Colorear · Fawkes el fénix alzando el vuelo en la Cámara",
        "refs": ["referencias/hp_principales_02.png", "referencias/hp_objetos_05.png", "hechos/HP305.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean crisp black lines, open white shapes, zero solid black masses): the majestic phoenix Fawkes soaring upward with outstretched layered feathers "
            "and sweeping tail plumes through the vaulted stone Chamber of Secrets; carved serpent columns lining both sides, gentle rippling reflective water below, "
            "and the gleaming jeweled Sword of Gryffindor resting on an ancient stone plinth beside the patched Sorting Hat."
        ),
    },
    # P3: El Prisionero de Azkaban
    {
        "id": "HP301", "saga": "HP", "grupo": "P3 · El Prisionero de Azkaban", "nivel": "N1",
        "prioridad": "✅ YA HECHO", "estado": "hecho", "archivo_hecho": "hechos/HP301.png",
        "titulo": "Franja Giratiempo, huellas del Mapa y pluma de hipogrifo",
        "refs": ["referencias/hp_bosque.png", "referencias/cr_luna_franja.png"],
        "motif": "Top: delicate Time-Turner with slender twigs and stars. Bottom: hippogriff feather flanked by subtle Marauder's Map footprints.",
    },
    {
        "id": "HP303", "saga": "HP", "grupo": "P3 · El Prisionero de Azkaban", "nivel": "N3",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Perimetral Hogsmeade nevado, Casa de los Gritos y Buckbeak",
        "refs": ["referencias/hp_portada.png", "referencias/hp_bosque.png", "referencias/cr_volterra_perimetral.png"],
        "motif": (
            "Top band (<=10%): crescent-to-full moon veiled lightly in bare wintry branches and snowflakes at upper corners.\n"
            "Side margins (<=9% each): gnarled snowy pine trees and wrought-iron village lanterns.\n"
            "Bottom panorama (<=15%): snow-covered skewed cottages of Hogsmeade leading toward a lonely crooked hilltop manor silhouette with one small proud hippogriff perched gently on a snowy crag."
        ),
    },
    {
        "id": "HP305", "saga": "HP", "grupo": "P3 · El Prisionero de Azkaban", "nivel": "N4",
        "prioridad": "✅ YA HECHO", "estado": "hecho", "archivo_hecho": "hechos/HP305.png",
        "titulo": "Colorear · El ciervo Patronus en el Lago Negro",
        "refs": ["referencias/hp_portada.png", "referencias/dr_colorear_ref.png"],
        "motif": "Proud stag Patronus with concentric ripples on the Black Lake shore framed by pines and ferns, Hogwarts castle across the water under crescent moon.",
    },
    # P4: El Cáliz de Fuego
    {
        "id": "HP401", "saga": "HP", "grupo": "P4 · El Cáliz de Fuego", "nivel": "N1",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Franja huevo dorado y setos del laberinto",
        "refs": ["referencias/hp_objetos_03.png", "hechos/HP301.png"],
        "motif": (
            "Top vignette (<=6% height): a single small ornate closed Golden Egg with delicate filigree flanked by slender holly and ivy leaves.\n"
            "Bottom vignette (<=7% height): narrow low engraved Triwizard hedge-maze silhouette with two subtle curling wisps of mist fading cleanly into white."
        ),
    },
    {
        "id": "HP402", "saga": "HP", "grupo": "P4 · El Cáliz de Fuego", "nivel": "N2",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Asimétrico Cáliz de Fuego y cristales del Baile de Navidad",
        "refs": ["referencias/hp_objetos_03.png", "hechos/HP102.png"],
        "motif": (
            "Bottom-left focal vignette: finely engraved wooden-and-leaf Goblet of Fire with delicate line-art flames (faithful to bottom-right quadrant of `referencias/hp_objetos_03.png`).\n"
            "Top-right complementary detail: ornate delicate crystalline icicle & snowflake chandelier cluster from the Yule Ball with an ultra-thin frosted vine down the outer right 7% margin."
        ),
    },
    {
        "id": "HP403", "saga": "HP", "grupo": "P4 · El Cáliz de Fuego", "nivel": "N3",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Perimetral Cáliz, laberinto y un único Colacuerno Húngaro",
        "refs": ["referencias/hp_portada.png", "referencias/hp_objetos_03.png", "referencias/cr_volterra_perimetral.png"],
        "motif": (
            "Top-left corner & left outer edge (<=9% width): the Goblet of Fire with wispy line-art flames trailing down a slender engraved stone castle-tower edge.\n"
            "Right outer edge (<=9% width): narrow Triwizard labyrinth hedges with ivy and one small ornate closed Golden Egg near the corner.\n"
            "Bottom scenic strip (<=15% height): ONE single dark-scaled realistic Hungarian Horntail dragon perched low on rocky crags beside the Black Lake shoreline (NO twin mirror dragons, NO cartoon dragon)."
        ),
    },
    {
        "id": "HP405", "saga": "HP", "grupo": "P4 · El Cáliz de Fuego", "nivel": "N4",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Colorear · Colacuerno Húngaro sobre las torres de Hogwarts",
        "refs": ["referencias/hp_portada.png", "hechos/HP305.png"],
        "motif": (
            "Full-page continuous adult coloring illustration (crisp fine black lines, open white shapes, zero heavy black blocks): "
            "ONE fierce yet majestic realistic Hungarian Horntail dragon with wide leathery wings, spiked tail, and horned crest gliding dynamically past the tall stone spires and arched viaduct bridge of Hogwarts castle; "
            "mountain peaks, swirling open clouds, and pine cliffs framing the bottom edge."
        ),
    },
    # P5: La Orden del Fénix
    {
        "id": "HP501", "saga": "HP", "grupo": "P5 · La Orden del Fénix", "nivel": "N1",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Franja esfera de profecía y varitas del ED",
        "refs": ["referencias/hp_principales_02.png", "hechos/HP301.png"],
        "motif": (
            "Top vignette (<=6% height): a single glowing glass prophecy orb with delicate internal swirling smoke wisps resting on a tiny brass clasp between thin starry rays.\n"
            "Bottom vignette (<=7% height): two slim crossed carved wooden wands resting lightly over delicate holly leaves and a tiny blank stamped coin."
        ),
    },
    {
        "id": "HP502", "saga": "HP", "grupo": "P5 · La Orden del Fénix", "nivel": "N2",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Asimétrico farola de Grimmauld Place y pluma ornamental",
        "refs": ["referencias/hp_objetos_03.png", "hechos/HP102.png"],
        "motif": (
            "Bottom-left focal vignette: a vintage London wrought-iron townhouse doorstep lamp, rolled blank parchment with ribbon, and carved wand.\n"
            "Top-right complementary detail: ornate slender brass birdcage silhouette and quill feather linked by a delicate ironwork scroll down the outer right 7% edge."
        ),
    },
    {
        "id": "HP503", "saga": "HP", "grupo": "P5 · La Orden del Fénix", "nivel": "N3",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Perimetral Atrio del Ministerio y siluetas de Thestrals",
        "refs": ["referencias/hp_principales_02.png", "referencias/cr_volterra_perimetral.png"],
        "motif": (
            "Left & right narrow side margins (<=9% each): towering glazed-tile Ministry atrium arches and tall green-flamed hearth silhouettes echoing the right vignette of `referencias/hp_principales_02.png`.\n"
            "Top band (<=10%): fine arched glass vaulted skylight ribs in upper corners.\n"
            "Bottom scenic strip (<=15%): misty Forbidden Forest treetops with two graceful distant winged Thestrals gliding serenely upward above the canopy."
        ),
    },
    {
        "id": "HP505", "saga": "HP", "grupo": "P5 · La Orden del Fénix", "nivel": "N4",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Colorear · Los Thestrals volando hacia el cielo estrellado",
        "refs": ["referencias/hp_bosque.png", "hechos/HP305.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean open white shapes, fine crisp black contours): two noble slender winged Thestrals soaring gracefully above a clearing of ancient pine trees "
            "and ferns beneath a serene starry night sky with a thin crescent moon and wispy open clouds; faint distant lights of Hogwarts gleaming softly on the far rocky horizon."
        ),
    },
    # P6: El Misterio del Príncipe
    {
        "id": "HP601", "saga": "HP", "grupo": "P6 · El Misterio del Príncipe", "nivel": "N1",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Franja Felix Felicis y espirales del Pensadero",
        "refs": ["referencias/hp_pociones.png", "referencias/hp_objetos_03.png", "hechos/HP301.png"],
        "motif": (
            "Top vignette (<=6% height): one tiny elegant stoppered teardrop vial (Felix Felicis) with subtle swirling liquid lines flanked by delicate botanical lavender sprigs.\n"
            "Bottom vignette (<=7% height): gentle horizontal swirling memory wisps rising softly from a shallow engraved stone Pensieve rim."
        ),
    },
    {
        "id": "HP603", "saga": "HP", "grupo": "P6 · El Misterio del Príncipe", "nivel": "N3",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Perimetral Torre de Astronomía y barca en la cueva marina",
        "refs": ["referencias/hp_portada.png", "referencias/hp_objetos_04.png", "referencias/cr_volterra_perimetral.png"],
        "motif": (
            "Top band (<=10%): delicate antique brass astrolabe arcs and starry constellations framing the upper outer corners.\n"
            "Narrow side margins (<=9% each): rugged vertical coastal sea-cliff rock formations and slim Astronomy Tower stonework.\n"
            "Bottom scenic strip (<=15%): dark glassy underground cavern lake with one tiny lantern-lit wooden rowboat approaching a rocky island basin, fading softly upward into pure white."
        ),
    },
    {
        "id": "HP605", "saga": "HP", "grupo": "P6 · El Misterio del Príncipe", "nivel": "N4",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Colorear · El Pensadero y los recuerdos luminosos",
        "refs": ["referencias/hp_objetos_03.png", "hechos/HP305.png"],
        "motif": (
            "Full-page continuous adult coloring scene (crisp fine black contours, open white shapes, zero heavy dark shading): the intricately carved stone Pensieve basin "
            "(faithful to bottom-left quadrant of `referencias/hp_objetos_03.png`) sitting on a carved pedestal in a grand arched study; "
            "delicate luminous ribbons of memory swirling upward among arched shelves of antique blank books, crystal potion phials, and tall leaded Gothic windows looking onto starry night clouds."
        ),
    },
    # P7: Reliquias de la Muerte · Parte 1
    {
        "id": "HP701", "saga": "HP", "grupo": "P7 · Reliquias · Parte 1", "nivel": "N1",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Franja símbolo de las Reliquias y tienda de campaña en el bosque",
        "refs": ["referencias/hp_bosque.png", "hechos/HP301.png"],
        "motif": (
            "Top vignette (<=6% height): a tiny delicate geometric Deathly Hallows emblem (triangle, circle, vertical line drawn organically in fine ink) flanked by slender wintry twigs.\n"
            "Bottom vignette (<=7% height): miniature lone canvas camping tent nestled between tiny pine silhouettes with a gentle wisp of lantern glow fading into white."
        ),
    },
    {
        "id": "HP702", "saga": "HP", "grupo": "P7 · Reliquias · Parte 1", "nivel": "N2",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Asimétrico Guardapelo de Slytherin, Desiluminador y nieve del Valle de Godric",
        "refs": ["referencias/hp_objetos_04.png", "hechos/HP102.png"],
        "motif": (
            "Bottom-left focal vignette: ornate oval Slytherin locket with coiled snake (faithful to top-right quadrant of `referencias/hp_objetos_04.png`) beside a small vintage brass lighter (Deluminator).\n"
            "Top-right complementary detail: delicate falling snowflakes and a tiny snowy church steeple silhouette with bare winter vines along the outer right 7% margin."
        ),
    },
    {
        "id": "HP703", "saga": "HP", "grupo": "P7 · Reliquias · Parte 1", "nivel": "N3",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Perimetral Bosque de Dean helado y los Tres Hermanos",
        "refs": ["referencias/hp_bosque.png", "referencias/hp_objetos_05.png", "referencias/cr_volterra_perimetral.png"],
        "motif": (
            "Side margins (<=9% each): tall frost-dusted ancient silver birch and pine trunks with delicate hanging lichen.\n"
            "Top band (<=10%): interlocking wintry branches against clear white sky.\n"
            "Bottom scenic strip (<=15%): quiet snowy forest glade with a small frozen pool glinting beside an ornate stone archway bridge and three tiny silhouetted storybook travelers standing peacefully together."
        ),
    },
    {
        "id": "HP705", "saga": "HP", "grupo": "P7 · Reliquias · Parte 1", "nivel": "N4",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Colorear · El Cuento de los Tres Hermanos en el puente",
        "refs": ["referencias/hp_objetos_05.png", "hechos/HP305.png"],
        "motif": (
            "Full-page continuous woodcut/fairy-tale inspired adult coloring scene (clean open white shapes, crisp black lines, zero solid black fills): "
            "an arched ancient stone bridge crossing a swirling twilight river between twisted storybook trees; three cloaked brothers facing a tall ethereal hooded figure drawn in graceful flowing open linework, "
            "surrounded by starry skies, crescent moon, curling mist ribbons, and intricate botanical borders along the riverbank."
        ),
    },
    # P8: Reliquias de la Muerte · Parte 2
    {
        "id": "HP801", "saga": "HP", "grupo": "P8 · Reliquias · Parte 2", "nivel": "N1",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Franja Diadema de Ravenclaw, Copa de Hufflepuff y Espada",
        "refs": ["referencias/hp_objetos_04.png", "referencias/hp_objetos_05.png", "hechos/HP301.png"],
        "motif": (
            "Top vignette (<=6% height): miniature winged eagle Diadem of Ravenclaw (faithful to bottom-right quadrant of `referencias/hp_objetos_04.png`) flanked by fine stars.\n"
            "Bottom vignette (<=7% height): miniature ornate Hufflepuff Cup beside a slim horizontal Sword of Gryffindor flanked by delicate laurel sprigs."
        ),
    },
    {
        "id": "HP802", "saga": "HP", "grupo": "P8 · Reliquias · Parte 2", "nivel": "N2",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Asimétrico las tres Reliquias (Varita de Saúco, Piedra y Capa)",
        "refs": ["referencias/hp_objetos_05.png", "hechos/HP102.png"],
        "motif": (
            "Bottom-left focal vignette: the Elder Wand, faceted Resurrection Stone ring, and folded flowing patterned Invisibility Cloak (faithful to top-left quadrant of `referencias/hp_objetos_05.png`).\n"
            "Top-right complementary detail: delicate sunrise rays and soaring distant owl silhouette connected by ultra-thin botanical ivy down the outer right 7% edge."
        ),
    },
    {
        "id": "HP803", "saga": "HP", "grupo": "P8 · Reliquias · Parte 2", "nivel": "N3",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Perimetral Gringotts y puente de Hogwarts al amanecer",
        "refs": ["referencias/hp_portada.png", "referencias/hp_principales_01.png", "referencias/cr_volterra_perimetral.png"],
        "motif": (
            "Left & right side margins (<=9% each): noble carved white marble columns (echoing Gringotts) giving way subtly to cracked weathered castle masonry and ivy.\n"
            "Top band (<=10%): radiant delicate morning sunbeams rising over distant peaks, with one tiny distant escaping pale dragon silhouette near the upper-left corner.\n"
            "Bottom panorama (<=15%): the iconic stone viaduct bridge and triumphant serene silhouette of Hogwarts castle standing against the calm sunrise lake."
        ),
    },
    {
        "id": "HP805", "saga": "HP", "grupo": "P8 · Reliquias · Parte 2", "nivel": "N4",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Colorear · Panorámica épica final de Hogwarts al amanecer",
        "refs": ["referencias/hp_portada.png", "referencias/hp_principales_01.png", "hechos/HP305.png"],
        "motif": (
            "Full-page continuous grand finale adult coloring illustration (crisp fine black lines, open white shapes, zero heavy dark fills): "
            "a breathtaking sunrise view of Hogwarts castle atop the Highlands cliff, radiant open morning sunbeams fanning behind the spires across calm layered clouds; "
            "the stone viaduct below with the tiny distant Hogwarts Express departing along the shore, mirrored softly in the wide Black Lake bordered by wildflowers, ferns, and Scottish pines."
        ),
    },
    # Solapas HP
    {
        "id": "HP901", "saga": "HP", "grupo": "Solapas de cubierta", "nivel": "N5",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Solapa delantera · Objetos icónicos P1 a P4",
        "refs": ["referencias/hp_objetos_03.png", "referencias/hp_objetos_04.png", "hechos/HP102.png"],
        "motif": (
            "Four vertical milestones flowing top to bottom connected by delicate starry magic swirls:\n"
            "1) Blank wax-sealed letter + round spectacles (P1).\n"
            "2) Pierced diary with basilisk fang + phoenix feather (P2).\n"
            "3) Time-Turner + tiny stag silhouette (P3).\n"
            "4) Goblet of Fire + ornate Golden Egg (P4)."
        ),
    },
    {
        "id": "HP902", "saga": "HP", "grupo": "Solapas de cubierta", "nivel": "N5",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Solapa trasera · Objetos icónicos P5 a P8",
        "refs": ["referencias/hp_objetos_04.png", "referencias/hp_objetos_05.png", "referencias/hp_portada.png"],
        "motif": (
            "Four vertical milestones flowing top to bottom connected by delicate starry magic swirls:\n"
            "1) Glowing glass prophecy orb + crossed wands (P5).\n"
            "2) Carved Pensieve + teardrop potion vial (P6).\n"
            "3) Slytherin locket + canvas tent under pines (P7).\n"
            "4) Elder Wand, Resurrection Stone ring & folded cloak + distant sunrise Hogwarts spire (P8)."
        ),
    },

    # ==================== MARVEL (15) ====================
    {
        "id": "MV101", "saga": "MV", "grupo": "Arco 1 · Loki y TVA", "nivel": "N1",
        "prioridad": "✅ YA HECHO", "estado": "hecho", "archivo_hecho": "hechos/MV101.png",
        "titulo": "Franja casco de Loki, TemPad y reloj analógico TVA",
        "refs": ["referencias/mv_tva.png", "referencias/mv_arbol_temporal.png"],
        "motif": "Top: empty classic Loki horned helmet with delicate twisting timeline ribbons. Bottom: blank open TemPad beside blank analog TVA desk clock.",
    },
    {
        "id": "MV105", "saga": "MV", "grupo": "Arco 1 · Loki y TVA", "nivel": "N4",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Colorear · El Árbol Temporal y el trono de las líneas",
        "refs": ["referencias/mv_arbol_temporal.png", "referencias/mv_tva.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean open white shapes, crisp black lines): the cosmic Yggdrasil-like Tree of Timelines glowing upward into radiant swirling ribbons of time, "
            "framed by the fractured obsidian cliffs of the Citadel at the End of Time; at the base, the empty classic Loki horned helmet (LOKI_CANON) resting gracefully on a stone step beside an open blank TemPad."
        ),
    },
    {
        "id": "MV201", "saga": "MV", "grupo": "Arco 2 · Hulk y Gamma", "nivel": "N1",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Franja laboratorio gamma y casco de Sakaar",
        "refs": ["referencias/mv_sakaar.png", "hechos/MV101.png"],
        "motif": (
            "Top vignette (<=6% height): tiny miniature crested Hulk Sakaar gladiator helmet flanked by delicate horizontal riveted metal plates.\n"
            "Bottom vignette (<=7% height): tiny neat row of scientific glass flasks, blank analog pressure dial, and safety goggles resting on a lab ledge."
        ),
    },
    {
        "id": "MV202", "saga": "MV", "grupo": "Arco 2 · Hulk y Gamma", "nivel": "N2",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Asimétrico microscopio de Banner y tubos gamma",
        "refs": ["referencias/mv_tva.png", "referencias/mv_sakaar.png"],
        "motif": (
            "Bottom-left focal vignette: detailed vintage-modern laboratory microscope beside two cylindrical glass containment flasks and broken safety goggles (no formulas or letters).\n"
            "Top-right complementary detail: cracked concrete corner with slim coiled lab tubing running tightly down the outer right 7% edge."
        ),
    },
    {
        "id": "MV203", "saga": "MV", "grupo": "Arco 2 · Hulk y Gamma", "nivel": "N3",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Perimetral laboratorio gamma de Bruce Banner",
        "refs": ["referencias/mv_tva.png", "referencias/mv_sakaar.png"],
        "motif": (
            "Top band (<=10%): cracked cylindrical gamma chamber tubing and blank scientific cooling coils across upper corners.\n"
            "Side margins (<=9% each): ultra-narrow lab conduits and fractured concrete columns.\n"
            "Bottom scenic strip (<=15%): richly detailed scientist bench with glass flasks, electron microscope, blank analog dials, and subtle rubble fading cleanly upward into pure white. No people or formulas."
        ),
    },
    {
        "id": "MV205", "saga": "MV", "grupo": "Arco 2 · Hulk y Gamma", "nivel": "N4",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Colorear · Hulk gladiador en la arena de Sakaar (HULK_CANON)",
        "refs": ["referencias/mv_sakaar.png", "referencias/mv_asgard_stark.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean open white shapes, fine crisp black lines, zero solid black masses): "
            "HULK_CANON standing heroically yet calmly on rocky ground in the Sakaar arena — realistic mature adult muscular anatomy (NOT cartoonish), "
            "short tousled dark hair, wearing his exact crested Sakaar gladiator helmet and shoulder armor matching `referencias/mv_sakaar.png`, holding his ceremonial arena hammer loosely at his side; "
            "behind him the towering scrap-built alien arena walls, banners without text, and two ringed moons in an open sky."
        ),
    },
    {
        "id": "MV301", "saga": "MV", "grupo": "Arco 3 · Wakanda y Strange", "nivel": "N1",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Franja Escudo, Mjolnir y Reactor Arc",
        "refs": ["referencias/mv_asgard_stark.png", "hechos/MV101.png"],
        "motif": (
            "Top vignette (<=6% height): tiny geometric circular shield crest crossed delicately behind Mjolnir with leather strap (minimalist horizontal line engraving).\n"
            "Bottom vignette (<=7% height): tiny circular sleek Arc Reactor module flanked by fine mechanical cables fading cleanly into white."
        ),
    },
    {
        "id": "MV302", "saga": "MV", "grupo": "Arco 3 · Wakanda y Strange", "nivel": "N2",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Asimétrico Sanctum Sanctorum moderno (DOCTOR_STRANGE_CANON)",
        "refs": ["referencias/mv_nueva_york.png", "referencias/mv_asgard_stark.png"],
        "motif": (
            "Bottom-left focal vignette: ornate modern antique brass timepiece, delicate swirling geometric mandala halo, and stacked spell-free leather books.\n"
            "Top-right complementary detail: circular curved leaded Sanctum window rose (no letters) with slim Greenwich brick ivy down the outer right 7% edge."
        ),
    },
    {
        "id": "MV305", "saga": "MV", "grupo": "Arco 3 · Wakanda y Strange", "nivel": "N4",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Colorear · Panorámica de Wakanda y Birnin Zana",
        "refs": ["referencias/mv_wakanda_antiguo.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean open white shapes, crisp fine lines): breathtaking overlook of Birnin Zana with curved afrofuturist skyscrapers, "
            "tiered round royal halls, majestic cascading waterfalls plunging into tropical pools, graceful acacias and lush ferns, and sleek flying Wakandan craft overhead under open clouds."
        ),
    },
    {
        "id": "MV401", "saga": "MV", "grupo": "Arco 4 · Vengadores y Espacio", "nivel": "N1",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Franja lanzatelarañas y constelaciones de Guardianes",
        "refs": ["referencias/mv_nueva_york.png", "hechos/MV101.png"],
        "motif": (
            "Top vignette (<=6% height): tiny sleek mechanical wrist web-shooter nestled between delicate horizontal silk web strands.\n"
            "Bottom vignette (<=7% height): tiny silhouette of a sleek cosmic starship gliding across faint starlines and crescent moon horizon."
        ),
    },
    {
        "id": "MV402", "saga": "MV", "grupo": "Arco 4 · Vengadores y Espacio", "nivel": "N2",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Asimétrico Guardianes y nave espacial",
        "refs": ["referencias/mv_arbol_temporal.png", "referencias/mv_asgard_stark.png"],
        "motif": (
            "Bottom-left focal vignette: miniature empty retro cassette tape (blank label, zero text) beside a tiny potted sapling twig and metallic star-orb.\n"
            "Top-right complementary detail: delicate cosmic nebula swirls and distant sleek starship linked by fine dotted star-trajectories down the outer right 7% edge."
        ),
    },
    {
        "id": "MV403", "saga": "MV", "grupo": "Arco 4 · Vengadores y Espacio", "nivel": "N3",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Perimetral Wakanda v4 corregido en A5 real",
        "refs": ["referencias/mv_wakanda_antiguo.png", "referencias/mv_asgard_stark.png"],
        "motif": (
            "Repairing `referencias/mv_wakanda_antiguo.png` into strict tall A5 ratio with a much larger white center:\n"
            "Top band (STRICTLY <=11% height — much smaller and higher than old version!): compact sculpted EMPTY Black Panther ceremonial mask flanked by low slender acacia canopies.\n"
            "Ultra-narrow side strips (<=8% each): woven textile & vibranium filigree.\n"
            "Bottom panorama (<=15%): miniature Birnin Zana skyline with curved skyscrapers, round halls, waterfalls, and tropical foliage fading cleanly upward."
        ),
    },
    {
        "id": "MV405", "saga": "MV", "grupo": "Arco 4 · Vengadores y Espacio", "nivel": "N4",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Colorear · Azoteas de Nueva York y telarañas al atardecer",
        "refs": ["referencias/mv_nueva_york.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean open white shapes, fine crisp black lines): elevated Manhattan rooftop view with water tower, brick chimneys, fire escapes, "
            "sweeping geometric spider-webs anchored between ornate cornices, and the wide Brooklyn Bridge and skyline stretching across calm river water under open clouds. No people or signs."
        ),
    },
    {
        "id": "MV503", "saga": "MV", "grupo": "Arco 5 · Cierre Endgame", "nivel": "N3",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Perimetral Torre Vengadores, Bifrost y Telar Temporal",
        "refs": ["referencias/mv_asgard_stark.png", "referencias/mv_tva.png"],
        "motif": (
            "Top band (<=10%): faint glowing cosmic portal rings and delicate starlight arcs.\n"
            "Narrow side margins (<=9% each): sleek metallic architectural struts merging subtly with Asgardian carved spires.\n"
            "Bottom panorama (<=15%): calm lakeside cabin porch overlooking mirror-still water beside a distant futuristic skyline silhouette and folded shield + helmet resting quietly on a stone."
        ),
    },
    {
        "id": "MV505", "saga": "MV", "grupo": "Arco 5 · Cierre Endgame", "nivel": "N4",
        "prioridad": "⭐ IMPRESCINDIBLE HOY", "estado": "pendiente",
        "titulo": "Colorear · Telar Temporal y cúpula de la TVA (panorámica vertical)",
        "refs": ["referencias/mv_tva.png", "referencias/mv_arbol_temporal.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean open white shapes, crisp fine lines): towering retrofuturist circular rings of the Temporal Loom rising upward from a curved observation deck "
            "with sleek 1960s analog consoles (blank dials, zero text/numbers), flowing bundles of luminous timeline strands fanning gracefully overhead beneath glass skylight arches."
        ),
    },

    # ==================== CREPÚSCULO (7) ====================
    {
        "id": "CR105", "saga": "CR", "grupo": "Película 1 · Crepúsculo", "nivel": "N4",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Colorear · Bella y Edward en el prado de flores silvestres",
        "refs": ["referencias/cr_prado_personajes.png", "referencias/cr_portada.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean open white shapes, fine crisp black lines): BELLA_CANON and EDWARD_CANON sitting peacefully together among rich wildflowers, lupines, and soft grass "
            "in the sunlit forest meadow, tall Pacific Northwest cedars framing the edges and misty mountain peaks under open clouds."
        ),
    },
    {
        "id": "CR205", "saga": "CR", "grupo": "Película 2 · Luna nueva", "nivel": "N4",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Colorear · Plaza y torre del reloj de Volterra",
        "refs": ["referencias/cr_volterra_perimetral.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean open white shapes, crisp fine lines): dramatic sunlit medieval Italian square of Volterra with sculpted arches, cobblestone fountain, "
            "cypress trees, carved stone balconies, and the tall clocktower (blank dial, zero digits/hands) rising against open wispy clouds."
        ),
    },
    {
        "id": "CR305", "saga": "CR", "grupo": "Película 3 · Eclipse", "nivel": "N4",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Colorear · La manada de lobos en First Beach bajo la niebla",
        "refs": ["referencias/cr_portada.png", "referencias/cr_luna_franja.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean open white shapes, crisp fine lines): two realistic Pacific Northwest wolves (LOBO_CANON) standing calmly on rocky driftwood cliffs above crashing foamy ocean waves "
            "and iconic distant La Push sea stacks, framed by cedars and coastal ferns under crescent moon."
        ),
    },
    {
        "id": "CR405", "saga": "CR", "grupo": "Película 4 · Amanecer P1", "nivel": "N4",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Colorear · Altar de glicinas blancas de la boda en el bosque",
        "refs": ["referencias/cr_portada.png", "referencias/cr_prado_personajes.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean open white shapes, crisp fine lines): enchanted woodland wedding clearing draped with abundant cascading white wisteria blossoms, "
            "hanging glass lanterns, curved wooden seating benches along a petal-strewn aisle, and towering forest cedars framing the open bright sky."
        ),
    },
    {
        "id": "CR505", "saga": "CR", "grupo": "Película 5 · Amanecer P2", "nivel": "N4",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Colorear · La casa Cullen entre cedros y río de montaña",
        "refs": ["referencias/cr_portada.png", "referencias/cr_prado_personajes.png"],
        "motif": (
            "Full-page continuous adult coloring scene (clean open white shapes, crisp fine lines): the sleek modern glass-and-timber Cullen house nestled gracefully among towering evergreen cedars, "
            "wide mossy boulders, delicate ferns, and a peaceful winding mountain stream under softly drifted clouds."
        ),
    },
    {
        "id": "CR901", "saga": "CR", "grupo": "Solapas de cubierta", "nivel": "N5",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Solapa delantera · Símbolos de Crepúsculo y Luna nueva",
        "refs": ["referencias/cr_portada.png", "referencias/cr_manzana_asimetrico.png"],
        "motif": (
            "Four vertical milestones flowing top to bottom:\n"
            "1) Apple with ribbon and leaves.\n"
            "2) Vintage pickup truck silhouette under raindrops.\n"
            "3) Realistic howling wolf with crescent moon.\n"
            "4) Volterra stone tower arch."
        ),
    },
    {
        "id": "CR902", "saga": "CR", "grupo": "Solapas de cubierta", "nivel": "N5",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Solapa trasera · Símbolos de Eclipse y Amanecer",
        "refs": ["referencias/cr_volterra_perimetral.png", "referencias/cr_prado_personajes.png"],
        "motif": (
            "Four vertical milestones flowing top to bottom:\n"
            "1) First Beach sea stacks and shell.\n"
            "2) White wisteria cascade and intertwined wedding bands.\n"
            "3) White chess queen and dark pawn with ribbon.\n"
            "4) Wildflower meadow horizon."
        ),
    },

    # ==================== DRAGONES (7) ====================
    {
        "id": "DR101", "saga": "DR", "grupo": "Edición V7 sin borde · Berk", "nivel": "N1",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Franja siluetas de Desdentao y Furia Luminosa en vuelo",
        "refs": ["referencias/dr_romantico.png", "hechos/HP301.png"],
        "motif": (
            "Top vignette (<=6% height): tiny elegant soaring silhouettes of DESDENTAO_CANON and FURIA_LUMINOSA_CANON curving toward each other between thin cloud wisps.\n"
            "Bottom vignette (<=7% height): tiny Viking wooden longship on calm ripples beside distant rocky island stacks."
        ),
    },
    {
        "id": "DR102", "saga": "DR", "grupo": "Edición V7 sin borde · Berk", "nivel": "N2",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Asimétrico cuaderno de exploración, brújula y escudo vikingo",
        "refs": ["referencias/dr_romantico.png", "hechos/HP102.png"],
        "motif": (
            "Bottom-left focal vignette: open leather exploration journal (blank pages, zero text), ornate compass, and feathered quill beside a round wooden Viking shield.\n"
            "Top-right complementary detail: tiny playful hanging tail outline of DESDENTAO_CANON and thin coastal pine sprig down the outer right 7% edge."
        ),
    },
    {
        "id": "DR203", "saga": "DR", "grupo": "Edición V7 sin borde · Dragones 2", "nivel": "N3",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Perimetral santuario glaciar y archipiélago del norte",
        "refs": ["referencias/dr_romantico.png", "referencias/dr_colorear_ref.png"],
        "motif": (
            "Top band (<=10%): sleek crystalline ice arches and distant circling tiny dragons.\n"
            "Narrow side margins (<=9% each): rugged sea cliffs with pine roots and northern wildflowers.\n"
            "Bottom panorama (<=15%): gentle Nordic harbor and soaring islands with DESDENTAO_CANON and FURIA_LUMINOSA_CANON resting side by side on a grassy rock ledge."
        ),
    },
    {
        "id": "DR303", "saga": "DR", "grupo": "Edición V7 sin borde · Mundo Oculto", "nivel": "N3",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Perimetral cascada abisal del Mundo Oculto",
        "refs": ["referencias/dr_romantico.png", "referencias/dr_colorear_ref.png"],
        "motif": (
            "Top band (<=10%): curved basalt cavern rim descending into feathery line-art waterfall curtains at the outer corners.\n"
            "Narrow side margins (<=9% each): bioluminescent-styled open botanical coral-like crystal spires and ferns.\n"
            "Bottom panorama (<=15%): shimmering cavern cove with both dragons perched affectionately on a crystal ledge looking across still water."
        ),
    },
    {
        "id": "DR305", "saga": "DR", "grupo": "Edición V7 sin borde · Mundo Oculto", "nivel": "N4",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Colorear · Desdentao y Furia Luminosa en el Mundo Oculto",
        "refs": ["referencias/dr_romantico.png", "referencias/dr_colorear_ref.png"],
        "motif": (
            "Full-page continuous adult coloring scene (open white shapes, crisp black lines, NO black outer border): DESDENTAO_CANON and FURIA_LUMINOSA_CANON perched lovingly together "
            "on a crystal cliff ledge overlooking the vast waterfall caldera of the Hidden World, surrounded by soaring delicate ferns, glowing crystal formations, and distant flying dragon silhouettes under open sky."
        ),
    },
    {
        "id": "DR901", "saga": "DR", "grupo": "Solapas de cubierta", "nivel": "N5",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Solapa delantera · El viaje desde Berk",
        "refs": ["referencias/dr_romantico.png", "referencias/dr_colorear_ref.png"],
        "motif": (
            "Four vertical milestones flowing top to bottom:\n"
            "1) Tail prosthetic and leather saddle strap.\n"
            "2) Open explorer compass and map scroll (blank).\n"
            "3) Wooden Viking longship on gentle waves.\n"
            "4) Watchtower island cliff."
        ),
    },
    {
        "id": "DR902", "saga": "DR", "grupo": "Solapas de cubierta", "nivel": "N5",
        "prioridad": "➕ EXTRA", "estado": "pendiente",
        "titulo": "Solapa trasera · Hacia el Mundo Oculto",
        "refs": ["referencias/dr_romantico.png", "referencias/dr_colorear_ref.png"],
        "motif": (
            "Four vertical milestones flowing top to bottom:\n"
            "1) Pair of intertwined dragon wings silhouette.\n"
            "2) Wildflowers and offering fish sketch.\n"
            "3) Crystal cavern arch.\n"
            "4) Twin small silhouettes flying toward the horizon."
        ),
    },
]

SAGA_INDEX = {
    "HP": ("HARRY_POTTER_INDICE.md", "Índice de órdenes — Harry Potter (100 págs., 8 películas)"),
    "MV": ("MARVEL_INDICE.md", "Índice de órdenes — Marvel (Loki, Hulk, Wakanda, Vengadores)"),
    "CR": ("CREPUSCULO_INDICE.md", "Índice de órdenes — Crepúsculo (5 películas)"),
    "DR": ("DRAGONES_INDICE.md", "Índice de órdenes — Cómo entrenar a tu dragón (V7 sin borde)"),
}


def build_prompt(item: dict) -> str:
    lvl = LEVEL_SPECS[item["nivel"]]
    style = STYLE_LOCKS[item["saga"]]
    refs_str = ", ".join(f"`{r}`" for r in item["refs"])
    return (
        f"Create ONE finished portrait printable illustration (`{item['id']}` — {item['titulo']}) "
        f"in exact A5 proportion (148:210; generate vertical 2:3), pure black ink / graphite on PURE SOLID WHITE (#FFFFFF).\n\n"
        f"{style}\n\n"
        f"VISUAL REFERENCES TO INSPECT AND MATCH FIRST: {refs_str}.\n\n"
        f"{lvl['layout_en']}\n\n"
        f"SPECIFIC MOTIF FOR {item['id']}:\n{item['motif']}\n\n"
        f"{FORBIDDEN}"
    )


def main():
    catalog = []
    by_saga = {"HP": [], "MV": [], "CR": [], "DR": []}

    for it in ORDERS:
        lvl = LEVEL_SPECS[it["nivel"]]
        prompt = build_prompt(it)
        salida = it.get("archivo_hecho", f"descargas/{it['id']}.png")
        refs_md = "\n".join(f"- [`{r}`](../{r})" for r in it["refs"])

        md = (
            f"# {it['id']} — {it['titulo']}\n\n"
            f"| Campo | Valor |\n"
            f"|---|---|\n"
            f"| **Código** | `{it['id']}` |\n"
            f"| **Saga / Bloque** | {it['grupo']} |\n"
            f"| **Nivel geométrico** | {lvl['nombre']} |\n"
            f"| **Uso previsto** | {lvl['uso']} |\n"
            f"| **Formato** | {lvl['aspect']} |\n"
            f"| **Zona blanca garantizada** | `{lvl['zona_blanca']}` |\n"
            f"| **Prioridad** | {it['prioridad']} |\n"
            f"| **Estado** | `{it['estado']}` |\n"
            f"| **Archivo destino** | `{salida}` |\n\n"
            f"## Referencias visuales obligatorias (inspeccionar antes de generar)\n\n"
            f"{refs_md}\n\n"
            f"## PROMPT EXACTO PARA GENERAR `{it['id']}`\n\n"
            f"```text\n{prompt}\n```\n\n"
            f"## Checklist rápido antes de guardar en `{salida}`\n\n"
            f"- [ ] Fondo blanco puro (`#FFFFFF`), sin color ni textura gris/sepia.\n"
            f"- [ ] Cero texto, cero letras, cero números y cero rectángulo negro exterior.\n"
            f"- [ ] Zona blanca central limpia (`{lvl['zona_blanca']}`) sin ramas, llamas ni sombras entrando.\n"
            f"- [ ] Trazo fino y personajes/objetos consistentes con `BIBLIA_ESTILO_Y_UNIFORMIDAD.md`.\n"
        )

        out_md = ORDENES / f"{it['id']}.md"
        out_md.write_text(md, encoding="utf-8")

        rec = {
            "id": it["id"],
            "saga": it["saga"],
            "grupo": it["grupo"],
            "nivel": it["nivel"],
            "prioridad": it["prioridad"],
            "estado": it["estado"],
            "titulo": it["titulo"],
            "orden_md": f"ordenes/{it['id']}.md",
            "archivo_destino": salida,
            "referencias": it["refs"],
        }
        catalog.append(rec)
        by_saga[it["saga"]].append(rec)

    # Write 4 saga indexes
    for saga_code, (fname, title) in SAGA_INDEX.items():
        rows = by_saga[saga_code]
        hechos = sum(1 for r in rows if r["estado"] == "hecho")
        imp = sum(1 for r in rows if "IMPRESCINDIBLE" in r["prioridad"])
        ext = sum(1 for r in rows if "EXTRA" in r["prioridad"])
        lines = [
            f"# {title}\n",
            f"**Resumen:** `{len(rows)}` órdenes totales · `{hechos}` ya hechas · `{imp}` ⭐ imprescindibles hoy · `{ext}` ➕ extra.\n",
            "| Código | Grupo / Película | Nivel | Prioridad | Estado | Título |",
            "|---|---|:---:|---|:---:|---|",
        ]
        for r in rows:
            lines.append(
                f"| [`{r['id']}`]({r['id']}.md) | {r['grupo']} | `{r['nivel']}` | {r['prioridad']} | `{r['estado']}` | {r['titulo']} |"
            )
        lines.append("\n> Para pedir en ChatGPT: escribe `Haz <CODIGO>` o una lista como `Haz HP101, HP103, HP105`.\n")
        (ORDENES / fname).write_text("\n".join(lines), encoding="utf-8")

    (ROOT / "catalogo.json").write_text(json.dumps(catalog, ensure_ascii=False, indent=2), encoding="utf-8")

    # Build prioritized one-shot queue for Covy (instant/temporary chats: 1 image = 1 fresh chat)
    raw_base = "https://raw.githubusercontent.com/jposada03g/ana-libros-arte/main/"
    t1_ids = ["HP101", "HP103", "HP105", "HP104"]

    def get_tanda(r: dict) -> str:
        if r["estado"] == "hecho":
            return "T0_YA_HECHOS"
        if r["id"] in t1_ids:
            return "T1_HP_P1_HOY"
        if r["saga"] == "HP" and "IMPRESCINDIBLE" in r["prioridad"]:
            return "T2_HP_P2_P8_IMPRESCINDIBLES"
        if r["saga"] == "HP":
            return "T3_HP_EXTRAS"
        if r["saga"] == "MV":
            return "T4_MARVEL"
        if r["saga"] == "CR":
            return "T5_CREPUSCULO"
        return "T6_DRAGONES"

    tanda_order = {
        "T1_HP_P1_HOY": 1,
        "T2_HP_P2_P8_IMPRESCINDIBLES": 2,
        "T3_HP_EXTRAS": 3,
        "T4_MARVEL": 4,
        "T5_CREPUSCULO": 5,
        "T6_DRAGONES": 6,
        "T0_YA_HECHOS": 7,
    }
    by_id = {it["id"]: it for it in ORDERS}

    enriched = []
    for r in catalog:
        tanda = get_tanda(r)
        t1_pos = t1_ids.index(r["id"]) if r["id"] in t1_ids else 999
        enriched.append((tanda_order[tanda], t1_pos, r["id"], tanda, r))
    enriched.sort(key=lambda x: (x[0], x[1], x[2]))

    covy_queue = []
    exec_idx = 0
    for _, _, _, tanda, r in enriched:
        item = by_id[r["id"]]
        base_prompt = build_prompt(item)
        one_shot_prompt = (
            f"{base_prompt}\n\n"
            f"ONE-SHOT MODE: Generate ONLY the requested image directly without lengthy text explanations."
        )
        if r["estado"] == "pendiente":
            exec_idx += 1
            o_num = exec_idx
        else:
            o_num = None
        covy_queue.append({
            "id": r["id"],
            "tanda": tanda,
            "orden_ejecucion": o_num,
            "saga": r["saga"],
            "grupo": r["grupo"],
            "nivel": r["nivel"],
            "prioridad": r["prioridad"],
            "estado": r["estado"],
            "titulo": r["titulo"],
            "archivo_salida": r["archivo_destino"],
            "referencias_locales": r["referencias"],
            "referencias_raw_url": [raw_base + ref for ref in r["referencias"]],
            "prompt_instantaneo": one_shot_prompt,
        })

    (ROOT / "covy_cola.json").write_text(json.dumps(covy_queue, ensure_ascii=False, indent=2), encoding="utf-8")

    print(f"Generated {len(catalog)} orders and covy_cola.json ({exec_idx} pendientes, {len(covy_queue)-exec_idx} hechos):")
    for sc, rows in by_saga.items():
        print(f"  {sc}: {len(rows)} orders ({sum(1 for r in rows if r['estado']=='hecho')} hechas)")


if __name__ == "__main__":
    main()
