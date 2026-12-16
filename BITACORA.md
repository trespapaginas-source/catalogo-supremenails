# Bitácora del proyecto — Catálogo Supreme Nails

> Para retomar el trabajo en otro computador sin perder contexto.
> Última actualización: **2026-12-06** (colores de variantes en rama aparte; lo demás, 2026-10-20) (el catálogo con lectura del Sheet, paginación y variantes ya está en `main` — commit `441d0b4` — y **publicado en producción**). Si algo de aquí contradice lo que ves en el código o en los paneles, **manda lo que ves** y corrige este documento.
> Este repositorio es **público**: aquí no hay claves ni correos. Sí aparecen el ID de la Base de Google y el `gid` de su pestaña (`index.html`, constantes `SHEET_ID` y `SHEET_GID`): son necesarios para que la página lea el Sheet, que es **de solo lectura para el público**. Nadie puede editarlo ni borrarlo desde la página.

Convención: **[VERIFICADO]** = se comprobó con una herramienta ese día. **[DECIDIDO]** = el dueño del proyecto lo decidió. **[PENDIENTE]** = falta decisión o acción.

---

## 1. Qué es este proyecto

Catálogo web de **Supreme Nails Professional**: página estática de un solo archivo (`index.html`) pensada para abrirse desde el enlace de Instagram, **optimizada al 100 % para celular**. Los clientes ven productos, marcan favoritos y piden cotización por WhatsApp.

Reglas permanentes (también en `CLAUDE.md`):
- **[DECIDIDO]** Lo que está en GitHub es la fuente de la verdad del código.
- **[DECIDIDO]** Todo pedido de diseño/UX debe entregarse en su versión más pulida y profesional, no la más rápida. Si hay varios enfoques razonables, proponer 2–3 alternativas antes de programar.
- Verificar visualmente antes de dar algo por terminado.
- Registrar los errores técnicos en `NOTAS_CORRECCIONES.md` y consultarlo antes de tocar layout/CSS.

## 2. Dónde vive cada cosa

| Pieza | Nombre / lugar | Notas |
|---|---|---|
| Repositorio | GitHub `trespapaginas-source/catalogo-supremenails`, rama `main` | Público |
| Enlace público actual | GitHub Pages: `https://trespapaginas-source.github.io/catalogo-supremenails/` | **[VERIFICADO]** activado con compilación legacy desde `main` / raíz. Se actualiza solo con cada push |
| Cloudflare Pages | Proyecto `catalogo-supremenails` → `catalogo-supremenails.pages.dev` | Ver problema en sección 7 |
| Otros proyectos Pages parecidos | `catalogo-supreme-nails-edit` (sin Git), `supreme-nails` (con Git) | **[PENDIENTE]** confirmar cuál es el enlace oficial para Instagram |
| Carpeta local (computador 1) | `.../compartido_pc_portatil/supreme_catalogo` | |
| Archivos del repo | `index.html`, `assets/`, `CLAUDE.md`, `NOTAS_CORRECCIONES.md`, `BITACORA.md` | `AGENTS.md` existía sin seguimiento en el computador 1; no lo creó Claude |

## 3. Estado actual del catálogo

**Producción (`https://catalogo-supremenails.pages.dev`):** despliegue `88bde24c` (commit `441d0b4`, rama `main`, 2026-10-21: lectura del Sheet + paginación + variantes con opciones circulares). Puntos de retorno: `25e38926` (commit `aac91cb`, sin variantes) y `38f6aa42` (commit `0f60bdb`, 394 productos incrustados que leían de la CDN de Shopify); se restauran desde el panel de Cloudflare Pages → Despliegues → «Rollback» o volviendo a desplegar ese commit. `main` local va por delante de `origin/main` hasta que se haga `git push` (Pages está sin conexión a GitHub: se sube por `wrangler pages deploy`).

