# Panel real — arquitectura y mapa de conexiones (2026-12-11)

Decisión de Leo (2026-12-11): panel **pequeño y pulido**, sobre lo que ya funciona. Sin base de datos nueva ni cuentas nuevas. El catálogo es informal (no factura, no lleva inventario). Shopify es aparte.

## Dónde vive
- **Dentro de la app de fotos** (Cloudflare Worker `supreme-nails-captura-fotos`, carpeta local `Supreme Nail-portatil/Supreme Nail`, ahora con git local). Ya tiene: acceso al Sheet por cuenta de servicio, el bucket R2 de fotos, Cloudflare Access (login por correo) y las APIs de sesión/objetivos.
- Ruta nueva `/panel` (HTML) + APIs `/api/panel/*`. La app vieja (`/`) **sigue intacta** hasta que el panel cubra todo `PANEL_PARIDAD_APP_FOTOS.md`.
- Se prueba siempre primero en **staging** (Sheet y bucket de prueba), luego producción con OK de Leo.

## Fuente de verdad por dato
| Dato | Dónde vive | Quién lo escribe | Quién lo lee |
|---|---|---|---|
| Productos, nombre, categoría, marca, contenido | Sheet, columnas A–L | Humanos (Sheet) | catálogo, panel |
| Precio 1 (detal) / Precio 2 (mayor) | Sheet G–H | Procedimiento Siigo (Excel de Cindy) | catálogo (solo G), panel (lectura) |
| Foto («Sí»), Cantidad de fotos | Sheet I–J | app de fotos / panel | panel |
| ID | Sheet M | (reservada) | — |
| Enlace foto 1–8 | Sheet N–U | app de fotos / panel (automático) | catálogo |
| Visible en catálogo | Sheet V | app de fotos (al subir la 1.ª foto) / panel | catálogo |
| Agotado | Sheet W | humanos / panel (rol General) | catálogo |
| **Color de la variante** (hex, acabado, nombre) | hoy `colores.json` (repo del catálogo) → **propuesto: Sheet X, Y, Z** (hoy encabezados «Columna 2–4», vacías) | panel | catálogo (con respaldo a colores.json durante la transición), revisión |
| Fotos | R2 `SKU/N.jpg` (+ copias web400/web800) | panel / app de fotos | catálogo (por enlace), panel |
| No disponible / objetivos / sesión activa | JSON en R2 (estado de la app) | app / panel | app / panel |
| Registro de cambios (quién, cuándo) | R2 (JSONL por día) — **nuevo** | panel | panel (Historial/Deshacer) |
| Eventos de carrito/pedido | D1 `eventos` (catálogo) | catálogo | tablero de métricas (futuro) |

## Reglas de conexión (no negociables)
1. **Llave de producto = SKU completo tal como está en el Sheet** (`calcularCodigoFinal`), nunca padre+variante armado.
2. **Nunca escribir a ciegas una fila:** verificar que la fila todavía tiene ese SKU antes de escribir (patrón existente `verificarCodigoEnFila`), con búsqueda completa de respaldo.
3. **Solo columnas propias del panel** (I, J, N–V, W y las de color). Jamás A–H sin pasar por el procedimiento de precios.
4. **Nunca escribir 0 ni vacío por error:** una escritura vacía solo ocurre por una acción explícita de borrado.
5. **Cada escritura queda en el registro** con quién, cuándo, antes y después → permite Deshacer.
6. **Roles** (por correo, verificado con el JWT de Access, lista en secreto del Worker, no en el repo): Super (todo), Admin (fotos, color, variantes), General (solo ver; Agotado/Ocultar).
7. **El catálogo público no se rompe:** cualquier columna nueva que lea el catálogo debe tener respaldo (si falta, se comporta como hoy). Probar en la vista previa antes de producción.

## Etapas
- **A — Solo lectura** (sin riesgo): Productos (con errores de datos, sin foto, sin color) + Galería. Datos reales del Sheet y R2.
- **B — Color**: segunda pasada de color; guarda en Sheet X–Z; el catálogo lee de ahí. *(requiere OK de Leo para renombrar los encabezados X–Z)*
- **C — Captura en bloque**: sesiones, cola, subida con reintentos (reusa las APIs actuales).
- **D — Agotado/Ocultar** (General), Historial y Deshacer.
- **E — Retiro de la app vieja** solo cuando el panel cumpla toda la lista de paridad.

## Pendiente de Leo
- OK para usar las columnas X–Z del Sheet para el color.
- Los correos y el rol de cada persona (se cargan como secreto, nunca en el repo).
