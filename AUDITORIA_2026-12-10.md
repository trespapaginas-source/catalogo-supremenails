# Auditoría del proyecto — 2026-12-10 (revisión como arquitecto / dueño del producto)

Método: se comprobó el estado real (ramas, producción, despliegues, archivos, fotos reales), no solo lo anotado.

## 🔴 Riesgos que hay que cerrar (por orden)
1. **Producción no sale de `main`.** El `index.html` de producción es idéntico (hash) al de la rama `feat/copias-web-activar`. El `main` local (101 KB) y el de GitHub (122 KB) son versiones viejas; producción pesa 139 KB. Si alguien despliega desde `main` se pierden variantes, colores y copias web. Las ramas de trabajo llevan 18–27 commits por delante. **Acción:** consolidar `main` = estado de producción + documentos, y desplegar siempre desde `main` (necesita OK de Leo: toca GitHub, no producción).
2. **Despliegue manual sin guardarraíles.** La raíz del proyecto tiene zips de fotos, CSV y herramientas internas; un despliegue desde la raíz podría publicarlos, y producción no debe llevar `revision.html` ni `prototipo-panel.html`. **Hecho:** `tools/desplegar.sh` (lista explícita de archivos, bloquea lo interno en producción, exige `--confirmo`, exige árbol limpio, muestra el punto de retorno). Usar SOLO ese script.
3. **Fotos con una sola copia.** ~1.800 productos con foto viven solo en R2 (los zips locales son de octubre–noviembre). **Acción:** respaldo programado (R2 → segundo lugar) + exportación periódica de la base de eventos/futuro panel. Falta decidir destino (Leo).
4. **Cuenta única y compartida.** La cuenta de Cloudflare (correo del proyecto) también aloja otros 4 proyectos y la cuenta Google es la llave del Sheet. **Acción de Leo:** confirmar verificación en dos pasos en Google y Cloudflare. No es verificable desde aquí.
5. **163 fotos huérfanas en R2** sin fila en el Sheet (`FOTOS_SIN_FILA_EN_SHEET.csv`; p. ej. carpetas `-9`, `ACRI019-0`). Ocupan espacio y confunden. **Acción:** revisar con Leo y borrar tras el respaldo.

## 🟠 Datos del catálogo (revisión del 10-dic)
7 variantes de color sin círculo · 71 filas con SKU ≠ Variante (es el motivo de que la foto se guarde con el SKU completo y no armado) · 56 con Precio 2 > Precio 1 (confirmar con Cindy) · 2 nombres repetidos · 28 padres sin fila (informativo). Reparar en una sesión de 30 min con Leo usando `/revision`.

## 🟠 Hallazgo medido: color sugerido desde la foto
Se probó la sugerencia automática contra los **colores ya confirmados** (463 fotos reales de producción):
| Tipo | Aciertan (ΔE ≤ 20) | Muy errados (ΔE > 30) |
|---|---|---|
| Liso (283) | 73 % | 21 % |
| Glitter (123) | 41 % | 43 % |
| Ojo de gato / perlado / dúo | 44 % / 83 % / 67 % | 28 % / 0 % / 12 % |
Fallan sobre todo con **tapa negra, etiqueta y polvos casi blancos** (la regla por saturación elige la tapa o la etiqueta). Una regla alternativa «cuerpo del envase» sube glitter a ~56 % y ojo de gato a ~94 % pero los lisos solo a ~71–74 %. **Conclusiones:** (a) la sugerencia es ayuda, **nunca confirmación automática** → la cuadrícula del prototipo ahora empieza SIN aprobar (hay «Aprobar todas»); (b) el modo «uno por uno» es el principal; (c) hoy solo faltan 7 colores, así que la carga es pequeña y estable: no sobre-invertir en automatismo; (d) en la construcción real, medir con esta misma prueba antes de lanzar y mostrar siempre foto + círculo lado a lado. Script de la prueba en el scratchpad de la sesión (reproducible con `colores.json` + fotos públicas).

## 🟡 Panel: lo que falta definir/probar
- **El prototipo nunca se probó con personas ni con la cámara real** (usa envases dibujados). Siguiente paso de mayor valor: 3–5 personas del equipo, 20 min, en sus celulares.
- **Corte (cutover) del catálogo:** el catálogo debe leer una **instantánea publicada** (JSON en el borde de Cloudflare, con copia en caché), no consultar la base en cada visita; si el panel o la base caen, el catálogo sigue con la última instantánea. El Sheet pasa a copia de solo lectura en la etapa 3, con marcha atrás documentada.
- **Identificación:** ID interno inmutable por variante + SKU único validado + ruta guardada por foto (ya decidido, falta construir).
- **Fotos de 200 por sesión:** cola persistente en el teléfono (IndexedDB), reducción antes de subir, reintentos, sesión compartida entre teléfonos. Es lo más delicado de construir; prototipar y medir en un teléfono real antes de comprometer plazos.
- **No cubierto aún:** inicio de sesión real y papelera/recuperación de fotos, copia del historial de cambios, manual de una página para el equipo.
- **Precios:** falta el Excel de ejemplo de Siigo; el procedimiento está definido (`PANEL_METRICAS_Y_PRECIOS.md`).

## 🟡 Métricas
- Registro anónimo **hecho y probado solo en la vista previa**; en producción no se acumula historia. Pendiente OK.
- **«Pedido enviado» no es venta.** Idea para cerrar el ciclo: poner un código corto («Pedido #AB12CD») en el mensaje de WhatsApp para que Super/Admin marquen en el panel cuáles se concretaron → conversión real. Cambia el texto que ve el cliente: decidir con Leo.
- Conviene una línea en el pie del catálogo («medimos visitas de forma anónima, sin datos personales») y revisar con quien corresponda lo exigible por la ley de datos personales (no es asesoría legal; no se guarda nombre, IP ni cookies).
- Mejoras posibles después: cantidad del carrito al final, origen de la visita, productos sin movimiento en 90 días.

## 🟢 Orden y proceso
- **Dos bitácoras** (repo `BITACORA.md` y `Descargas/…/BITACORA-CATALOGO.md`) duplican contenido: riesgo de divergir. Decisión propuesta: la del repo es la fuente; la de Descargas es el resumen para Leo.
- Raíz del repo con basura ignorada (zips, CSV, capturas) → mover a una carpeta de archivo fuera del repo. Rama `fix/ocultar-sin-foto` y `PARCHE-ocultar-sin-foto-2026-11-25.diff` obsoletos (Leo decide borrar).
- Hay otros dos proyectos Pages parecidos (`catalogo-supreme-nails-edit`, `supreme-nails`): confirmar cuál es el enlace oficial de Instagram y retirar los demás.
- Pendientes ya conocidos: miniaturas del carrito aún con foto original; revisar en un iPhone real; llave de máquina (service token) para scripts de la app de fotos; avisar al equipo de fotos del nuevo inicio de sesión (correo + código) y que prueben con cuentas Admin/General.

## Orden recomendado
1. Esta semana, sin depender de nadie: consolidar `main` (OK) · activar registro en producción (OK) · decidir destino del respaldo de fotos · confirmar 2FA.
2. Prueba del prototipo con el equipo (20 min por persona) + Excel de Siigo de Cindy.
3. Sesión de 30 min para corregir hallazgos de datos y las 163 fotos huérfanas.
4. Construcción del panel por etapas, empezando por login + roles + auditoría + fotos/sesiones (prototipar la cola de 200 fotos primero).
