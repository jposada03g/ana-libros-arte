# Ana — Catálogo de Órdenes de Arte en GitHub (`ana-libros-arte`)

**Repositorio público:** https://github.com/jposada03g/ana-libros-arte

Repositorio centralizado para generar **todas las ilustraciones y marcos** de los 4 libros de pasatiempos de regalo para Ana con **uniformidad absoluta de estilo, tamaños A5 reales y personajes consistentes**.

---

## 1. Cómo usarlo con ChatGPT en 10 segundos

1. Pega **una sola vez** al principio de tu chat en ChatGPT este mensaje:

```text
Accede a mi repositorio de GitHub `jposada03g/ana-libros-arte`.
Antes de generar ninguna imagen, lee `BIBLIA_ESTILO_Y_UNIFORMIDAD.md`.
Cada vez que te diga "Haz <CODIGO>" (por ejemplo "Haz HP101" o "Haz HP101, HP103, HP105"):
1. Abre `ordenes/<CODIGO>.md`.
2. Inspecciona TODAS las imágenes listadas en "Referencias visuales obligatorias" dentro de `referencias/` y `hechos/` para mantener exactamente el mismo estilo de grabado fino, el mismo grosor de línea y los mismos personajes (ej. mismo Hulk, mismo casco de Loki, mismo Desdentao).
3. Genera la imagen siguiendo exactamente el bloque PROMPT EXACTO del archivo, respetando las zonas blancas puras en % y sin texto, sin números y sin rectángulo negro exterior.
4. Entrega la imagen para que la guarde como `descargas/<CODIGO>.png`.
```

2. Después solo escríbele:
   - **`Haz HP101`** (una por una, máxima calidad)
   - O **`Haz HP101, HP103, HP105`** (para cerrar *La Piedra Filosofal*)

---

## 2. Sistema de numeración (limpio y escalable)

| Prefijo | Libro | Numeración |
|---|---|---|
| **`HP`** | **Harry Potter** (100 págs., 8 películas) | `HP<peli>01..05` (`1`=P1 ... `8`=P8; `9`=solapas de cubierta) |
| **`MV`** | **Marvel** (80–100 págs., arcos Loki/Hulk/MCU) | `MV<arco>01..05` (`1`=Loki/TVA, `2`=Hulk, `3`=Wakanda/Strange, `4`=Guardianes/Vengadores, `5`=Endgame/Final) |
| **`CR`** | **Crepúsculo** (100 págs., 5 películas) | `CR<peli>05` (láminas colorear) y `CR901–902` (solapas) |
| **`DR`** | **Cómo entrenar a tu dragón** | `DR101..305` (marcos sin borde + colorear) y `DR901–902` (solapas) |

**Último dígito = tipo de lámina:**
- `01` → **N1 · Franja / Aire** (4 sudokus y crucigramas grandes)
- `02` → **N2 · Asimétrico Ligero** (sudokus individuales, palabras cruzadas, completar)
- `03` / `04` → **N3 · Escena Perimetral Cargada** (momentos icónicos y preguntas)
- `05` → **N4 · Lámina completa de Colorear** (cierre de película / arco)
- `901` / `902` → **N5 · Solapas físicas** delantera y trasera de cubierta

---

## 3. Prioridad HOY — Imprimir *Harry Potter y la piedra filosofal*

### ✅ Ya hechas hoy en `hechos/` (no hay que volver a pedirlas)
- `hechos/HP102.png` — HP P1 · N2 Asimétrico (Cartas, gafas, llave alada y Snitch)
- `hechos/HP301.png` — HP P3 · N1 Franja (Giratiempo y huellas/pluma)
- `hechos/HP305.png` — HP P3 · N4 Colorear (Ciervo Patronus en el Lago Negro)
- `hechos/MV101.png` — Marvel · N1 Franja (Casco de Loki, TemPad y reloj TVA)

### ⭐ Primera tanda para pedir HOY en ChatGPT (*Película I*)
1. **`HP101`** → [ordenes/HP101.md](ordenes/HP101.md) — N1 Franja (Snitch + barcas con farolillos)
2. **`HP103`** → [ordenes/HP103.md](ordenes/HP103.md) — N3 Perimetral (Callejón Diagon + Expreso)
3. **`HP105`** → [ordenes/HP105.md](ordenes/HP105.md) — N4 Colorear (Gran Comedor y Sombrero Seleccionador)
4. *(Opcional extra)* **`HP104`** → [ordenes/HP104.md](ordenes/HP104.md) — N3 Perimetral (Gran Comedor + ajedrez y Espejo de Oesed)

---

## 4. Índices completos y documentos

- [ORDEN_PARA_COVY.md](ORDEN_PARA_COVY.md) — Protocolo de despacho para **Covy** en chats instantáneos (1 imagen = 1 chat efímero)
- [covy_cola.json](covy_cola.json) — Cola priorizada por tandas con URLs raw y `prompt_instantaneo` autocontenido para cada código
- [BIBLIA_ESTILO_Y_UNIFORMIDAD.md](BIBLIA_ESTILO_Y_UNIFORMIDAD.md) — Reglas técnicas, geometría N1–N5 y *character locks* (Hulk, Loki, Bella/Edward/Jacob, Desdentao...)
- [plan_libros/HARRY_POTTER_100PAG_PLAN.md](plan_libros/HARRY_POTTER_100PAG_PLAN.md) — Mapa cronológico de las 100 páginas de Harry Potter + detalle P1 + correcciones frente a V3
- [ordenes/HARRY_POTTER_INDICE.md](ordenes/HARRY_POTTER_INDICE.md) — Todas las órdenes de Harry Potter (`33` fichas)
- [ordenes/MARVEL_INDICE.md](ordenes/MARVEL_INDICE.md) — Todas las órdenes de Marvel (`15` fichas)
- [ordenes/CREPUSCULO_INDICE.md](ordenes/CREPUSCULO_INDICE.md) — Todas las órdenes de Crepúsculo (`7` fichas)
- [ordenes/DRAGONES_INDICE.md](ordenes/DRAGONES_INDICE.md) — Todas las órdenes de Dragones (`7` fichas)
- [catalogo.json](catalogo.json) — Catálogo estructurado para automatización
- [descargas/README.md](descargas/README.md) — Dónde guardar los PNG que descargues de ChatGPT
