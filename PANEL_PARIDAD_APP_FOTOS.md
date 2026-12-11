# Panel — paridad con la app de fotos actual

**Regla (Leo, 2026-12-10):** el panel NO puede ser más pobre que la app de fotos de hoy. Las fotos se toman **en bloque**, así que las sesiones son el flujo principal. Esta lista se sacó leyendo el código de la app de fotos (`src/frontendHtml.ts`, `src/index.ts`). Cada fila debe cumplirse en el panel antes de apagar la app vieja.

Leyenda: ✅ en el prototipo `prototipo-panel.html` · 🔶 parcial/simulado · ⬜ pendiente (se construye en la etapa real).

## Vista «Sesión» (selección del lote)
| Hoy | En el panel | Prototipo |
|---|---|---|
| Solo lista productos **pendientes** de foto | igual | ✅ |
| Chips de categoría, varias a la vez; «Todas» quita el filtro | igual | ✅ |
| Buscar por código o nombre | igual | ✅ |
| Rango «posiciones desde–hasta de lo filtrado» | igual | ✅ |
| Marcar / quitar todos los visibles | igual | ✅ |
| Casilla por fila para la sesión + casilla aparte 🚫 «no disponible» (aparte para no equivocarse con el dedo) | igual | ✅ |
| Insignia «📸 n/obj fotos» si ya tiene parciales | igual | ✅ |
| Barra inferior con conteos + «Iniciar sesión →» | igual | ✅ |
| 🚫 masivo con confirmación | igual | ✅ |
| Sesión guardada en el servidor, compartida entre teléfonos | igual (base de datos) | ⬜ |
| Sesión activa: «N seleccionados», ver lista, saltar a uno, quitar ×, «Terminar sesión» | igual | ✅ |

## Vista «Captura» (cola)
| Hoy | En el panel | Prototipo |
|---|---|---|
| Resumen global: Total / Completos / Pendientes + «fuera del conteo» | igual | ✅ |
| «Fotos por producto» por defecto, para todos los teléfonos | igual | ✅ |
| «Producto N de M pendientes de tu sesión» | igual | ✅ |
| Código, nombre, contador n/objetivo, puntos de avance | igual | ✅ |
| Cantidad de fotos **por producto** con − / + | igual | ✅ |
| Número de foto opcional (`CODIGO/0.jpg` si va vacío) | igual | ✅ |
| Aviso si el número ya existe y confirmación para reemplazar | igual | ✅ |
| Tope de 8 fotos por producto | igual (se puede ampliar en la base de datos) | ✅ |
| «Tomar foto (N restantes)» / «Agregar foto extra» | igual | ✅ |
| Al completar, salta solo al siguiente; la foto sigue subiendo en segundo plano | igual | ✅ |
| Marcar «no disponible» con confirmación (sale de la cola) y volver a disponible | igual | ✅ |
| «No fotografiar» bloquea la cámara | pasa a ser un campo del producto, editable en el panel | ✅ |
| Abrir un producto a mano (desde Buscar o la lista) y «Volver a la cola automática» | igual | ✅ |
| Fotos guardadas del producto: ampliar, eliminar una (con confirmación y pausa anti-doble-toque), eliminar todas (a papelera) | igual + **Deshacer** | ✅ |

## Cola de subida
| Hoy | En el panel | Prototipo |
|---|---|---|
| Sube en segundo plano, una a una, con porcentaje | igual | 🔶 (simulado) |
| Si falla o no hay señal: espera, reintenta sola, botón «Reintentar ahora» | igual | 🔶 (simulado, con interruptor «sin conexión») |
| Guarda las fotos en el teléfono mientras suben (no se pierden al recargar) | igual | ⬜ |
| Aviso distinto si la foto ya subió pero falló el Sheet | desaparece (ya no hay Sheet de por medio) | — |
| «Descartar» una foto con error | igual | ✅ |

## Vista «Buscar»
| Hoy | En el panel | Prototipo |
|---|---|---|
| Buscar por código, nombre o **número de fila** | código, nombre o fila (mientras exista el Sheet) | ✅ (código y nombre) |
| Abrir el producto en Captura | igual | ✅ |

## Vista «Galería»
| Hoy | En el panel | Prototipo |
|---|---|---|
| Cuadrícula, búsqueda, chips de categoría, «🔶 Solo incompletos» | igual | ✅ |
| Selección múltiple (Ctrl/Shift para rangos) | igual + modo «Seleccionar» para el celular | ✅ |
| Descargar ZIP por categoría o por selección | igual | 🔶 (simulado) |
| Detalle: ◀ ▶ cambiar orden, 🔁 sustituir, × eliminar, ⬇ original, + foto extra, eliminar todas | igual + **Deshacer** | ✅ |
| Eliminar va a papelera, no se pierde | igual (papelera visible) | 🔶 |

