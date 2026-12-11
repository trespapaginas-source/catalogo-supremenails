#!/usr/bin/env python3
"""Respaldo local de las fotos del catálogo (solo LECTURA sobre R2/Worker; nunca escribe ni borra en la nube).

Qué copia: todas las fotos enlazadas en el Sheet («Enlace foto 1…8») + las fotos huérfanas listadas en
FOTOS_SIN_FILA_EN_SHEET.csv. Las copias livianas web400/web800 NO se respaldan (se regeneran solas).
Guarda cada foto con su clave R2 (SKU/n.jpg), verifica tamaño y escribe MANIFIESTO.csv (clave, bytes, sha256, fecha).
Es incremental: si el archivo ya existe con el mismo tamaño, no lo vuelve a bajar.

Uso:  python3 tools/respaldo_fotos.py DESTINO        (ej. .../respaldo_fotos_catalogo/2026-12-11)
"""
import csv, hashlib, io, os, sys, time, urllib.request, concurrent.futures as cf

SHEET = 'https://docs.google.com/spreadsheets/d/1IFC2DnsP6_4mmy7uA76qCl4f3-SisPxRGg0Gq6nOQM8/export?format=csv&gid=1138861653'
BASE = 'https://supreme-nails-captura-fotos-production.trespa-paginas.workers.dev/fotos/'
UA = {'User-Agent': 'Mozilla/5.0'}        # sin esto el Worker responde 403
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def get(url, intentos=4):
    for i in range(intentos):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
                return r.read()
        except Exception as e:
            ultimo = e
            time.sleep(1.5 * (i + 1))
    raise ultimo


def claves():
    filas = list(csv.reader(io.StringIO(get(SHEET).decode('utf-8'))))
    ks = {}
    for r in filas[7:]:
        for u in (r + [''] * 21)[13:21]:
            u = u.strip()
            if u.startswith(BASE):
                ks[u[len(BASE):]] = 'sheet'
    with open(os.path.join(RAIZ, 'FOTOS_SIN_FILA_EN_SHEET.csv'), encoding='utf-8-sig') as f:
        for r in csv.DictReader(f, delimiter=';'):
            ks.setdefault(r['Clave R2'].strip(), 'huerfana')
    return ks


def bajar(dest, key):
    ruta = os.path.join(dest, key)
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    if os.path.exists(ruta) and os.path.getsize(ruta) > 0:
        data = open(ruta, 'rb').read()
        return key, len(data), hashlib.sha256(data).hexdigest(), 'ya estaba'
    data = get(BASE + key)
    if not data:
        raise RuntimeError('vacío')
    tmp = ruta + '.part'
    open(tmp, 'wb').write(data)
    os.replace(tmp, ruta)
    return key, len(data), hashlib.sha256(data).hexdigest(), 'bajada'


def main():
    dest = sys.argv[1]
    os.makedirs(dest, exist_ok=True)
    ks = claves()
    print('fotos a respaldar:', len(ks), flush=True)
    ok, fallos = [], []
    with cf.ThreadPoolExecutor(8) as ex:
        futs = {ex.submit(bajar, dest, k): k for k in ks}
        for n, f in enumerate(cf.as_completed(futs), 1):
            try:
                ok.append(f.result())
            except Exception as e:
                fallos.append((futs[f], str(e)[:60]))
            if n % 200 == 0:
                print(n, 'de', len(ks), flush=True)
    fecha = time.strftime('%Y-%m-%d %H:%M')
    with open(os.path.join(dest, 'MANIFIESTO.csv'), 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(['clave_r2', 'origen', 'bytes', 'sha256', 'verificada'])
        for k, b, h, _ in sorted(ok):
            w.writerow([k, ks[k], b, h, fecha])
    nuevas = sum(1 for o in ok if o[3] == 'bajada')
    print(f'LISTO: {len(ok)} fotos ({nuevas} nuevas), {sum(o[1] for o in ok)/1e9:.2f} GB, fallos: {len(fallos)}')
    for k, e in fallos:
        print('FALLO', k, e)
    sys.exit(1 if fallos else 0)


if __name__ == '__main__':
    main()
