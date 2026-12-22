# Protocolo de despacho para Covy (chats instantáneos)

Este documento está preparado para que **Covy** despache la cola de imágenes en **chats instantáneos / temporales** (un chat nuevo por cada imagen), evitando acumular historial o gastar cuota normal de conversación: **solo generación directa de imagen**.

- **Repositorio:** https://github.com/jposada03g/ana-libros-arte
- **Cola estructurada (JSON):** [`covy_cola.json`](covy_cola.json)
- **Carpeta destino local:** `descargas/<ID>.png`
- **Activos ya hechos (SALTAR):** `HP102`, `HP301`, `HP305`, `MV101` (ya están en `hechos/`)

---

## 1. Regla de ejecución (1 imagen = 1 chat instantáneo)

Para cada entrada de `covy_cola.json` con `"estado": "pendiente"`, siguiendo `"orden_ejecucion"` en orden ascendente:

1. **Abrir un chat instantáneo / temporal nuevo** (nunca reutilizar un chat anterior ni acumular contexto).
2. **Adjuntar las imágenes** indicadas en `referencias_locales` (si trabajas sobre el clon local) o pasar las URLs de `referencias_raw_url` (si trabajas directo desde GitHub).
3. **Pegar literalmente `prompt_instantaneo`** (ya es 100 % autocontenido e incluye el bloqueo de estilo/personajes, las zonas blancas en `%` y la instrucción `ONE-SHOT MODE`).
4. **Descargar el resultado** y guardarlo en `archivo_salida` (`descargas/<ID>.png`).
5. **Cerrar el chat instantáneo** antes de pasar al siguiente `ID`.

---

## 2. Orden de tandas

| Tanda | Qué incluye | Cantidad | Prioridad |
|---|---|---:|---|
| **`T1_HP_P1_HOY`** | `HP101`, `HP103`, `HP105`, `HP104` (*La Piedra Filosofal*) | **4** | ⭐ Imprimir HOY primero |
| **`T2_HP_P2_P8_IMPRESCINDIBLES`** | Resto de marcos/láminas ⭐ de Harry Potter (`HP201..HP805`) | **19** | ⭐ Completar HP 100 págs. hoy |
| **`T3_HP_EXTRAS`** | Marcos extra y solapas de Harry Potter (`HP202..HP902`) | **7** | ➕ Opcional |
| **`T4_MARVEL`** | Marcos y láminas de Marvel (`MV105..MV505`) | **14** | Siguiente libro |
| **`T5_CREPUSCULO`** | Láminas de colorear y solapas de Crepúsculo (`CR105..CR902`) | **7** | Siguiente libro |
| **`T6_DRAGONES`** | Marcos sin borde, colorear y solapas de Dragones (`DR101..DR902`) | **7** | Siguiente libro |
| **`T0_YA_HECHOS`** | `HP102`, `HP301`, `HP305`, `MV101` | **4** | ✅ Ya en `hechos/` |

---

## 3. Mensaje corto listo para enviarle a Covy

```text
Covy, lee https://raw.githubusercontent.com/jposada03g/ana-libros-arte/main/covy_cola.json
(o `covy_cola.json` en `C:\Users\Javier Posada\Ana\ana-libros-arte`).
Despacha las imágenes usando UN CHAT INSTANTÁNEO / TEMPORAL NUEVO POR CADA IMAGEN (sin historial, solo generación de imagen):
- Adjunta las imágenes de `referencias_locales` (o usa `referencias_raw_url`).
- Pega literalmente `prompt_instantaneo`.
- Guarda la imagen generada en `descargas/<id>.png` y cierra el chat.
Empieza por la tanda `T1_HP_P1_HOY` (`HP101`, `HP103`, `HP105`, `HP104`) y cuando termines sigue con `T2_HP_P2_P8_IMPRESCINDIBLES` en orden de `orden_ejecucion`.
Salta las que estén en `T0_YA_HECHOS` (`HP102`, `HP301`, `HP305`, `MV101`).
```
