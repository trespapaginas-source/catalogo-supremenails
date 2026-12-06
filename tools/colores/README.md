# Colores de las variantes (círculos de color en la ficha)

El catálogo lee `colores.json` (raíz del repo, por SKU) y dibuja cada opción como un círculo con el color real y, si lo tiene,
su acabado (`fx`: `glitter`, `gato`, `duo`, `aurora`, `perla`, `metal`). Si un SKU no está en el archivo, o el archivo no carga,
la ficha se ve como antes (foto circular o código). Solo llevan color las variantes que **son un color** (semipermanentes,
acrílicos, geles, glitters); los diseños y medidas (DECOR056, pestañas, puntas…) no se tocan. SEMI016 (colección navideña) y SEMI021 sí: sus variantes son esmaltes de distinto color aunque se llamen Bota o Pino.

Formato: `{"version":1,"colores":{"ACRI028-COL089":{"c":"#A0AF76","fx":"glitter","n":"High Shiny Canary Green"}}}`
(`c` color principal; `c2`/`c3` colores extra para dos tonos, aurora o destellos; `n` nombre del color en la etiqueta;
`l` nombre que se muestra bajo el círculo cuando el código de la variante no dice nada, como Bota o Pino en SEMI016).

## Cómo se calcularon
1. De la foto: cada producto tiene una zona donde se ve el producto (punta del pincel, tapa del pote, banda del frasco, polvo…).
   Está en `SPEC` de `pipe.py`.
2. De la etiqueta: en los acrílicos M&Y `COL` se leyó el nombre y la línea del envase (`names.py`). Si la foto no muestra el color
   (blancos, transparentes) o sale demasiado oscura, manda el nombre. Las líneas Galaxy, Las Vegas, Reflective Diamond, Gold Coast,
   Donut e Iridescent llevan brillo.
3. `pipe2.py` junta las dos fuentes y marca `review` donde foto y nombre no coinciden.

## Volver a calcular (por ejemplo, tras editar las fotos oscuras)
Trabajar en una carpeta temporal (no en el repo) con una copia de estos archivos:
```
node grupos.mjs            # lee el Sheet → rows.json, groups.json
node dl.mjs                # baja las copias web400 → target.json, w400/
python3 -I pipe2.py        # calcula → colores_v2.json
python3 -I review.py colores_v2.json   # láminas rv_*.jpg para revisar a ojo
python3 -I exportar.py ../../colores.json
```
Las correcciones a mano van en `correcciones.json` (se aplican siempre encima). Para cargarlas desde la hoja de revisión:
`python3 -I importar_csv.py ../../COLORES_VARIANTES_PROPUESTOS.csv`.

Nota: el servidor de fotos rechaza descargas hechas con Python (403); por eso las descargas son con Node.