## Nuevo en el panel (no existía)
| Función | Estado |
|---|---|
| **Segunda pasada de color**: cola de variantes con foto y sin color, con el color ya sugerido (confirmar con un toque, o tocar la foto con lupa para ajustar) | ✅ |
| **Cuadrícula de confirmación**: revisar muchas sugerencias de golpe y desmarcar las dudosas | ✅ |
| «No lleva color» por variante (decoración, pestañas, puntas…) | ✅ |
| Nueva variante con código automático | ✅ |
| Historial de cambios (quién, cuándo) y **Deshacer** en todo | ✅ |
| Roles: Super / Admin / General | ✅ |
| Login, auditoría real, base de datos | ⬜ |

## Preguntas abiertas para Leo
1. ¿Quién toma las fotos: rol **Admin** o **General**? (Hoy el rol General solo oculta y marca disponible; el prototipo deja fotos y color a Admin y Super.)
2. ¿Cuántos teléfonos/personas hacen una sesión a la vez y qué tan grande es una sesión típica (decenas, cientos)?
3. ¿El «No fotografiar» lo decide solo Super/Admin?

---
## Estado del prototipo v2 (2026-12-10 noche)
Cubierto en `prototipo-panel.html` (datos de mentira): selección de sesión (categorías múltiples, búsqueda, rango, marcar/quitar visibles, casilla 🚫 + confirmación masiva, barra «Iniciar sesión», lista de la sesión con saltar/quitar/terminar), captura (cola «N de M», cantidad por producto ± y global, puntos, número opcional → `/0.jpg`, aviso de reemplazo por número repetido, máximo 8, cámara/ejemplo, avance automático, no disponible con confirmación, «No fotografiar» bloquea, volver a la cola, fotos guardadas con eliminar), cola de subida simulada (progreso, sin conexión → espera/reintento, marcar error, descartar), Buscar, Galería (chips, solo incompletos, selección con Shift, ZIP simulado, detalle con ◀▶ orden, 🔁 sustituir, eliminar con confirmación, ⬇ original, agregar foto, eliminar todas), **segunda pasada de color** (una por una con color sugerido + lupa + acabados + «No lleva color» + «Dejar para después»; cuadrícula de confirmación masiva) y cambio de color desde la galería. Deshacer (12 pasos) e Historial.
**No probado:** cámara real del teléfono, subida real, varios teléfonos a la vez, rendimiento con 1.800 productos.

---
## Decisiones de Leo (2026-12-10 noche) — respuestas a las preguntas abiertas
- **Quién fotografía:** Super y Admin. **General NO** (solo ve la galería).
- **Tamaño de sesión:** hasta ~200 fotos en un día, de varios productos, variantes y categorías a la vez.
- **Qué se fotografía lo decide Super** («No fotografiar» y selección de la sesión). Admin captura la cantidad de fotos que necesite por producto (a confirmar si se mantiene el tope de 8 por producto).
- **Identificación de la foto:** como en la app actual, la foto se guarda con el **SKU viejo** (código padre + variante, tal cual está en la columna SKU del Sheet): `SKU/N.jpg`.

## Diseño de identificación (propuesta, para el panel real)
- La **llave de la foto es el SKU completo tal como está en el Sheet** (no se arma sumando padre + variante: hoy hay ~71 filas donde SKU ≠ Variante, p. ej. ACRI028-AC13 / AC130; sumar podría dar un código distinto). El prototipo solo lo muestra: «Se guardará como SKU/N.jpg».
- En el panel real cada variante tendrá además un **ID interno que nunca cambia**; el SKU es único y se valida al crear (sin repetidos; el código nuevo se genera solo). Cada foto guarda su ruta, así si algún día se corrige un SKU no se pierden fotos.
- Compatibilidad: las ~1.800 fotos actuales (`SKU/N.jpg` en R2) siguen sirviendo igual; el catálogo y la importación a Shopify se enlazan por SKU.
- Para 200 fotos: la cola de subida debe guardar las fotos en el teléfono (IndexedDB) reducidas antes de subir, reintentar sola y sobrevivir a recargar la página. El prototipo ya muestra «X de Y fotos» de la sesión.

### Confirmado por Leo (2026-12-10)
- Tope de **8 fotos por producto**: se mantiene (rara vez pasan de 1–2).
- **No hay exportación a Shopify en el panel**: Leo sube las fotos a Shopify a mano. Solo importa el catálogo web.