**Desde el 2026-10-20 (rama `feat/catalogo-desde-sheet`, fusionada a `main` sin conflictos):** el catálogo **lee la Base de Google Sheets en vivo**. **[VERIFICADO]** en producción con la Base real: **995 productos** («Sí»), 12 categorías, todos con precio; consola sin errores; el dueño decidió dejar **visibles** `SEMIF006` a `SEMIF009`.
- Muestra solo las filas con **«Visible en catálogo» = SI/Sí**. Precio = «Precio de venta 1». Fotos = «Enlace foto 1…8».
- Las categorías se crean solas desde la columna «Categoría» (hoy 17 en la Base; 12 con productos con foto). Las 11 de siempre conservan su frase e ícono; hay frases e íconos propios para Puntas para dril, Pinceles, Aceites de cutícula, Lámparas, Monómeros y Dremel; una categoría nueva usa un ícono y frase genéricos (diccionario `CAT_META`).
- Carga: esqueletos con brillo suave; guarda el último catálogo en el celular (localStorage) y lo muestra al instante mientras actualiza por detrás; si Google falla, muestra el último guardado, y si no hay nada guardado, un mensaje con «Reintentar» y WhatsApp. Estado vacío si no hay ningún `SI`.
- Listado **paginado de 24 en 24** (`PRODUCTOS_POR_PAGINA` en `index.html`): solo se dibujan y piden foto las tarjetas de la página actual; la página va en la URL (`#/gel/2`, `#/gel` = página 1) y el botón «atrás», recargar y compartir el enlace la conservan; controles de página debajo de la lista (versión compacta «Página 2 de 12» en celular). Ver `NOTAS_CORRECCIONES.md` #17.
- Ficha de producto con galería (flechas, miniaturas y deslizar), etiquetas de marca y tipo; foto de reemplazo con el logo si falta o falla; precio «Consultar» si no hay precio.
- Botón «atrás» del celular: vuelve a las categorías en vez de sacar de la página; cada categoría tiene enlace directo (`#/gel`).
- **Productos con variantes (2026-10-21):** una sola tarjeta por «Código padre» con etiqueta «N opciones»; la ficha tiene un selector (foto pequeña + código por opción hasta 12 opciones; solo código con más) y cambia foto, nombre, código y precio al elegir. Reglas completas en `NOTAS_CORRECCIONES.md` #18. Las líneas `SEMICH…` (Charlotte) y `SEMIKN…` (Kinails) **no se agrupan** por decisión del dueño.
- Buscador por varias palabras, sin tildes ni mayúsculas, por nombre, marca, tipo y código; recorre **todos** los productos de la categoría (no solo la página visible) y pagina sus resultados igual (24 por página, «N resultados»).
- Nombres presentados en formato título con tildes (ver `NOTAS_CORRECCIONES.md` #15).
- Favoritos: se limpian solos si el producto deja de estar visible; se corrigió el contador al recargar.
- Funciones que siguen igual: favoritos en panel deslizable, cotización por WhatsApp (mismo número y mensaje), selector de 1/2/3 columnas.

**Carrito (2026-10-21, pendiente de publicar en producción si no se indica lo contrario arriba):** los favoritos se sustituyeron por un **carrito con cantidades**: icono con animación hasta el primer toque, barra inferior con el total, panel con − 2 +, y pedido por WhatsApp («Hacer pedido por WhatsApp») con nombre y ciudad. La ciudad se sugiere con `functions/api/ciudad.js` (Pages Function; **se publica solo si se despliega desde la raíz del repo**). Detalle y decisiones en `NOTAS_CORRECCIONES.md` #21. Vista previa para probar en celular: `https://prueba.catalogo-supremenails.pages.dev`.

Vista previa (misma versión): `https://prueba.catalogo-supremenails.pages.dev`. Para publicar de nuevo: carpeta temporal solo con `index.html` y `assets/` (`git archive main index.html favicon.ico assets`) y `wrangler pages deploy <carpeta> --project-name catalogo-supremenails --branch main`.

**Colores de las variantes — PUBLICADO en producción el 2026-12-06 (despliegue `664f00a1`, commit `a65cdd3`, rama `feat/colores-variantes`):** las opciones de variantes de color (semipermanentes, acrílicos, geles, glitters, incluidas `SEMI016` y `SEMI021`) son círculos con el color real y su acabado, leídos de `colores.json` (por SKU). Detalle en `NOTAS_CORRECCIONES.md` #23 y `tools/colores/README.md`. **Punto de retorno:** despliegue `c2414941` (versión anterior, con el arreglo «ocultar sin foto»); se restaura desde Cloudflare Pages → Despliegues → «Rollback». Verificado en `catalogo.supremenails.co`: 1.475 productos, 475 colores cargados, sin errores de consola, `DECOR056` y demás diseños/medidas sin cambios. La rama incluye el arreglo «ocultar productos con Sí pero sin foto» (`5e62acc`), que antes estaba en producción sin commit. Al desplegar hay que incluir **`colores.json`** (`git archive <rama> index.html colores.json favicon.ico assets`) y la carpeta `functions/` (ciudad). Pendiente: que el dueño revise `COLORES_VARIANTES_PROPUESTOS.csv` (9 colores por revisar; sus correcciones van en `tools/colores/correcciones.json`) y que edite las fotos oscuras de los acrílicos `COL` para recalcular.

## 4. Fuente de datos oficial

- **[DECIDIDO]** La fuente de la verdad es el Google Sheet **`BASE PRODUCTOS SUPREME NAILS`**, pestaña `Lis-de-Pro-y-Ser` (~1.800 filas). El Sheet `Categoría-de-productos` está **obsoleto**.
- **[DECIDIDO 2026-10-20]** Precio público = **«Precio de venta 1»**. Visibilidad = columna **«Visible en catálogo»** con `SI`. Las fotos salen de las columnas **«Enlace foto 1» a «Enlace foto 8»** de la misma pestaña (URLs directas `.jpg` del Worker de captura: `…/fotos/<SKU>/<n>.jpg`).
- **Cómo lee el catálogo:** `https://docs.google.com/spreadsheets/d/<ID>/export?format=csv&gid=<GID>`. Funciona sin sesión porque el Sheet está compartido como «cualquiera con el enlace: lector» y Google permite la lectura desde otros dominios. No usar `gviz` (pierde datos; `NOTAS_CORRECCIONES.md` #12). Las columnas se buscan **por el nombre del encabezado**: si alguien renombra «Visible en catálogo», «Nombre», «Categoría», «Código Único (SKU)» o «Precio de venta 1», el catálogo muestra el error (o el último catálogo guardado). Alias aceptados para la visibilidad: `Visible en catálogo`, `DISPONIBLE_CATALOGO`, `Disponible catálogo`.
- **Permisos del Sheet (2026-10-20):** dueño: la cuenta del proyecto; editores: una cuenta del cliente y la cuenta de servicio de la app de captura; lectores: cualquiera con el enlace y otros dos correos. El público no puede editar ni borrar.
- **Estado de los datos (2026-10-20):** 1.800 productos; 995 con enlace de foto; 47 marcados `SI` (todos Semipermanentes). Hay 4 productos con foto que también están en la pestaña `No disponible` (`SEMIF006` a `SEMIF009`): conviene no marcarlos.
- Pestañas `No disponible` y `Eliminados`: el catálogo **no** las lee. La pestaña `Shopify` y `Shopify-Notas` las genera un programa a pedido («regenera»); no editarlas a mano.

## 5. Las fotos: R2 y la app de captura

Existe una app aparte ("Supreme Nails Captura Fotos"), que es un **Cloudflare Worker**. Se trabaja en **otro chat/proyecto** de Claude Code: sesión «Aplicativo web - fotos», carpeta `~/Descargas/Supreme Nail-portatil/` (código en `Supreme Nail/`, sin git; su propia `BITACORA.md`, `ENTREGA-CLIENTE/Checklist_entrega_tecnica.md` y guía del dueño `ENTREGA-CLIENTE/Guia_Catalogo_Supreme_Nails.html`). **Ese chat no toca este repo**; lo que cambia es la app de fotos y la hoja, de las que depende este catálogo. Leído a 2026-10-20 (bitácoras §39–§47 de ese proyecto):
- **Desde el 2026-10-20 la app SÍ escribe en la hoja:** al guardar/borrar fotos actualiza al instante `Foto` (I), `Cantidad de fotos` (J) y `Enlace foto 1..8` (N:U, por nombre de encabezado), y una revisión cada 15 min (minutos 7, 22, 37, 52) corrige solo celdas de enlaces desactualizadas. Sustituir una foto (misma clave) no toca la hoja.
- **«Visible en catálogo» = Sí automático** con la primera foto de un producto (solo si la celda estaba vacía, la fila no es «No fotografiar» y antes no tenía fotos; nunca pisa un «No»). Borrar todas las fotos no lo pasa a «No» (decisión pendiente del dueño).
- La columna V tiene desplegable estricto Sí/No en V8:V2807; la hoja tiene filtro básico A7:AB1807 y 1.000 filas libres (1808–2807).
- Una foto nueva queda en la clave R2 `{SKU}/{n}.jpg` (n=0 si es única) y se sirve en `/fotos/{SKU}/{n}.jpg` con `Cache-Control: private, max-age=60` (sin caché de Cloudflare). **No vaciar R2** mientras el catálogo use esos enlaces.
- Riesgo de fila nueva: **copiar la fila entera de otro producto** copia Foto/Cantidad/enlaces/Visible y deja «Foto = Sí» falso; se pide insertar una fila vacía y escribir los datos.
- Pendientes de ese lado que tocan al catálogo: copias web `web400/` y `web800/` (**no implementadas en el catálogo hasta que el dueño confirme**; las nuevas fotos tomadas con la app no tendrían copia → el catálogo debe caer a la original; ver NOTAS #17), regla ≤ 1 MB y quitar el recorte en la app (el dueño: «aún no»), qué hacer con «No disponible» (solo vive en la app de fotos, el catálogo no lo ve), privacidad de la hoja pública (columna H = precio mayorista queda descargable).
- **Antes se decía que no se modificaría la app: ya no es cierto.** (Dato histórico del 2026-10-19 abajo.)

**[VERIFICADO]** leyendo su código local y la versión publicada:
- Worker de producción: `supreme-nails-captura-fotos-production` (existe también `-staging`). Versiones recientes del 2026-10-08/09.
- Las fotos de producción están en el bucket R2 **`catalogo-fotos-prod`**, con respaldo en `catalogo-fotos-prod-backup` (y `catalogo-fotos-test` / `-test-backup` para pruebas).
- **Nombres de archivo (dato del 2026-10-19, desactualizado):** `<SKU>-1.jpg`… Hoy las claves son `{SKU}/{n}.jpg` (ver arriba). Los códigos solo admiten letras, números y guiones.
- Los reemplazos mueven la foto anterior a `trash/` (no se borra de verdad).
- La disponibilidad que usa esa app se guarda en R2 en `estado/no-disponibles.json`, **no** en el Sheet.
- Rutas de la app: `/api/productos`, `/api/fotos` (GET/POST/DELETE), `/fotos/<clave>`, y rutas `/admin/...`. Tiene un cron cada 15 minutos.
- **Advertencia:** la app de captura **no tiene autenticación propia**. Tratar su enlace como privado.
- **Desactualizado:** el `wrangler.toml` de la carpeta local de esa app (en el computador 1, carpeta `Documentos/Supreme Nail`) todavía apunta a la hoja vieja `Categoría-de-productos`. Lo que está **publicado** ya lee la Base. Si alguien redespliega desde esa carpeta sin corregirlo, el Worker leería la hoja obsoleta.

## 6. Arquitectura implementada (reemplaza al plan del 2026-10-19)

El plan anterior (Worker propio con caché + panel de administración con contraseña para subir fotos a R2) **se descartó por ahora** (decisión del dueño, 2026-10-20: «por ahora no»). Lo implementado es más simple:

1. El cliente edita el Google Sheet: nombre, precio, categoría, enlaces de foto y `Visible en catálogo`.
2. La página estática (`index.html`) descarga el CSV de la pestaña, lo interpreta en el navegador y guarda una copia en el celular.
3. Las fotos se piden directamente al Worker de captura (`…workers.dev/fotos/…`); no se toca esa app.
4. No hay servidor propio, ni claves, ni R2 en el catálogo.

**Límites conocidos:**
- **Peso y velocidad de las fotos (principal pendiente):** las fotos son de 2048 px; en una muestra de 40, media 224 KB, mediana 142 KB, máximo 2,8 MB, y cada una tarda del orden de 1 s en el servidor de fotos (1,5–7 s en las pruebas con varias en paralelo). El Worker las sirve con caché de solo 60 s. Opciones: (a) subir las fotos ya reducidas (~800 px); (b) redimensionar con Cloudflare Images/Image Resizing en un dominio propio; (c) caché larga delante del Worker. Hay que revisar los límites vigentes de solicitudes del plan gratuito de Workers si el tráfico de Instagram crece.
- Google puede limitar las peticiones al CSV con mucho tráfico simultáneo; el catálogo ya guarda copia en el celular y actualiza solo al volver tras 5 minutos. Si hiciera falta, la salida es un proxy con caché de unos minutos (Pages Function).
- Si se borra y recrea la pestaña `Lis-de-Pro-y-Ser`, cambia el `gid`: actualizar `SHEET_GID`.
- Un panel para subir fotos desde el catálogo sigue siendo posible más adelante (ver el plan en el historial de git de este archivo).

## 7. Cloudflare Pages: por qué no se actualiza

- **[VERIFICADO]** En la cuenta de Cloudflare, el proyecto `catalogo-supremenails` figura con **Git Provider = No**: **no está conectado a GitHub**. Por eso un push nunca lo actualiza. Los despliegues anteriores que "funcionaban" probablemente fueron subidas directas (inferencia: sin Git conectado no hay otra vía automática); no se revisó el historial de despliegues.
- Soluciones: (1) subida directa con `wrangler pages deploy` (inmediata, se repite en cada cambio); (2) **conectar el proyecto a GitHub desde el panel de Cloudflare** (lo hace el dueño con un clic de autorización; luego se actualiza solo). La segunda es la adecuada para entregar al cliente.
- **[PENDIENTE]** Se ofreció subir la versión actual por subida directa; no se ha hecho.

**Verificado el 2026-10-20:** la subida directa funciona. `wrangler` 4.151 (copia en el caché de npx) con sesión OAuth y permiso `pages (write)`; el proyecto tiene 3 despliegues de producción desde `main` y el último, de hace un mes, salió de esta carpeta (`0f60bdb`). Se hizo un despliegue **solo de vista previa** (`--branch prueba`) y la producción no cambió. Para desplegar **no subir la raíz del repo** (contiene capturas sueltas, el clon de LUNE y las bitácoras): armar una carpeta temporal con solo `index.html` y `assets/`, y ejecutar `wrangler pages deploy <carpeta> --project-name catalogo-supremenails --branch <rama>` (producción = `main`). El token no lista permiso de R2: repetir `wrangler login` solo si algún día se usa R2.

## 8. Decisiones abiertas y pendientes

**Resueltas el 2026-10-20:** precio público = Precio de venta 1; visibilidad = columna «Visible en catálogo» (`SI`); las fotos están en el Sheet; no se hará por ahora el panel de subida de fotos; Precio 2 y la lista completa pueden quedar accesibles para quien descargue el CSV; la categoría se crea sola desde el Sheet.

**Pendientes:**
1. ~~Marcar `SI`~~ **Hecho (2026-10-20):** los 995 productos con foto están en «Sí», incluidos `SEMIF006`–`009` (el dueño decidió dejarlos visibles). Desde ahora la app de fotos pone «Sí» sola con la primera foto (ver sección 5).
2. ~~Fusionar y publicar~~ **Hecho (2026-10-20).** Falta solo que el dueño revise el sitio público en un celular real y decidir si se hace `git push` de `main`.
   - Propuestas sin responder: página oculta `#/revision` (filas marcadas «Sí» que se saltan y por qué) y freno si el catálogo baja de golpe; resaltado de códigos repetidos en la columna B de la hoja.
3. **Peso de las fotos** (sección 6). El dueño ya optimizó las 18 más pesadas **conservando las mismas claves en R2** (las URL de «Enlace foto 1…8» no cambian; R2 no se vacía). **Estado (2026-10-21):** el dueño aprobó hacerlas; el código del catálogo ya está **preparado y apagado** (`COPIAS_WEB = false`, rama `feat/copias-web`, ver `NOTAS_CORRECCIONES.md` #19) y se le pidió al chat de la app de fotos crear las copias (script + que se generen al guardar/sustituir). Se enciende solo cuando existan las de todas las fotos. Detalle del plan: copias livianas en `/fotos/web400/{SKU}/{n}.webp` (tarjetas) y `/fotos/web800/{SKU}/{n}.webp` (ficha), cambiando en la URL `/fotos/{SKU}/{n}.jpg` por esas rutas, con respaldo a la foto original si la copia no existe (evento `error` de la imagen). Entonces también se puede subir `PRODUCTOS_POR_PAGINA`.
4. Cuál proyecto de Cloudflare Pages es el oficial para Instagram (`catalogo-supremenails`, `catalogo-supreme-nails-edit` o `supreme-nails`) y **conectar Pages a GitHub** con un clic del dueño para que se actualice con cada push.
5. Corregir en el Sheet los errores de ortografía listados en `NOTAS_CORRECCIONES.md` #15.
6. Entrega al cliente: que tenga su propia cuenta de Cloudflare y GitHub (transferir el repo, dejar Pages bajo su cuenta) y una guía de una página: marcar `SI`, pegar el enlace de foto, no renombrar encabezados.

## 9. Accesos y herramientas (en el computador 1, a 2026-10-19)

- GitHub CLI con sesión de la cuenta dueña del repo (permisos `repo`, `read:org`, `gist`).
- `wrangler` con sesión OAuth de Cloudflare; permite Workers, KV, D1, Pages y también listar buckets R2. La lista de permisos que muestra `wrangler whoami` no incluye R2, pero el listado de buckets funcionó. **Si algo con R2 falla, repetir `wrangler login`** y aceptar el permiso de R2.
- Conector de Google Drive (lectura de las hojas). No se escribió nada en ninguna hoja.
- No hay `numpy`, `rembg` ni acceso a internet para instalar paquetes de Python en ese entorno; para imágenes solo se usó Pillow.
- En el computador nuevo esto hay que volver a configurarlo: `gh auth login`, `wrangler login`, conector de Drive.

## 10. Experimento: edición de fotos con fondo blanco (2026-10-19)

El dueño pidió editar las fotos de una carpeta de prueba (12 frascos de gel "Shiny Diamond", SKU `GELMY018-01` a `-012`) con fondo blanco estilo Shopify, iluminación correcta, mismo tamaño y centrado.

- No se pudo usar PhotoCraft/Livecraft: Claude no controla aplicaciones de escritorio. Se hizo por código (Pillow).
- **Primer intento: mal.** Segmentó con un umbral de oscuridad y **cortó la parte baja del frasco** (reflejos del gris de la mesa). El dueño lo rechazó con razón.
- **Segundo intento:** estimó el fondo fila a fila y segmentó por diferencia (umbral ≈118), con cierre/apertura morfológica, y verificó el contorno sobre el original. Resultado: frasco completo, 58 % del alto del lienzo de 2000×2000, centrado, sombra de contacto suave.
- **El dueño lo calificó como malo** ("una porquería"). Es decir: **este método no está aprobado** y no se debe aplicar a todo el catálogo. No se supo la objeción exacta (recorte, luz, tamaño o sombra). Un recorte con script no alcanza calidad de estudio con productos negros y brillantes; considerar un editor con herramientas de recorte/retoque, repetir las fotos con caja de luz, o evaluar la función de quitar fondo que la app de captura parece tener (hay un script `quitar-fondo.mjs` en su carpeta; no se revisó).
- El script no quedó guardado en el repo. Lección: nunca confiar en un umbral simple y verificar la máscara sobre el original antes de entregar.

## 11. Cómo retomar en el otro computador

1. Clonar: `git clone https://github.com/trespapaginas-source/catalogo-supremenails` y leer `CLAUDE.md`, `NOTAS_CORRECCIONES.md` y este archivo.
2. Autenticar `gh` y `wrangler`; reconectar el conector de Google Drive si hace falta.
3. Cambiar a la rama `feat/catalogo-desde-sheet` (`git switch feat/catalogo-desde-sheet`) y revisar la sección 3.
4. Seguir con los pendientes de la sección 8.

## 12. Historial resumido del trabajo previo

- Se reconstruyó el catálogo como sitio guiado por datos a partir de una importación real de productos.
- Se corrigieron múltiples problemas de layout (brechas de precio, tamaños de foto, desbordes de título, alineación del buscador, tamaño de foto en el modal, panel de favoritos, el atributo `[hidden]` que perdía contra `display`). Detalle en `NOTAS_CORRECCIONES.md`.
- Un intento de sincronizar con GitHub chocó con cambios locales; el dueño ordenó descartar lo local y trabajar solo con GitHub.
- Se activó GitHub Pages como enlace público mientras se diagnosticaba Cloudflare.
- **2026-10-20:** el catálogo pasó a leer la Base de Google en vivo (rama `feat/catalogo-desde-sheet`); se verificó el despliegue en Cloudflare con una vista previa; se midieron las fotos (sección 6). Se descartó la pestaña intermedia `Catalogo_Web` y el Worker/panel de fotos.

## Registro 2026-12-10 — Fotos livianas ACTIVADAS en producción
- Rama `feat/copias-web-activar` (commit `cfec0a0`): unión de `feat/copias-web` con la rama de colores, `COPIAS_WEB = true`, y la precarga de la ficha usa la misma copia que muestra. Detalle en `NOTAS_CORRECCIONES.md` #24.
- Publicado en producción (despliegue `f53b85d7`) tras la vista previa `31e9ec30`. **Punto de retorno:** `664f00a1` (Cloudflare Pages → Despliegues → Rollback).
- Verificado en `catalogo.supremenails.co`: 24/24 tarjetas con `web400`, 0 caídas a la original, 0 fallos; `colores.json` y `/api/ciudad` responden 200. Peso medido: original 196 KB, `web800` 15 KB, `web400` 6 KB.
- Miniaturas del carrito siguen con la original (no tienen respaldo si falla la copia). Pendiente confirmar en un iPhone real.

## Registro 2026-12-10 (noche) — App de fotos cerrada con Cloudflare Access
- **Qué se hizo:** Zero Trust (plan Free, equipo `purple-bush-6e8f`) en la cuenta de Cloudflare del proyecto. Método de entrada: **One-time PIN** (código al correo); se quitó el método "Cloudflare" que se había creado solo.
- **Tres reglas reutilizables:** «Equipo fotos – permitir» (tres correos del negocio, sesión 1 mes), «Solo super – permitir» (un correo) y «Fotos publicas – bypass» (Everyone). Los correos están en Cloudflare, **no** en este repo público.
- **Aplicaciones Access (por ambiente, STAGING y PRODUCCION):** equipo (todo el host), admin (`/admin/*`, solo super) y público (`/fotos/*` y `/miniatura/*`, bypass). La ruta más específica gana.
- **Verificado en producción (`supreme-nails-captura-fotos-production…workers.dev`):** `/`, `/api/*`, `/admin/*`, `/health` piden sesión (302); `/fotos/*` y `/miniatura/*` siguen abiertas (200). Catálogo: 24/24 fotos cargan.
- **Efectos a recordar:** `/health` ahora también pide sesión. El cron del Worker no se afecta. Los scripts de mantenimiento que llaman `/admin/*` o `/api/*` necesitarán una **llave de máquina** (service token) — pendiente, se crea cuando se necesite.
- **Reversión:** borrar la aplicación «Fotos PRODUCCION – equipo» en Zero Trust → Access controls → Applications (un minuto). Las otras dos no molestan.
- **Límite actual:** Access solo decide quién entra. Los tres usuarios pueden hacer lo mismo dentro de la app de fotos; los roles reales (Super / Admin / General) llegan con el panel.

## Registro 2026-12-10 (noche) — Candados del Sheet (hoja Lis-de-Pro-y-Ser)
- **Antes:** el Sheet no tenía ninguna protección.
- **Puestas (Datos → Proteger hojas e intervalos):**
  1. Encabezado `A7:AB7` — edición **solo el dueño** (el catálogo lee las columnas por nombre).
  2. `I8:J2807` (Foto, Cantidad de fotos) — **solo advertencia** al editar.
  3. `N8:U2807` (Enlace foto 1–8) — **solo advertencia** al editar.
- **NO protegido a propósito:** `V` Visible en catálogo (el equipo la usa a diario y la app de fotos la rellena), precios, nombres, categorías y el SKU de la columna B.
- **Por qué advertencia y no bloqueo en fotos:** un bloqueo duro podría dejar fuera a la cuenta que usa la app de fotos y frenar el flujo.
- **Verificado:** el CSV que lee el catálogo quedó idéntico antes y después; catálogo responde 200.
- **Límite:** no evita un cambio masivo de SKU (columna B), que fue lo que rompió las fotos en noviembre; lo cubrirá el panel con registro de cambios y deshacer.
- **Reversión:** Datos → Proteger hojas e intervalos → borrar cada protección.

## Registro 2026-12-10 (noche) — Página de revisión del catálogo (`revision.html`), solo lectura
- **Qué es:** página que lee el Sheet y `colores.json` en vivo y calcula 10 revisiones (sin foto, precio 0, SKU repetido, Foto vs enlaces, variantes de color sin círculo, SKU vs Variante, precio 2 > precio 1, nombres repetidos, padres sin fila, colores huérfanos). No escribe nada. Código: `revision.html` (rama `feat/pagina-revision`).
- **Resultado de hoy:** 0 en las críticas; 7 variantes de color sin círculo; 71 SKU≠Variante; 56 precio 2 > precio 1; 2 filas de nombre repetido; 28 padres sin fila (informativo).
- **Dónde vive (decisión):** `supremenails.co` tiene el DNS en Namecheap, **no en Cloudflare**, por lo que Access no puede proteger `catalogo.supremenails.co/revision`. Se aloja en la **app de fotos** (ruta `/revision`), que ya está detrás de Access. NO se publica en el catálogo público.
- **App de fotos:** archivo nuevo `src/revisionHtml.ts` (GENERADO desde `revision.html`, no editar a mano) + ruta `GET /revision` en `src/index.ts`. Copia de seguridad previa en el scratchpad de la sesión (`respaldo-app-fotos-2026-12-10`).
- **Estado:** desplegado y verificado en STAGING (pide sesión; con sesión carga bien). PRODUCCIÓN pendiente de OK; versión actual de producción (punto de retorno): `99379023-1868-406f-a0d7-6940721f6ee9` (21-oct-2026).
- **Vista previa del catálogo:** `prueba.catalogo-supremenails.pages.dev` quedó con `revision.html` incluido (es pública, igual que toda la vista previa; los datos ya son públicos vía el Sheet). No incluir `revision.html` en los despliegues de producción del catálogo.

## Registro 2026-12-10 (noche) — `/revision` PUBLICADA en producción (app de fotos)
- **Desplegado:** app de fotos producción, versión `e458dc10-bede-4606-b2c6-038c5a3a6cc8`. **Punto de retorno:** `99379023-1868-406f-a0d7-6940721f6ee9` (`wrangler rollback` o Cloudflare → Workers → Deployments).
- **Verificado:** sin sesión `/revision`, `/`, `/health`, `/api/*`, `/admin/*` → 302; `/fotos/*` y `/miniatura/*` → 200. Con sesión: `/revision` carga (1.975 filas, 3 revisiones con casos), `/health` ok, la app de fotos abre normal (1841 productos, 365 pendientes). Catálogo: 12/12 fotos probadas cargan.
- **Cambio de código:** solo ruta nueva `GET /revision` + `src/revisionHtml.ts` (generado desde `revision.html`). Crons sin cambios.
- **Cómo actualizar la página en el futuro:** editar `revision.html` en el repo del catálogo, regenerar `revisionHtml.ts` (JSON.stringify del HTML) y desplegar la app de fotos (`--env staging`, probar, luego `--env production`).

## Registro 2026-12-10 (noche) — Prototipo clicable del panel (Fase 0, paso 4)
- **Archivo:** `prototipo-panel.html` (rama `feat/panel-maqueta`, subida a GitHub). Datos de mentira, no guarda nada. Vista previa: `https://prueba.catalogo-supremenails.pages.dev/prototipo-panel` (NO está en producción; `noindex`).
- **Qué prueba:** lista de productos con filtros (sin foto / sin color) → producto con sus variantes → «Nueva variante» (código automático) → foto (cámara, galería o ejemplo) → **selector de color tocando la foto** (lupa, mediana de zona para ignorar brillos, sugerencia automática, acabados Liso/Brillo/Ojo de gato/Dos tonos/Aurora/Perlado/Metálico) → guardar con **Deshacer** e **Historial**. Los círculos usan el mismo CSS del catálogo.
- **Roles en el prototipo:** Super / Admin / General (General solo ve interruptores Visible y Disponible).
- **Verificado:** flujo completo por script sin errores; General sin botones de edición. NO probado: cámara real del celular, ni con el equipo.
- **Aún no incluye:** precios desde el Excel de Siigo (siguiente maqueta), eliminar con papelera visible, login.
- **Decisiones a recoger del equipo:** ¿el tap-en-la-foto es cómodo con una mano?, ¿entienden «Visible» vs «Disponible»?, ¿el código automático estorba?, ¿qué más hacen a diario que falte?

## Requisito añadido 2026-12-10 — Sesiones de captura en bloque (panel)
- Leo aclaró que las fotos se toman **en bloque**, no producto por producto. El panel debe **conservar y extender** las sesiones de la app de fotos actual (`/api/sesion`, `/api/objetivos`: selección por categoría/búsqueda/casillas, "Iniciar", cola de pendientes, fotos por producto, no disponible/no fotografiar, sesión compartida entre teléfonos).
- El prototipo `prototipo-panel.html` aún NO tiene modo sesión: pendiente añadirlo. El color de variantes debe encajar sin frenar al fotógrafo (propuesta: segunda pasada de color con sugerencia automática).

## Registro 2026-12-10 (noche) — Prototipo v2 del panel: sesiones de captura completas + segunda pasada de color
- **Qué cambió:** `prototipo-panel.html` reescrito. Barra inferior Productos | Fotos | Color | Galería (General solo ve Productos y Galería). Fotos = Captura / Buscar / Sesión con paridad completa con la app de fotos actual (ver `PANEL_PARIDAD_APP_FOTOS.md`), cola de subida simulada con modo «sin conexión», y **segunda pasada de color** (una por una con color sugerido, o cuadrícula con confirmación masiva). Controles de demo (rol, sin conexión) plegados tras el botón «Demo».
- **Verificado por script (sin errores):** selección por chip/rango/marcar-quitar, 🚫 masivo, iniciar sesión, captura con avance, subida y espera sin conexión, ± objetivo, no disponible + Deshacer, duplicado → reemplazar, Buscar → abrir manual → volver a la cola, color una por una (tocar, acabado, confirmar, no lleva, saltar), cuadrícula (desmarcar, confirmar 9, deshacer), galería (filtros, Shift, ZIP, mover orden, eliminar con confirmación, eliminar todas). Bug corregido: referencia circular que rompía el Deshacer.
- **Preguntas abiertas para Leo:** ¿quién fotografía (Admin o también General)?, ¿cuántos teléfonos a la vez y tamaño típico de sesión?, ¿quién decide «No fotografiar»?

## Decisiones de Leo 2026-12-10 — sesiones de captura
- Fotografían **Super y Admin**; **General no**. Sesiones de hasta ~200 fotos al día, multi-producto y multi-categoría. **Super decide qué se fotografía** («No fotografiar»); Admin captura las fotos que haga falta (tope por producto por confirmar: hoy 8).
- La foto se guarda con el **SKU completo del Sheet** (`SKU/N.jpg`), no armado como padre+variante (hay ~71 casos SKU≠Variante). Panel real: ID interno inmutable + SKU único validado; cada foto guarda su ruta. Prototipo v2 muestra «Se guardará como…», avance «X de Y fotos» y el interruptor «Se fotografía» solo para Super.

- Confirmado 2026-12-10: tope 8 fotos/producto se mantiene; sin exportación a Shopify (Leo la sube a mano). Solo catálogo web.

## Requisitos añadidos 2026-12-10 — métricas en el panel y precios por Excel
- **Métricas:** Super/Admin ven productos y variantes más agregados al carrito, más pedidos y otros indicadores; General ve una versión limitada. **Hoy no se registra ningún evento** (el pedido sale por WhatsApp), por lo que hay que empezar a registrar cuanto antes (historia no recuperable). Detalle, eventos, tableros y privacidad: `PANEL_METRICAS_Y_PRECIOS.md`. «Pedido enviado» = intención, no venta confirmada.
- **Precios:** Leo decidió usar el Excel/Sheet actual. Cindy exporta todos los productos de Siigo; se cruza por SKU y se actualizan SOLO las columnas de precio (informe previo, aprobación, copia de seguridad, nunca 0/vacío). En la Fase 5 pasa a ser «Importar precios» del panel. Ya no se hace maqueta de precios aparte. Falta un Excel de ejemplo de Siigo.

## Registro 2026-12-11 — Registro anónimo de eventos (SOLO vista previa; producción pendiente)
- **Hecho (OK de Leo):** base D1 nueva `supreme-catalogo-eventos` (id `3ca252fb-ed7d-490b-b8f8-c24cfb9719ae`, esquema en `db/eventos.sql`), función `functions/api/evento.js` (`POST /api/evento`), `wrangler.toml` (enlace D1 **solo en `env.preview`**) y registro en `index.html` (objeto `Track`). Rama `feat/registro-eventos`.
- **Qué guarda:** visita, ficha (SKU de la variante) y `grupo` (código padre), carrito (agregar/quitar por SKU), checkout abierto, **pedido enviado** (+ una línea por SKU con cantidad, total estimado), búsquedas (texto + nº de resultados; las de 0 resultados son demanda no atendida). Ciudad aproximada de Cloudflare y móvil/escritorio. **No guarda** IP, cookies, nombre ni ciudad escritos por el cliente. El id de visita vive en `sessionStorage` (se borra al cerrar la pestaña). Columna `host` separa pruebas de producción.
- **Protecciones:** solo acepta desde el propio catálogo (origen), ignora robots/vistas previas de enlaces, máx. 25 eventos por envío y 80 por minuto por visita, valida SKU y tipos; si no hay base enlazada responde 204 sin hacer nada (por eso producción no se rompe aunque tenga la función). Un origen falsificado a mano sí podría meter datos basura: aceptable para métricas.
- **Verificado en `prueba`:** visita, búsqueda (con 0 y con 327 resultados), ficha, carrito, checkout y pedido (+línea) llegaron a la base con los valores correctos; sin origen / origen ajeno / bot → 204 y 0 filas. Filas de prueba borradas.
- **PRODUCCIÓN: NO desplegado.** Para activarlo: agregar `[[env.production.d1_databases]]` al `wrangler.toml` y desplegar a `main` con OK de Leo (desplegar con explícita lista de archivos, sin `revision.html`/`prototipo-panel.html`). Desde ese día empieza la historia real de métricas.
- **Falta:** panel de métricas (lectura de esta tabla), agregación diaria, y decidir con Leo el diseño de los tableros.

## Registro 2026-12-10 (noche) — Auditoría completa
- Ver `AUDITORIA_2026-12-10.md`. Lo más importante: producción NO sale de `main` (idéntica a `feat/copias-web-activar`); riesgo de regresión si se despliega desde `main`. Nuevo `tools/desplegar.sh` (lista explícita, bloquea internos en producción, exige `--confirmo`). Medición real: el color sugerido acierta ~73 % en lisos y ~41–56 % en glitter → la cuadrícula del prototipo ya no pre-aprueba. 163 fotos huérfanas en R2; respaldo de fotos con una sola copia; confirmar 2FA.

## Registro 2026-12-10 (noche) — `main` consolidado y registro de uso ACTIVO en producción (OK de Leo)
- **`main` consolidado:** avance rápido (sin conflictos, sin fuerza) de `origin/main` `71b4c13` → `1e94528`. Ahora `main` contiene todo el trabajo (producción + paneles + registro + auditoría). Las ramas `feat/*` quedan como historial. **Desplegar siempre desde `main` con `tools/desplegar.sh`.**
- **Producción desplegada** con `tools/desplegar.sh produccion --confirmo` (despliegue `7d73f80f-…`, commit `1e94528`). **Punto de retorno:** despliegue anterior de producción `f53b85d7-5107-4454-a49f-ab5e59c24dda` (Cloudflare → Pages → catalogo-supremenails → Deployments → «Rollback»). Diferencia con lo que estaba en producción: solo código AÑADIDO (+55 líneas en `index.html`, `functions/api/evento.js`); 0 líneas eliminadas.
- **Verificado en producción:** catálogo carga (15 categorías, copias `web400`, 18/24 fotos visibles + carga diferida), `colores.json` 475 SKU, `/api/ciudad` ok, `/prototipo-panel` y `/revision` NO se exponen (sirven el catálogo), evento sin origen/origen ajeno → 204 sin guardar, evento válido → fila guardada con `host = catalogo.supremenails.co`; un recorrido real registró visita/ficha. Filas de prueba borradas. Consola sin errores.
- **Desde hoy se acumula la historia real de métricas** (tabla `eventos`, filtrar `host = 'catalogo.supremenails.co'`).
- **Sigue pendiente de Leo:** destino del respaldo de fotos, confirmar 2FA, código de pedido en WhatsApp, sesión de datos (30 min) y 163 fotos huérfanas; prueba del prototipo con el equipo; Excel de Siigo.

## Registro 2026-12-10 (noche) — Revisión experta del prototipo (hecha por Claude, sin personas)
- **Qué se revisó:** 360 px de ancho; tamaño de botones y textos en 9 pantallas; sin desbordes horizontales; flujos por rol; prueba extrema de 200 fotos pesadas (447 KB); selector de color con 4 fotos reales difíciles.
- **Hallazgos corregidos:** (1) **Deshacer copiaba todas las fotos** → con 200 fotos la memoria llegó a ~1,5 GB (se cerraría en un celular); ahora las copias apuntan a la foto (memoria ~100 MB, 64→20 ms por foto). Lección para el panel real: el Deshacer es por operación y las fotos van a IndexedDB/R2, nunca en el estado. (2) Chips, interruptores y botones pequeños (29–34 px) → mínimo 40 px; textos de 10–10,5 px → 11 px. (3) La vista previa del color quedaba tapada por los botones fijos → círculo fijo sobre la foto. (4) **En tubos/envases opacos el color real no se ve en la foto** (la sugerencia elige la tapa negra) → fila de «colores comunes» para elegir sin depender de la foto. (5) «Visible» vs «Disponible» sin explicar → leyenda de una línea.
- **Decisión abierta (importante):** el catálogo hoy NO sabe qué es «agotado» (la pestaña «No disponible» solo vive en la app de fotos). Si el panel trae el interruptor «Disponible», hay que definir qué verá el cliente: etiqueta «Agotado» con botón de carrito desactivado, o se oculta. Preguntar a Leo.
- **Lo que esta revisión NO puede reemplazar:** cámara real, luz, manos/guantes, hábitos del equipo, prisa. Sigue siendo necesaria una prueba corta con 3 personas.

## Decisión de Leo 2026-12-10 — «Agotado» en el catálogo
- Un producto marcado **no disponible/agotado** se sigue mostrando, con **etiqueta «Agotado»** y el **botón de carrito desactivado** (no se oculta). Lo controla el interruptor «Disponible» del panel (General, Admin y Super).
- **Aún no implementado.** Hoy el catálogo no lee ningún dato de disponibilidad (la pestaña «No disponible» solo vive en la app de fotos). Camino propuesto: el catálogo acepta una columna opcional «Disponible» del Sheet (si no existe o está vacía = disponible → retrocompatible) y en el panel real sale de la base. Falta decidir con Leo el diseño visual de la etiqueta (2–3 opciones) y probarlo primero en `prueba`.
- Interacciones a cubrir: producto agotado ya en el carrito de alguien (avisar y no permitir enviar), grupo de variantes con solo algunas agotadas (la variante se ve agotada; el grupo solo si TODAS lo están), buscador y orden (agotados al final), métricas (contar «intentos» de ver agotados).

## Registro 2026-12-10 (noche) — «Agotado» en el catálogo (rama `feat/agotado`, SOLO vista previa; producción pendiente de OK)
- **Diseño elegido por Leo:** etiqueta/sello arriba a la derecha de la foto (estilo tienda premium), sin «Avísame» (el catálogo no tiene pasarela de pago ni gestión de avisos).
- **Datos:** columna OPCIONAL del Sheet **«Agotado»** (`Sí` = agotado; vacía o inexistente = disponible → retrocompatible). Leo debe renombrar el encabezado de una columna libre (p. ej. «Columna 1», celda V7+1 → fila 7) a `Agotado` (encabezado protegido: solo el dueño). En el panel, el interruptor «Disponible» escribirá esa misma información.
- **Qué hace:** tarjeta con sello «AGOTADO» (tinta, mayúsculas espaciadas), foto apagada, nombre/código/precio en gris, **sin botón de carrito**; ficha con sello a la izquierda (a la derecha va la X), precio tachado y botón gris «Agotado»; grupos: solo la variante agotada se apaga (opción atenuada), el grupo completo se marca solo si TODAS están agotadas; los agotados van al final de cada categoría y de las búsquedas; si algo del carrito se agota, se quita y el panel del carrito avisa («Un producto de tu carrito se agotó y lo quitamos»); el pedido nunca incluye agotados; no se puede agregar forzando el SKU. Métrica nueva `ficha_agotado` (demanda perdida).
- **Prueba sin tocar el Sheet (solo localhost/`*.pages.dev`):** `?agotados=SKU1,SKU2` en la URL. En producción se ignora.
- **Verificado:** móvil (390 px) y escritorio; producto simple, variante, grupo completo, grupo parcial, orden, carrito que se agota, pedido sin agotados, intento forzado. Pendiente: probar con la columna real en el Sheet y en iPhone.
- **Sheet (2026-12-10 noche, hecho por Claude a pedido de Leo):** encabezado W7 renombrado «Columna 1» → **«Agotado»** en BASE PRODUCTOS SUPREME NAILS (hoja del catálogo, gid 1138861653). Verificado comparando el CSV exportado antes/después: 1 sola celda distinta de 1.982 filas. La columna está vacía (todo disponible); el catálogo vigente en producción la ignora. No se marcó ningún producto real como agotado (Leo decide cuáles). `feat/agotado` NO se fusiona a `main` hasta el OK de producción, para que `main` siga = producción.
- **Prueba con datos reales (2026-12-10 noche, autorizada por Leo):** se escribió «Sí» en Agotado de SEMI004 (fila 1175) → la vista previa lo tomó sola del Sheet (sello, sin carrito, sin `?agotados=`). Luego se borró; verificado que el Sheet quedó idéntico (0 diferencias). Producción no leyó el dato (no tiene el código). Pendiente: OK de Leo para producción.

## Registro 2026-12-10 (noche) — «Agotado» EN PRODUCCIÓN (OK de Leo tras revisarlo él en vista previa/iPhone)
- `feat/agotado` fusionada a `main` (fast-forward, 300d5ab) y desplegada con `tools/desplegar.sh produccion --confirmo`. Producción = main.
- Verificado en catalogo.supremenails.co: código nuevo presente; `?agotados=` se ignora en producción; `/api/evento` responde 204.
- Uso: escribir «Sí» en la columna **Agotado** del Sheet (fila del producto); vacío = disponible. Hoy no hay ningún producto agotado marcado.
- Pendiente: el panel futuro escribirá esa columna con el interruptor «Disponible»; comprobar en las métricas el evento `ficha_agotado` cuando haya datos.

## Registro 2026-12-10 (noche) — Informe de calidad de datos del Sheet (solo lectura; NO se escribió nada)
- Informe detallado: `AUDITORIA_DATOS_2026-12-10.csv` (197 filas: tipo, fila del Sheet, SKU, nombre, detalle, propuesta). Script reproducible en el scratchpad (`auditar.py`; lee el CSV exportado).
- Sobre las 1.475 filas visibles: SKU repetido **0** · sin precio **0** · nombres repetidos **0** · sin enlace de foto **0**.
- SKU≠padre-variante: **77 cosméticos** (ceros/guiones: p. ej. `ACET003-10` vs variante `010`) + **47 distintos** (DECOR041 gemas con código de proveedor en «Variante», DECOR131/132 `KN01`…). Sin acción: la foto usa el SKU completo y el catálogo no depende de eso.
- **Precio 2 > Precio 1: 44 filas en 15 productos** (ACRI019 ×23, SEMI044 ×8, resto sueltos; diferencia mediana 6 %). El catálogo muestra SOLO «Precio de venta 1». Pendiente confirmar con Cindy.
- Variantes sin color: **5** (3 reales: GEL003-SJ73/75/76 poly gel; `ACRI028-01` y `SEMI021-01` parecen filas genéricas/promoción, no colores).
- Padres sin fila propia: 24 (informativo).
- Las cifras antiguas (71/56/7/2/28) venían de otro método de conteo; estas son exactas y solo sobre lo visible.

## Registro 2026-12-10 (noche) — Colores de 3 poly gel + propuesta de tablero
- `colores.json`: +3 entradas (GEL003-SJ73 dorado `#B39B55`, SJ75 fucsia `#A52A6C`, SJ76 rojo `#A8202B`, los 3 `fx:glitter`). Etiquetas de las fotos: Golden/Fushia/Red Sparkle. Tono ajustado a la familia existente (GELMY010-01/-05/-06) porque el valor medido salía oscuro y SJ75/SJ76 casi idénticos. Verificado: 0 colores existentes cambiados. Desplegado SOLO a `prueba`; commit local en `main`, **sin push ni producción hasta OK de Leo**.
- Tablero de métricas: se presentaron 3 diseños (A resumen, B embudo, C alertas). Pendiente elección de Leo.

## Registro 2026-12-11 — Colores en producción y diseño de tablero elegido
- OK de Leo: los 3 colores poly gel (GEL003-SJ73/75/76) pasaron a producción. Verificado en catalogo.supremenails.co: `colores.json` con 478 entradas. main = producción.
- **Decisión de Leo: tablero de métricas = diseño A «Resumen de un vistazo»** (4 cifras del período: visitas, productos abiertos, agregados al carrito, pedidos enviados + listas «más agregados al carrito» y «variantes más pedidas»). Una sola pantalla. La franja de alertas (diseño C) y el embudo (B) quedan como ideas para después; no se construyen sin pedirlo.
- Pendiente: construirlo cuando haya ~1–2 semanas de datos; roles: Super/Admin ven todo, General versión limitada; tener en cuenta `ficha_agotado`. Pregunta a Cindy por Precio 2 > Precio 1 (44 filas).
- 2026-12-11: Leo NO consultará a Cindy por Precio 2 > Precio 1: mañana (2026-12-12) le pedirá a Cindy la **exportación completa de precios de Siigo**; esa lista resuelve las 44 filas. Procedimiento acordado: cruzar por SKU → informe previo a Leo → copia de respaldo del Sheet → escribir SOLO columnas de precio → nunca 0 ni vacío → verificar diferencias celda a celda.

## Registro 2026-12-11 — Respaldo local de fotos (paso 1 de 2)
- Nuevo `tools/respaldo_fotos.py DESTINO` (solo lectura sobre el Worker; incremental; verifica y escribe `MANIFIESTO.csv` con clave, bytes y sha256). Copia las fotos enlazadas en el Sheet + huérfanas del CSV; NO copia web400/web800 (se regeneran).
- Primera copia: `/mnt/4E5AFC695AFC4EE9/compartido_pc_portatil/respaldo_fotos_catalogo/2026-12-11/` → **1.504 fotos, 0,43 GB**, sha256 verificado, 0 ilegibles. La app de fotos confirmó (`/api/fotos` por producto) **1.503 fotos en 1.476 productos = exactamente los enlaces del Sheet** → no queda ninguna foto de catálogo fuera del respaldo.
- `FOTOS_SIN_FILA_EN_SHEET.csv` está **obsoleto**: 162 de 163 claves ya dan 404 (no existen en esa ruta; posiblemente movidas a `trash/` o borradas). Solo `-9/0.jpg` sigue existiendo.
- Estado de R2 (wrangler): `catalogo-fotos-prod` 7.176 objetos / 2,13 GB; `catalogo-fotos-prod-backup` 4.399 / 3,37 GB (espejo solo-agregar hecho por la app). Quedan ~2.000 objetos en prod sin explicar (probable `trash/`, claves viejas, `estado/`); no se pudieron listar porque `/admin/*` exige otra sesión de Access.
- La carpeta del respaldo está en el MISMO disco que el repo: sigue pendiente la **segunda copia en otro lugar físico** (decisión de Leo).
- Aviso de cuenta: la cuenta de Cloudflare tiene buckets de OTROS proyectos (palacio-pms, vive-travel, ps360…); no se tocan.

## Registro 2026-12-11 — Respaldo de fotos, paso 2 (segunda copia en el disco grande)
- Decisión de Leo: NO Drive; guardar todo lo descargable en el disco grande. Equipo con UN solo SSD (nvme0n1): partición grande `/mnt/4E5AFC695AFC4EE9` (407 GB, ~102 GB libres) y partición pequeña `/` (67 GB, 94 % llena).
- Segunda copia: `compartido_pc_portatil/copias_de_seguridad/fotos_catalogo_2026-12-11.tar` (412 MB) + `.tar.sha256`. Verificado foto por foto contra el MANIFIESTO: 1.504 correctas, 0 distintas, 0 faltantes.
- Limitación honesta: ambas copias están en el mismo disco físico (protegen de borrados/errores de carpeta, no de falla del SSD). Mitigación existente: R2 + `catalogo-fotos-prod-backup` (nube, misma cuenta). Pendiente opcional: disco/USB externo.
- Regla de trabajo: descargas grandes al disco grande, no a `/` (ver memoria `feedback-descargas-disco-grande`).
- 2026-12-11 Disco pequeño (`/`): Leo autorizó «solo cachés». Borradas únicamente cachés de Chrome (Cache/Code Cache/GPUCache de 4 perfiles; NO sesiones), pip, thumbnails y mesa_shader_cache. Liberado ~1 GB: 4,2 → 5,2 GB libres (94 % → 92 %). NO tocados: `~/.cache/ms-playwright` (1,8 GB, navegadores de pruebas: no se recrean solos), `~/.cache/suviajero-evidencia` (471 MB, datos de otro proyecto), `.config`, `.claude`, carpetas de proyectos. Mover proyectos al disco grande: pendiente de OK de Leo.

## Registro 2026-12-11 — Verificación en dos pasos (2FA)
- Cloudflare (cuenta `trespa.paginas@gmail.com`, la que tiene Pages, Workers, R2, D1 y Access): la página de seguridad muestra **Two-Factor Authentication = Inactive** (app TOTP: «Set up»; llave de hardware: «Add key»; por correo: «Enable»). **Riesgo real confirmado.** Leo la activa personalmente.
- Google (cuenta del Sheet/Drive): se dejó abierta `myaccount.google.com/signinoptions/twosv`; Google pidió la contraseña de Leo (no se ingresó). Estado de 2FA sin confirmar; lo ve Leo al entrar.
- Claude NO activa ni cambia ajustes de seguridad de cuentas: los hace Leo.
- 2026-12-11 (después): Leo activó 2FA con Google Authenticator. **Cloudflare verificado: «Two-Factor Authentication: Active»** (se ve «Reconfigure»/«Delete» del TOTP). **Google:** al abrir la pantalla de seguridad ahora pide confirmar en el celular (prompt de Gmail en iPhone) — señal de que la verificación está en marcha; no se pudo leer el estado final porque la aprobación la hace Leo. Pendiente de Leo: guardar códigos de recuperación de ambas cuentas fuera del celular; confirmar en la pantalla de Google que figura «Activada».

## Registro 2026-12-11 — Aclaración de alcance, Siigo→Shopify y datos reales de la tienda
- **Leo aclara el propósito:** el catálogo es informal y rápido (enlace en Instagram → pedido directo por WhatsApp); la tienda real es Shopify (`supremenails.co`, pago Bold). El catálogo NO factura, NO mide ventas ni concilia con Siigo. **Se descarta el «código de pedido»** que se propuso. Evitar sobre-ingeniería.
- **Siigo no tiene variantes** (solo código padre) → **no se sincroniza inventario** Siigo→Shopify (el equipo factura el padre). Soporte de Siigo indicó cómo subir PRECIOS: portal → Inventarios → «Stock y precios» → tienda Shopify → «Solo comparar (no actualiza)» → revisar resumen → «Sincronizar lista de precios» (lista «Detal»; «Mantener rebajas» desactivado). Según ese mensaje, la sincronización de precios es una acción aparte del stock (no exige sincronizar inventario).
- **Datos en vivo de la tienda** (`supremenails.co/products.json`, leído con pausas; la copia «Shopify» del Sheet está VIEJA, no usarla): 534 productos, 1.430 variantes, 784 SKU distintos (las variantes comparten el SKU del padre, p. ej. ACRI028 → 112 variantes con SKU `ACRI028`), 0 rebajas, 1 solo producto con precios distintos por variante (`decolorante-my-blond`, PELO003–006 con SKU propio). **784 de los 788 códigos padre del catálogo están en la tienda** (corrige la afirmación previa de «el catálogo muestra mucho más»).
- Prueba ACRI028 (Cindy 2.500→3.200 en Siigo ~10:10): a las 11:32 la tienda seguía en 2.500 en las 112 variantes → no hay sincronización automática; hace falta ejecutar «Sincronizar lista de precios» a mano. (El `updated_at` del JSON público marca la hora de la consulta; no es señal fiable.)
- Punto de restauración de precios de la tienda antes de sincronizar: `compartido_pc_portatil/copias_de_seguridad/precios_tienda_shopify_2026-12-11.csv` (1.430 variantes).
- Pendiente: Leo corre «Solo comparar» y pasa el resumen (cuántos cambian; debería ser solo ACRI028 si es lo único que Cindy tocó). Idea opcional a evaluar: tras sincronizar, leer los precios del catálogo desde la tienda pública en vez del Excel de Siigo (cubre 784/788 códigos).

## Registro 2026-12-11 (tarde) — Precios del Sheet actualizados desde Siigo
- Cindy exportó la lista de Siigo (`Listado de productos _ Servicios-103235_11122026…xlsx`; copia en `copias_de_seguridad/siigo_lista_precios_2026-12-11.xlsx`). **Leo decidió: Siigo es la fuente de la verdad** (si el precio subió o bajó, fue decisión de ellos). No se agregó ningún producto al Sheet; solo se compararon los existentes.
- Cruce por código padre: 990 de 998 padres del Sheet existen en Siigo (470 códigos de Siigo no están en el Sheet y se ignoran). Mapeo: Siigo «Detal» → Sheet «Precio de venta 1»; «Al mayor» → «Precio de venta 2».
- Informe previo: `INFORME_PRECIOS_SIIGO_2026-12-11.csv` (51 padres con Precio 1 distinto: 7 suben, 44 bajan; 89 padres solo con Precio 2 distinto; 44 nombres con diferencias menores —no se tocaron—; 8 códigos del Sheet que no existen en Siigo —no se tocaron—).
- **Aplicado:** 309 filas (140 padres): 214 celdas de Precio 1 y 182 de Precio 2. Excepción: PUNTA008/010/031 conservan su Precio 2 por fila (el Sheet ya traía precios distintos por variante). Nunca se escribió 0 ni vacío.
- Respaldo antes: `copias_de_seguridad/sheet_base_antes_precios_siigo_2026-12-11.csv`; después: `…_despues_…csv`. Verificación celda por celda de las 1.982 filas × 29 columnas: 0 diferencias contra lo esperado; Precio 1 = Detal en todas las filas; solo quedan distintos los Precio 2 de las 3 PUNTA (intencional).
- Efecto: el catálogo (lee el Sheet en vivo) ya muestra los precios nuevos (ej. ACRI028 3.200). **La tienda Shopify sigue con los precios viejos hasta que Leo corra «Sincronizar lista de precios» en Siigo**; antes pasar por «Solo comparar» (debe salir ≈51 productos distintos).
- Lección técnica (edición del Sheet por Chrome): el pegado con Ctrl+V/Ctrl+Shift+V falla (deja un espacio); `\t` en `type` se escribe como carácter dentro de la celda; Ctrl+Enter en modo edición inserta salto de línea. Funciona: escribir en el cuadro de nombre `G72\n` + valores con `\n`, y para bloques iguales escribir el primer valor, seleccionar el rango en el cuadro de nombre y Ctrl+D.

## Registro 2026-12-11 (noche) — Shopify tras sincronizar precios desde Siigo
- Leo sincronizó precios Siigo→Shopify. El chat «WEB Shopify» (carpeta Web Supreme Nails) concluyó que **Siigo Link solo actualiza la primera variante** de cada SKU repetido (las variantes comparten el SKU del padre). Leo ya escribió a soporte de Siigo (es viernes; respuesta probable lunes).
- Auditoría de solo lectura (tienda pública vs Sheet): 514 productos comparables; **506 coinciden con el catálogo**; **8 productos con variantes desfasadas = 143 variantes** (ACRI028 111, GELMY013 23, GEL003 3, PESTA031/032/022/020 1 c/u, DECOR139 1). Ningún producto de una sola variante difiere. Lista: `SHOPIFY_VARIANTES_DESFASADAS_2026-12-11.csv`.
- El catálogo NO se ve afectado (lee el Sheet, ya con precios de Siigo). Los productos que están en Siigo y no en el Excel de Cindy, pero sí en la base vieja, **se conservan** (instrucción de Leo: no eliminar nada).
- Shopify es responsabilidad del chat «WEB Shopify»; desde este proyecto solo se audita en lectura.

## Registro 2026-12-11 (noche) — ACRI028 vuelve a 2.500
- Leo aclaró que el 3.200 de ACRI028 en Siigo fue **solo una prueba**; el precio real es **2.500**. El Sheet lo había recibido con 3.200 (127 filas); se restauró **Precio 1 = 2.500,00** en G76:G202 y se verificó (127/127; 0 otras celdas cambiadas). Precio 2 no se tocó (ya era 2.500).
- Pendiente de Leo/Cindy: devolver ACRI028 a 2.500 en **Siigo** (si no, la próxima sincronización lo vuelve a subir) y la variante 01 en **Shopify** (única con 3.200). Con esto, el único producto desfasado de Shopify que era por la prueba queda resuelto; quedan 7 productos con variantes desfasadas por cambios reales de Siigo (ver SHOPIFY_VARIANTES_DESFASADAS_2026-12-11.csv, ACRI028 ya no aplica).
- Lección de método: el cuadro de nombre a veces no recibe el clic; fiable = JS `document.getElementById('t-name-box').focus(); .select()` y luego escribir con `type`.

## Registro 2026-12-12 (2) — Etapa B: color en el Sheet (migrado) y login de Access verificado
- **Login:** el Worker de fotos ahora verifica la firma del JWT de Cloudflare Access (emisor, vigencia y audiencia `ACCESS_AUD`) en vez de confiar en un encabezado de texto. Probado: token falso/basura → 401; con la sesión de Leo, rol super. Versión de producción `485e2264`.
- **Sheet (producción) modificado con OK de Leo:** columnas X–Z renombradas a «Color (hex)», «Acabado del color», «Nombre del color» (encabezados escritos desde la sesión de Chrome de Leo porque la fila 7 está protegida para la cuenta de servicio) y 478 colores migrados desde `colores.json` con `scripts/migrar-colores.mjs` (app de fotos). Formato: X = `#hex` o `#hex #hex2 #hex3`; Y = clave de acabado (glitter, gato, duo, aurora, perla, metal); Z = nombre. La etiqueta corta `l` (7 casos) se queda en `colores.json`.
- **Verificación:** copia previa `copias_de_seguridad/sheet_base_antes_color_2026-12-12.csv`; comparación celda por celda: 478/478 coinciden con colores.json; solo cambiaron columnas X–Z (nada más en las 1.982 filas).
- **Catálogo:** rama `feat/color-en-sheet` (commit 805145f): lee X–Z del Sheet (prioridad) y usa colores.json de respaldo; los 478 resultan idénticos campo por campo. En vista previa https://prueba.catalogo-supremenails.pages.dev: 478 colores desde el Sheet, 38 grupos de color, sin errores. **Producción del catálogo aún NO desplegada** (falta OK de Leo; al desplegar, fusionar la rama a `main`).
- **Panel:** ya lee el color desde el Sheet con respaldo a colores.json (commit en la app de fotos; sin desplegar). 478/478 iguales.
- Lección: nunca `pkill -f` con un patrón que aparece en el mismo comando (mata la propia terminal); usar `fuser -k PUERTO/tcp`.
- Pendiente de etapa B: pantalla Color con guardado (endpoint de escritura verificado: confirma que la fila tiene el SKU antes de escribir, solo X–Z, historial y deshacer), luego caché del panel invalidada tras cada escritura.

## Registro 2026-12-12 (3) — Catálogo con color desde el Sheet PUBLICADO en producción (OK de Leo)
- `feat/color-en-sheet` fusionada a `main` (fast-forward) y desplegada: despliegue `f6da620d` (commit 6541044). **Punto de retorno: despliegue anterior `b8de7e0d`** (commit 6165e9b, idéntico en index.html/colores.json a `main` previo 4852bdc).
- Verificado en catalogo.supremenails.co: 478 colores desde el Sheet, 478 de respaldo, 788 tarjetas, 38 grupos de color, sin errores de consola. `main` = producción.

## Registro 2026-12-12 (4) — Etapa B: pantalla Color con guardado real, probada (NO desplegada) + incidente de pruebas
- **Código (app de fotos, commit local):** `src/lib/panelColor.ts` (guardado en X–Z con 5 reglas: comprobar SKU en la fila y reubicar si las filas se movieron; solo X–Z; *compare-and-set* — si otra persona cambió la celda no se pisa y se devuelve el valor actual; releer y comparar tras escribir; historial en R2 `estado/historial-panel.json` con escritura condicional), rutas `POST /api/panel/color` (solo super/admin, rechaza orígenes ajenos), `GET /api/panel/historial`, `?fresco=1` en `/api/panel/datos` (tras guardar, el panel pide datos frescos). Pantalla Color del panel: cambio instantáneo + cola de guardado en segundo plano en lotes de 40, reintento automático sin conexión (avisos), conflictos (se muestra lo que hay en el Sheet), Deshacer, historial. «No lleva color» = `NO LLEVA` en la columna X (el catálogo lo ignora hoy; si algún día se usa sobre una variante que ya está en colores.json, hay que enseñar al catálogo a respetarlo).
- **Sugerencia de color (corrección de Leo):** el nombre del producto (viene de la etiqueta) manda sobre la medición de la foto: transparente/clear/blanco/negro/rojo/rosa/nude… (37 de 466 pendientes). Si el nombre trae dos colores distintos se mide la foto. El panel NO tiene OCR (no lee texto dentro de la imagen).
- **Seguro:** el Sheet real solo lo escribe el Worker con `ENVIRONMENT=production` (probado con un test sin red).
- **Pruebas** (sobre una pestaña con copia de los datos reales dentro de la hoja de pruebas, ya borrada): guardar, deshacer, conflicto, fila movida, SKU inexistente, valores inválidos, nombre con `=` (queda como texto), lote de 45 (envía 40+5), sin conexión + reintento, historial. Todo OK. Hallazgo: un cambio de rol en `render()` mandaba al usuario fuera de la pestaña Color (corregido).
- **INCIDENTE (corregido):** un servidor `wrangler dev` antiguo seguía ocupando el puerto 8799 con la config que apuntaba al Sheet REAL; mis pruebas de guardado fueron a producción: ACRI001 (fila 31, escrito y deshecho) y ACET002-01 (fila 10, `#FF0000/Mi cambio`) en X–Z, durante unos minutos, más historial de prueba en R2. Se restauró la fila 10 (`values:clear`), el Sheet real quedó **idéntico byte a byte** al estado verificado tras la migración (`despues_color.csv`), y se borró el historial de prueba de R2. Efecto en el catálogo: ninguno visible (son aceites, no grupo de color). Medidas: guardia en código (arriba), `ENVIRONMENT=pruebas-copia` para pruebas, verificar `entorno` en `/api/panel/yo` ANTES de cualquier prueba de escritura, matar servidores por PID (`ps … | awk '/[w]rangler dev/'`), borrada la config local que apuntaba al Sheet real.
- **Pendiente:** OK de Leo para desplegar el panel (etapa B) a producción y, con él mirando, hacer un cambio de color de prueba reversible en una variante que él elija. Luego: catálogo respeta `NO LLEVA`; etapa C captura en bloque.

## Registro 2026-12-12 (5) — Etapa B DESPLEGADA a producción (OK de Leo)
- Worker `supreme-nails-captura-fotos-production`: versión nueva `13e6fed3-ee87-4cab-88e1-eaea7e068c96` (commit 24b7b62). **Punto de retorno:** `485e2264-2389-4349-b946-cc9dbcd5c654` (`npx wrangler rollback 485e2264-2389-4349-b946-cc9dbcd5c654 --env production`).
- El inicio de sesión de wrangler había vencido: se renovó con `NODE_OPTIONS="--dns-result-order=ipv4first …" npx wrangler login` (la página solo espera ~1 min: lanzar el comando cuando Leo ya esté mirando Chrome).
- Pendiente: prueba reversible con Leo mirando (una variante no visible: cambiar color, ver el Sheet, deshacer) y comprobar historial.

## Registro 2026-12-12 (6) — Panel: filtro por categoría, buscador y paginación, y «lleva color» por producto (probado, NO publicado)
- **Pedido de Leo:** (1) filtrar por categoría con un diseño profesional (no la fila de chips de la Galería), (2) buscador, categoría y paginación también en Color (abría las 462 variantes de golpe), (3) poder quitarle el color a un producto entero (SEMI040 removedor, base coat), (4) versión web de escritorio. Leo eligió la opción A de filtro y aceptó el orden: 1-3 ahora, escritorio después y antes de la etapa C.
- **Código (app de fotos, commit 1cef37b):** `panel/modulo-filtros.js` (nuevo; lo inserta `scripts/construir-panel.py`): barra buscador + botón «Categoría» (hoja con las 17 categorías ordenadas por cantidad, las cantidades respetan búsqueda y filtros; las de 0 quedan atenuadas), etiqueta «GEL ✕», categoría recordada entre pestañas; paginación (Productos 20, Color y Galería 24) con «‹ 1–24 de 462 · Página 1 de 20 ›» y selector de página; en la cuadrícula de Color solo se cargan las fotos de la página y «Aprobar las 24 de esta página» (la selección sobrevive entre páginas y se avisa «Incluye N de otras páginas»); «Dejar para después» ahora manda la variante al final de la cola (antes no hacía nada visible). Interruptor «Círculos de color» en la ficha: apagar = `NO LLEVA` en cada variante real del producto (confirma si hay colores guardados; Deshacer e historial como el resto); el servidor envía `catConColor` y `noLlevaTodas`, y un producto con todas sus variantes en NO LLEVA sale de la cola de Color.
- **Catálogo (rama `feat/no-lleva-color`, commit fb5eef3, NO fusionada):** `NO LLEVA` en «Color (hex)» ⇒ la variante no lleva color aunque colores.json tenga uno (`SHEET_NOCOLOR`). Probado en una página local simulando el caso. Sin esto el interruptor no tendría efecto para el cliente.
- **Pruebas** (en la copia de pruebas, entorno `pruebas-copia`, verificado antes): categoría + paginación en teléfono (375 px), búsqueda, estado vacío con «Quitar filtros», selección entre páginas, interruptor en SEMI040 (1 variante) y SEMI015 (7 variantes, 4 con color: pide confirmación), Deshacer, recarga (queda guardado). El Sheet real se comparó después: 0 filas `NO LLEVA`, colores de SEMI015 intactos. Servidores cerrados, historial de prueba borrado de R2. Queda en la hoja de pruebas la pestaña de copia (se puede borrar o reutilizar).
- **Pendiente:** OK de Leo para publicar panel (`wrangler deploy --env production`; punto de retorno actual `13e6fed3-ee87-4cab-88e1-eaea7e068c96`) y catálogo (fusionar rama + `tools/desplegar.sh produccion --confirmo`); luego propuestas de diseño para la versión de escritorio (menú lateral, lista + detalle, más columnas) antes de la etapa C.

## Registro 2026-12-12 (7) — PUBLICADOS en producción (OK de Leo): catálogo con NO LLEVA + panel con filtros, paginación e interruptor de color
- **Catálogo:** rama `feat/no-lleva-color` fusionada a `main` (35fbb6d) y desplegada: despliegue `a94a289b`. **Punto de retorno:** `f6da620d-8d0e-4105-8b9e-e937f4f8b2ec`. Verificado: producción trae `SHEET_NOCOLOR` y carga las 15 categorías normalmente.
- **Panel (Worker):** versión `43b4b8b0-085d-43e1-b6f0-94809f5907f2` (commit 1cef37b). **Punto de retorno:** `13e6fed3-ee87-4cab-88e1-eaea7e068c96`. `/panel` y `/api/panel/datos` siguen protegidos (302 a Access).
- **Arreglo a `tools/desplegar.sh`:** el paso «Punto de retorno» abortaba el script antes de subir (pipefail + `head -1`); ahora lleva `|| true`. Antes de arreglarlo el intento no subió nada (producción siguió en `f6da620d`).
- **Pendiente:** prueba reversible con Leo en producción (cambiar el color de una variante poco importante, mirar el Sheet, Deshacer); luego propuestas de diseño para escritorio y etapa C.

## Registro 2026-12-12 (8) — Panel: el color parte APAGADO; «Color de referencia» opcional por producto (probado, NO publicado)
- **Problema (Leo):** la cola de Color pedía color a 462 variantes que no lo necesitaban. Medido en el Sheet real: 458 eran productos de UNA sola variante (170 Charlotte, 94 Kinails, 164 acrílicos y otras marcas, 30 que ni son color: removedor, base, top, primer). Charlotte y Kinails guardan cada color como un producto aparte (GELCH001, GELCH002…). El catálogo solo muestra el selector de círculos cuando un producto tiene 2+ variantes con color (`isColorGroup`, `k>=2`), así que para esos productos el color no cambia nada de lo que ve el cliente. La regla por categoría que puse yo (todo SEMI/GEL/ACRI lleva color) era la causa.
- **Regla nueva (commit en la app de fotos, ver git log):** `llevaColor` = no apagado a mano Y (categoría de color con 2+ variantes reales, O ya tiene color guardado, O se está prendiendo ahora). Servidor (`src/lib/panel.ts`) y cliente (`recalcColor` en `panel/modulo-filtros.js`) usan la misma regla. «2+ variantes» NO se aplica a cualquier categoría: medido, abriría 244 variantes más de Decoración, Pestañas, Puntas… que no son color.
- **Interruptor en la ficha:** con círculos por defecto (categoría de color + 2+ variantes) se llama «Círculos de color» y apagarlo marca `NO LLEVA` (como antes). Cualquier otro producto muestra «Color de referencia», APAGADO por defecto; prenderlo abre la pantalla de color solo para ese producto (sugerencia por nombre, «Guardar color de referencia», «No lleva color»); al guardar vuelve a la ficha; «Cancelar» vuelve sin guardar nada (si tenía `NO LLEVA`, esa marca se quita: queda en el estado por defecto). Apagar uno con color pide confirmar y lo deja en `NO LLEVA` (así también se anula un color que venga de colores.json), con Deshacer. Si el producto no tiene foto, avisa y no hace nada. Sin columnas nuevas: «encendido» = tiene color guardado.
- **Efecto:** cola de Color 462 → 4 (ACRI028, GELKN793, SEMI021, SEMI036); la insignia, el filtro «Sin color» y la Galería dejan de marcar «sin color» a los productos sueltos.
- **OJO — pendiente de diseño:** el catálogo hoy NO muestra el color de referencia de un producto suelto (no hay selector con una sola variante). Para que capturar esos colores sirva hay que decidir con Leo qué ve el cliente (ej.: puntito de color en la tarjeta y filtrar el catálogo por color) — proponer 2–3 diseños. Tercera vía, decisión de Leo: juntar los colores de Charlotte/Kinails bajo un solo «Código padre» (una tarjeta con selector, como ACRI028); cambia el catálogo y toca el Sheet.
- **Pruebas** (copia de pruebas, entorno `pruebas-copia` verificado; teléfono 375 px): cola=4 por categoría (ACRI 1, GEL 1, SEMI 2); GELCH002 (suelto, Charlotte): prender → sugiere «rosa» → guardar → copia del Sheet `#EE7FA9`; apagar → confirmación → `NO LLEVA`; prender de nuevo → quita la marca y abre el color; cancelar → celda vacía. SEMI040 (que ya tenía `NO LLEVA` en la copia) → prender y cancelar → vacío. GELKN793 (9 variantes): apagar y prender círculos OK. ACET001 sin foto → aviso. Sin errores de consola. Al terminar: copia del Sheet con 0 `NO LLEVA`; Sheet REAL comparado: 0 `NO LLEVA`, GELCH002/SEMI040/SEMI015-01 intactos. Servidor de pruebas cerrado (por listener del puerto 8799, no por el PID guardado); borrado `estado/historial-panel-PRUEBAS.json`.
- **Pendiente:** OK de Leo para publicar el panel (`wrangler deploy --env production`; punto de retorno actual `43b4b8b0-085d-43e1-b6f0-94809f5907f2`). Luego: diseño de qué ve el cliente del color de referencia, versión de escritorio (2–3 diseños) y etapa C.

## Registro 2026-12-12 (9) — PUBLICADA en producción (OK de Leo): regla de color apagado por defecto + «Color de referencia»
- **Panel (Worker):** versión `584dff55-fd68-4083-a0ef-3ef2077952cf` (commit 81e7aaa de la app de fotos). **Punto de retorno:** `43b4b8b0-085d-43e1-b6f0-94809f5907f2` (`npx wrangler rollback 43b4b8b0-085d-43e1-b6f0-94809f5907f2 --env production`).
- **Verificado en producción** (sesión de Leo en Chrome, solo lectura; no se escribió nada): entorno `production`, rol Super, 998 productos, cola de Color = 4 (ACRI 1, GEL 1, SEMI 2). `/panel`, `/api/panel/datos`, `/api/panel/yo` y el POST de color sin sesión redirigen a Access (302). Catálogo responde 200.
- **Pendiente:** (1) propuestas de diseño: qué ve el cliente del color de referencia de un producto suelto; (2) versión de escritorio (2–3 diseños); (3) etapa C. La prueba reversible de color en producción con Leo sigue pendiente (ahora la cola tiene solo 4 variantes: sirve cualquiera de ellas).

## Registro 2026-12-12 (10) — Propuestas de diseño: color de referencia en el catálogo y agrupar por producto (sin código; espera elección de Leo)
- **Pedido de Leo:** (a) diseño de qué ve el cliente del color de referencia, (b) luego versión de escritorio del panel, (c) IMPORTANTE: al buscar un producto para darle color, mostrar PRODUCTOS agrupados (un producto con 15 variantes = una fila; al tocarlo se ven sus variantes y se editan/ocultan EN BLOQUE), no las variantes sueltas.
- **Mockups** (artefacto privado, fotos reales de Charlotte y JELLY COLOR M&Y): https://claude.ai/artifact/Q3KeGzmt5MBGRbURSCYALM — A puntito en la tarjeta; B puntito + filtro por familias de color (recomendada, reutiliza `COLOR_FAMS`/`colFam` del catálogo); C carta de colores (vista de círculos con número). Panel: lista de Color agrupada por producto con tira de puntos (con color / sin color) y chip «N sin color»; pantalla de producto con cuadrícula de variantes, selección múltiple y barra de acciones (Poner color / Ocultar / Agotado). No se pudo verificar visualmente en Chrome (la captura se colgó): revisado solo leyendo el código.
- **Nota técnica:** Ocultar y Agotado en bloque dependen de la etapa D (hoy el panel es de solo lectura para visibilidad/agotado); el color en bloque ya existe (cuadrícula con aprobar sugeridos). Los conteos de los mockups son de ejemplo.
- **Pendiente:** que Leo elija A/B/C y confirme la pantalla agrupada; luego implementar (catálogo: rama aparte + preview; panel: copia de pruebas) y después versión de escritorio (2–3 diseños) y etapa C/D.

## Registro 2026-12-14 (11) — Sheet REAL: columna «Grupo» (AA) creada y llenada con los grupos aprobados por Leo
- **OK de Leo** a la lista `PROPUESTA_GRUPOS_2026-12-12.csv` (32 grupos, 433 productos sueltos de SEMIPERMANENTES/GEL/ACRILICOS; 68 quedan solos: top/base coat, primer, removedor, promos). 258 de 433 salen de nombre+número (seguros); el resto por reglas de nombre (Miracle, acrílicos, algunos geles).
- **Respaldo antes:** `/mnt/4E5AFC695AFC4EE9/compartido_pc_portatil/copias_de_seguridad/sheet_base_antes_grupos_2026-12-14.csv` (1.982 filas); copia después: `sheet_base_despues_grupos_2026-12-14.csv`.
- **Hecho:** AA7 renombrado «Columna 5» → **«Grupo»** (desde la sesión de Chrome de Leo: la fila 7 está protegida para la cuenta de servicio) y 433 celdas escritas con `scripts/agrupar-sheet.mjs --aplicar --sin-encabezado` (app de fotos). El script hace simulacro por defecto, no pisa celdas con valor, reconfirma SKU y celda vacía justo antes de escribir y verifica leyendo de nuevo.
- **Verificado:** comparando CSV antes/después, las únicas celdas distintas son la columna AA (433 valores + el encabezado); ninguna otra. Catálogo en producción responde 200 (ignora columnas que no conoce). «Código padre» NO se tocó (Shopify y lo demás que dependa de él, intactos).
- **Reglas del grupo:** el catálogo y el panel deben agrupar por `Grupo` si tiene valor, si no por «Código padre». Cada variante conserva su SKU, precio, fotos y carrito. Para corregir un producto mal agrupado basta cambiar su celda de Grupo.
- **Cosmético pendiente:** nombres de grupo con singular/plural mezclado («SEMIPERMANENTE KINAILS» vs «SEMIPERMANENTES CHARLOTTE»); editables en el Sheet.
- **Pendiente:** (1) catálogo lee `Grupo` y muestra un producto con círculos de color (rama aparte + preview, publicar solo con OK); (2) panel: Color/Galería agrupados por producto; (3) colores sugeridos desde la foto y aprobados en bloque; (4) quitar el interruptor «Color de referencia»; (5) versión de escritorio.

## Registro 2026-12-14 (12) — Catálogo lee la columna «Grupo» (rama `feat/grupo-columna`, SOLO en prueba)
- **Qué hace:** una fila con «Grupo» y sin «Código padre» propio pasa a ser opción de un solo producto (ej. «Semipermanentes Charlotte», 108 opciones). Si la fila ya tiene un padre distinto, manda el padre. Sin columna Grupo, el catálogo funciona igual que antes.
- **Detalles:** clave interna `g-…` oculta en tarjeta y ficha (al elegir una variante se ve su SKU real); la etiqueta de cada opción es lo que su nombre trae de más (004, REGINA, TRANSPARENTE) sin palabras comunes (p. ej. «8 ml»); carrito/precio/foto siguen por SKU; caché subió a v3.
- **Probado (local, 375 px, datos reales del Sheet):** Semipermanentes pasó de 415 a 76 tarjetas; 29 grupos nuevos con 412 variantes, 0 SKU duplicados; abrir Charlotte, elegir 008 → «Semipermanentes Charlotte 008», agregar al carrito (queda SEMICH008). Los grupos viejos (ACET002) conservan su código. Los 501 de consola son el servidor local sin POST (analítica), no un fallo.
- **Publicado en PRUEBA:** https://prueba.catalogo-supremenails.pages.dev (commit de la rama). Producción NO se tocó (sigue sin catalogCache_v3).
- **Límite conocido:** mientras las variantes no tengan color, los grupos grandes muestran la lista de códigos (sin círculos ni buscador). Al capturar colores (≥60 % del grupo) el modal cambia solo a círculos con buscador, familias y «Por color».
- **Pendiente:** OK de Leo para fusionar a main y publicar; panel agrupado (Color/Galería); capturar colores en bloque.

## Registro 2026-12-14 (13) — Colores de 328 variantes puestos por Claude en el Sheet REAL (columna X «Color (hex)»)
- **Pedido de Leo:** «Tú vas a colocar el color de cada variante» (Charlotte y Kinails), no él a mano.
- **Cómo se midió (sin capturar nada a mano):** de la foto 1 de cada SKU, según el tipo de foto: uña de muestra (Charlotte: mediana sin reflejos), punta de muestra del pincel (Kinails promo; si no hay punta, la gota del frasco o la ventana de la etiqueta), piedra del tapón (Miracle: disco más uniforme que no es dorado ni fondo), cuerpo del frasco (Funchang). Revisado a ojo en hojas de contacto foto+color; 12 casos corregidos a mano (Kinails 085/096, Miracle 009/018/041/043/044/045/051/053/074/077, Charlotte 100 negro).
- **Escrito:** 328 celdas X (Charlotte 132, Kinails 92, Miracle 68, Funchang 36) con `scripts/colorear-sheet.mjs --aplicar` (simulacro por defecto; no pisa celdas con valor ni «NO LLEVA»; reconfirma SKU y celda vacía; verifica). Respaldo antes: `copias_de_seguridad/sheet_base_antes_colores_grupos_2026-12-14.csv`; después: `…despues_colores_grupos_2026-12-14.csv`. Comparado: la única columna distinta es X (328 celdas).
- **Resultado en PRUEBA (375 px):** Charlotte 107/108 con color, Kinails 85/85, Miracle 68/68, Funchang 36/36 → el modal cambió solo a círculos con buscador, familias (Rosas, Rojos…) y «Por color». Producción no cambia: esos productos sueltos aún no se agrupan allí.
- **Sin color todavía (fotos que no son de muestra, color no medible):** SEMICH001 (foto de frasco), Vidrio 202–212 y Blossom 501–506 (frasco negro, color solo en un punto del tapón), Rubber Base 401–405, Ojo de gato Diamante 301–303, acrílicos (jarras/polvos), GELCH/GELKN/GELILU/GELVF, Valef, Poly Gel. Esos grupos siguen mostrando números hasta que se les ponga color (por nombre o a mano).
- **Pendiente:** OK de Leo para publicar el catálogo (rama `feat/grupo-columna`); panel agrupado (Color/Galería); corregir en el panel cualquier color dudoso (el panel puede editar X).

## Registro 2026-12-14 (14) — Decisión de Leo: se retiran los círculos de color; las variantes se ven con su foto en miniatura
- **Pedido (Leo):** «Me arrepiento de los circulitos… más detalles = más trabajo». En vez de círculos, cada variante muestra su foto pequeña con zoom (20–30 %), para TODO producto con variantes, sea color o no.
- **Hecho (rama `feat/grupo-columna`, solo PRUEBA):** `isColorGroup` ahora siempre es falso (modo círculos retirado); `MINIATURAS_HASTA` = 9999 (toda opción lleva foto; antes pasadas 12 salía solo el código); zoom de la miniatura 1.08 → 1.25; en listas de más de 24 opciones aparece un buscador por número o nombre. Probado a 375 px con Charlotte (108): miniaturas con zoom, buscar «047» deja 1, elegirla → SEMICH047.
- **Consecuencia:** ya no hace falta capturar colores. Los 328 colores escritos en la columna X del Sheet quedan guardados pero sin uso (inofensivos; el panel de color ya no es prioridad). El interruptor «Color de referencia» y la cola de Color del panel pierden sentido.
- **Pendiente:** OK de Leo para publicar a producción; decidir qué hacer con la pestaña Color del panel; panel agrupado por producto (Galería/Productos).

## Registro 2026-12-14 (15) — PUBLICADO en producción: catálogo con «Grupo» y miniaturas
- Con OK de Leo. Rama feat/grupo-columna fusionada a main (commit cf0c26d) y publicada con tools/desplegar.sh produccion. **Punto de retorno:** despliegue de producción anterior a94a289b-0f2d-43e9-834a-f4efd589d32a (commit e340f4e).

## Registro 2026-12-14 (16) — Panel simplificado (SOLO local/pruebas, sin publicar): agrupa por «Grupo» y sin Color
- **Server (`src/lib/panel.ts`):** lee la columna AA «Grupo» con la misma regla del catálogo (solo si la fila no tiene un padre distinto); clave `g-…`; el nombre del producto es el del grupo. En la copia de pruebas: 998 → 597 productos (32 grupos: Charlotte 108, Kinails 85, Miracle 70, Funchang 36…).
- **Cliente:** sin pestaña Color (solo Productos y Galería), `canColor()` falso (sin interruptores ni «Fotos y color»), sin chip «Sin color», sin clave interna `g-…` en el subtítulo, «N variantes» con singular/plural correcto.
- **Probado** en copia de pruebas (entorno confirmado `pruebas-copia`, solo lecturas; refrescada con el Sheet real de hoy): lista agrupada, ficha de Charlotte con sus 108 variantes. Servidor de pruebas cerrado; no se escribió nada.
- **Pendiente:** OK de Leo para publicar el Worker. Galería sigue mostrando variantes sueltas (agrupar en una siguiente vuelta). Luego: versión de escritorio, etapa C (fotos en bloque), D (agotado/ocultar, incl. en bloque).

## Registro 2026-12-14 (17) — PUBLICADO en producción: panel agrupado por «Grupo» y sin Color
- Con OK de Leo («siga adelante con mucho cuidado»). Worker de fotos **2eba529a-7f99-4f1a-a08b-f1ffcb1bbec7** (commit a0ce8a9). **Punto de retorno:** 584dff55-fd68-4083-a0ef-3ef2077952cf.
- **Verificado en producción** (sesión de Leo, solo lecturas): entorno `production`, rol super, 597 productos, pestañas Productos y Galería, Charlotte con 108 variantes, sin banner de pruebas. `/panel`, `/api/panel/datos`, `/api/panel/yo` y POST `/api/panel/color` sin sesión → 302 a Access. Catálogo 200.
- **Pendiente:** versión de escritorio (2–3 propuestas visuales primero), etapa C (fotos en bloque), D (agotado/ocultar, también en bloque), Galería agrupada.

## Registro 2026-12-14 (18) — Panel de escritorio (opción A) hecho y probado SOLO local (sin publicar)
- Leo dijo «continua» sin elegir: se tomó la opción A recomendada (menú lateral + lista y ficha lado a lado). Maquetas A/B/C en el lienzo de Claude (https://claude.ai/artifact/42SDMjbzqNzxiF786UvmdF).
- **Qué hace (≥1180 px de ancho):** menú lateral fijo con marca; lista de productos (sticky, con scroll propio, conserva su posición) y ficha del producto al lado, con la fila elegida resaltada; hojas (categoría, historial, detalle) como panel lateral derecho; Galería en cuadrícula adaptable; barras flotantes reposicionadas. Debajo de 1180 px queda el diseño móvil de siempre.
- **Archivos:** `panel/escritorio.css` (nuevo, se inserta antes de `</style>`), bloque «Escritorio» al final de `scripts/construir-panel.py` (`isWide`, `mdHtml`, clase `wide` en `body`, resalte `.cur`, marca `.nbrand`).
- **Probado** en `pruebas-copia` (entorno confirmado, solo lecturas) a 1440, 1180, 1100 y 375 px: sin desbordes horizontales; nombres largos y 108 variantes bien; móvil intacto. Servidor cerrado.
- **Pendiente:** OK de Leo para publicar el Worker (retorno: 2eba529a-7f99-4f1a-a08b-f1ffcb1bbec7). Tablet (<1180) usa el diseño móvil. Reglas de calidad añadidas a CLAUDE.md (sin commit).

## Registro 2026-12-14 (19) — PUBLICADO en producción: panel de escritorio (opción A)
- Con OK de Leo. Worker de fotos **4d35f92c-9a37-4abe-8dc9-b0f150ce2485** (commit 2148cea). **Punto de retorno:** 2eba529a-7f99-4f1a-a08b-f1ffcb1bbec7.
- **Verificado en producción** (sesión de Leo, solo lecturas, ventana de 1685 px): entorno `production`, rol super, 597 productos, clase `wide` activa, lista+ficha, menú Productos/Galería, sin desborde horizontal. `/panel`, `/api/panel/datos`, `/api/panel/yo` y POST `/api/panel/color` sin sesión → 302 a Access.
- **Siguiente:** etapa C (subir fotos en bloque desde el panel), luego D (agotado/ocultar, también en bloque) y E (retirar la app vieja). Pendientes sueltos: prueba reversible del panel con Leo, copia externa de fotos, tablet (<1180 px), Galería agrupada.

## (20) 2026-12-16 — Panel: fotos y estado desde el panel (etapas C y D) publicado
- Roles guardados en PANEL_ROLES (secreto, no en el repo): Super = Leo; Admin = 2 correos del equipo; los demás = General (solo mira).
- Dominio: `supremenails.co` está en Namecheap (apunta a Shopify); `catalogo` es un CNAME a Pages. No se mueve el DNS. Nombre corto propuesto `panel.supremenails.co` (un registro nuevo en Namecheap) — pendiente; antes debe quedar cubierto por Access (equipo y admin) y probarse sin sesión → login.
- Worker panel publicado: versión e2c37b24 (anterior para volver: 0c426b0e). Commit local en el repo del Worker.
- Nuevo: capa `/api/panel/op/*` (fotos, intercambiar, estado, disponibilidad, sesion, objetivos) con rol (General=403) y control de Origin; `/api/panel/estado` GET (leer) y POST (Visible/Agotado/No fotografiar; solo Super cambia «No fotografiar»; compare-and-set, historial, deshacer).
- Panel cliente: Fotos (Captura/Buscar/Sesión) + Galería con todas las acciones de la app vieja; Sesión con categorías en hoja multi-selección y paginada; Buscar paginada; ficha con interruptores y acciones en bloque.
- Pruebas: entorno `wrangler.pruebas-fotos.toml` (Sheet = COPIA + R2 local) — nunca escribe el Sheet/R2 reales.
- NO probado: rol General en vivo, iPhone, tablet, cámara real. Falta prueba conjunta en producción (foto real + Agotado, reversible).
- App vieja NO se apaga hasta cumplir `PANEL_PARIDAD_APP_FOTOS.md`.

## (21) 2026-12-16 — Accesos cortos al panel (opción A) publicados
- Una CNAME `panel.supremenails.co` → workers.dev NO funciona: un Worker solo admite dominio propio si el dominio está en Cloudflare (docs: Custom Domains). Namecheap no se tocó (siguen A @ → Shopify, CNAME catalogo y www).
- Hecho: `_redirects` en el catálogo: `/panel` y `/admin` (con y sin barra final) → 302 al panel del Worker. Access sigue pidiendo el código al correo. `tools/desplegar.sh` ahora incluye `_redirects` en la lista de archivos.
- Producción: despliegue Pages 7140f3b9 (commit ed9f32b). Punto de retorno: c19f5014 (el anterior).
- Nombre propio limpio (que quede en la barra) solo con dominio nuevo en Cloudflare (~10 USD/año): decisión pendiente de Leo.
- Roles: probados por simulación local (`ROL_LOCAL_PRUEBA`, solo fuera de producción): Super/Admin/General correctos en servidor y pantalla.

## (22) 2026-12-16 — Menú de cuenta del panel publicado
- Panel: botón con inicial + rol (celular) y tarjeta de usuario al pie del menú lateral (escritorio) abren una hoja con correo, rol y qué puede/no puede hacer, Historial y Revisión (solo Super/Admin), ayuda corta y «Cerrar sesión» (salida oficial de Cloudflare Access `/cdn-cgi/access/logout`; avisa si hay fotos sin subir).
- `/revision` ahora responde 403 a General. Probado con Super/Admin/General en la copia de pruebas (375 y 1440 px).
- Publicado: Worker versión 3f6e3357 (punto de retorno ec497017). Verificado en producción (solo lectura): rol Super, 597 productos, sin desborde.
- Pendiente: probar «Cerrar sesión» real con Leo; aviso de sesión vencida; gestión de personas/roles desde el panel (decisión aparte).

## (23) 2026-12-16 — Aviso de sesión vencida, registro de errores con código y auditoría (NO publicado todavía)
- Construido y probado en local (repo del Worker). Producción sigue en el Worker 3f6e3357; todo espera el OK de Leo.
- Registro de errores: el usuario ve «mensaje + código»; el detalle técnico queda en un registro privado (solo Super, 30 días, fuera del respaldo).
- Aviso de sesión vencida: las llamadas del panel se distinguen de un corte de internet.
- Auditoría independiente + propia: se corrigieron hallazgos de seguridad y robustez (control de roles en el servidor, qué entrega la ruta pública de fotos, cola de subida, accesibilidad). Por seguridad el detalle de lo corregido NO se publica aquí mientras producción no tenga el arreglo; está en la bitácora local de Leo.
- Pruebas automáticas nuevas en el repo del Worker (`npm test`, `npm run test:roles`).
- Pendiente: publicar con OK de Leo y verificar en producción.

## (24) 2026-12-16 — Paquete de la auditoría PUBLICADO (Worker a9a816c3)
- Publicado con el OK de Leo: aviso de sesión vencida, registro de errores con código, guardia de rol en las rutas de escritura heredadas, /fotos solo sirve fotos, cola de subida y accesibilidad corregidas, mapas de origen + versión en cada error + observability.
- Punto de retorno: 3f6e3357. (Comando: npx wrangler rollback 3f6e3357-c9b3-4703-bb29-3dd81377f9ba --env production)
- Verificado en producción (solo lectura): sin sesión todas las rutas del panel, /revision, /admin/* y las APIs → login (302); con X-Requested-With → 401. /fotos/estado/no-disponibles.json, objetivos-fotos.json y estado/errores/* → 404 (antes eran públicos); una foto real sigue 200. Como Super: panel con 597 productos, menú de cuenta con Registro de errores, app vieja y su lista (1975) cargan. Catálogo 200 y /panel redirige.
- NO verificado: sesión realmente vencida, cerrar sesión real, Admin/General con su correo, iPhone/tablet, cámara real, que el registro reciba un error real de producción.

## (25) 2026-12-16 — Cerrar sesión vuelve a /panel (Worker e0403dec)
- Defecto mío: el botón enviaba a `/cdn-cgi/access/logout` sin destino; Access devolvía a la raíz (app vieja) y parecía que no se cerraba. Ahora usa `?returnTo=<origen>/panel` (documentado por Cloudflare).
- La sesión de la aplicación de Access dura 24 h (leído en el panel de Cloudflare, sin cambios): entrar directo dentro de ese plazo es normal; para salir hay que usar Cerrar sesión.
- Publicado: Worker e0403dec (retorno a9a816c3). Verificado: rutas sin sesión → 302, foto real 200, catálogo 200, panel carga como Super con el código nuevo.
- Pendiente: Leo prueba Cerrar sesión real (debe pedir correo al abrir /panel en otra pestaña).

## (26) 2026-12-16 — Páginas de error publicadas (catálogo 404 + panel)
- Elegido por Leo: B (con ayuda) para el catálogo y C (tarjeta con código) para el panel.
- Catálogo: `404.html` (la dirección inexistente ahora responde 404 real, antes 200). El catálogo navega por `#`, así que no se rompe ningún enlace. Despliegue Pages 5fe7ecb6 (retorno 7140f3b9). `tools/desplegar.sh` incluye 404.html.
- Panel (Worker f8db36c4, retorno e0403dec): `src/lib/paginasError.ts`. Solo para navegaciones en el navegador (Accept text/html, GET, fuera de /api /fotos /miniatura /admin): 404, 403 de /revision para General y 500 con código y botón Reintentar. La API y las imágenes siguen en JSON/texto. Texto escapado.
- Verificado en producción: catálogo 404 con la marca, `/`, `/panel`, `/admin`, colores y eventos igual; Worker sin sesión → 302; foto real 200; panel 404 como Super: 404 con la página nueva (y 404 «Not found» para JSON).
- Pruebas: 18 automáticas (`npm test`) + 126 de roles.
- NO verificado: la página 500 con un fallo real en producción (solo con un ejemplo); iPhone/tablet.
