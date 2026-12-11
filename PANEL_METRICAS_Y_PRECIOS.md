# Panel: métricas de uso y actualización de precios (requisitos de Leo, 2026-12-10)

## 1. Métricas en el panel
**Pedido de Leo:** Super y Admin ven qué se mueve en el catálogo; General ve algo más limitado. Ejemplos: producto más agregado al carrito, variantes más agregadas, lo más pedido, y «otras cosas importantes que se deban medir».

### Hecho clave: hasta 2026-12-10 NO se registraba nada (desde 2026-12-11 hay registro en la vista previa; producción pendiente de OK)
El catálogo es una página estática; el pedido sale por WhatsApp y no deja huella en ningún sistema. Esos datos **no existen todavía** y no se pueden reconstruir hacia atrás. Cada semana sin registrar es historia perdida → conviene **empezar a registrar eventos antes de que el panel esté terminado** (el panel solo los mostrará después).

### Qué se registraría (eventos anónimos, sin cookies ni IP, sin datos personales)
| Evento | Para qué sirve |
|---|---|
| Visita (una por sesión, con ciudad aproximada y tipo de dispositivo) | tráfico, de dónde vienen |
| Ficha abierta (producto + variante) | qué interesa aunque no se compre |
| Agregado al carrito (SKU, cantidad) | lo más agregado, por producto y por variante |
| Carrito sin enviar (agregó y se fue) | productos que se abandonan |
| **Pedido enviado por WhatsApp** (lista de SKU y cantidades, total estimado) | lo más pedido, valor de pedidos |
| Búsqueda (texto) y **búsquedas sin resultados** | lo que la gente quiere y no encuentra |
| Filtros/categorías usadas | cómo navegan |
| Intento de ver producto oculto/agotado | demanda perdida |

**Límite que hay que decir claro:** «pedido enviado» = la persona tocó enviar por WhatsApp; **no es venta confirmada** (eso solo está en Siigo/WhatsApp). Se mide *intención de compra*.

### Tableros propuestos (pendiente: elegir diseño con Leo antes de construir)
- **Resumen:** visitas, fichas vistas, carritos, pedidos enviados, % que llega al pedido; comparación con periodo anterior.
- **Top productos y variantes** (agregados al carrito / pedidos / fichas vistas), por rango de fechas y categoría.
- **Embudo:** visita → ficha → carrito → pedido.
- **Búsquedas:** más buscadas y sin resultado.
- **Oportunidades:** muy vistos pero poco agregados; muy agregados pero sin foto/agotados; productos sin ningún movimiento en 90 días (candidatos a ocultar).
- **Cruce con el panel:** mostrar junto al producto cuántas veces se pidió (útil para decidir qué fotografiar primero).

### Quién ve qué (propuesta)
- **Super y Admin:** todo lo anterior.
- **General:** solo Resumen y Top productos (sin ciudades ni detalle de pedidos).
- **Privacidad:** el pedido por WhatsApp lleva nombre y ciudad que el cliente escribe; **no se guardan** en las métricas (solo SKU, cantidades y ciudad aproximada del borde de Cloudflare). A confirmar con Leo.

### Cómo se construiría (técnico, resumen)
Un `POST /api/evento` (Pages Function, ya existe `functions/api/ciudad.js` como patrón) con `sendBeacon`, tabla `eventos` en D1, id de sesión aleatorio por visita, filtro de bots y límite de frecuencia. Agregación diaria para que el tablero cargue rápido. Cambia el catálogo público → se prueba primero en `prueba`, luego producción con OK de Leo.

## 2. Actualización de precios — decisión de Leo
**Se usa el Excel/Sheet actual.** Cuando cambien precios en Siigo, Cindy exporta **todos los productos con su precio**; Leo me pasa el archivo y yo actualizo los precios rápido **sin tocar nombres, SKU, fotos, visibilidad ni nada más**.

### Procedimiento (a seguir cada vez)
1. **Copia de seguridad** del Sheet (versión con nombre) antes de cambiar.
2. **Cruce por SKU** (Código Único) entre el Excel de Siigo y el Sheet. Se normalizan diferencias típicas (ceros a la izquierda, espacios, mayúsculas) y se reporta lo que no cruza.
3. **Informe antes de aplicar** (nada se escribe todavía): precios que cambian (antes → después, % de variación), cambios sospechosos (más de ±X % o precio 0/vacío), SKU de Siigo que no existen en el Sheet (productos nuevos: **no se crean solos**), SKU del Sheet que no vienen en Siigo (**se dejan igual**), duplicados.
4. **Leo aprueba** el informe.
5. **Se escribe solo en las columnas de precio** (Precio de venta 1 y, si Siigo lo trae, 2) y se verifica que nombres, SKU, fotos y visibilidad quedaron idénticos (comparación antes/después).
6. Registro en la bitácora: fecha, cuántos cambiaron, cuántos sospechosos.
- **Nunca** se sobrescribe un precio con 0 o vacío.
- Forma de escribir (a decidir al hacerlo la primera vez): (A) yo preparo la columna de precios en el **mismo orden de filas del Sheet** con las comprobaciones y Leo la pega (sin configuración, él controla); (B) escritura automática por API con cuenta de servicio (requiere configurarla). Recomendado: A ahora; en la Fase 5, cuando los precios vivan en el panel, esto pasa a ser la función **«Importar precios»** (vista previa de cambios + confirmar + Deshacer), con el mismo informe.

### Qué hace falta de Leo/Cindy
- **Un Excel de ejemplo exportado de Siigo** (para comprobar que los códigos cruzan con el SKU y qué columnas de precio trae: ¿solo precio 1 o también el mayorista?).
- Cada cuánto cambian los precios (solo para saber la frecuencia; ya no bloquea nada).
