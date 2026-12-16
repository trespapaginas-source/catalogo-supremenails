#!/usr/bin/env bash
# Despliega el catálogo a Cloudflare Pages desde una carpeta LIMPIA con lista explícita de archivos.
# Por qué: la raíz del proyecto tiene zips de fotos, CSV y herramientas internas que NUNCA deben publicarse,
# y producción NO debe incluir prototipo-panel.html ni revision.html (son internas).
# Uso:   tools/desplegar.sh prueba                 → vista previa  https://prueba.catalogo-supremenails.pages.dev
#        tools/desplegar.sh produccion --confirmo  → PRODUCCIÓN (catalogo.supremenails.co)
#        añade --solo-listar para ver qué se subiría sin subir nada
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"
DESTINO="${1:-}"; shift || true
CONFIRMO=0; LISTAR=0
for a in "$@"; do case "$a" in --confirmo) CONFIRMO=1;; --solo-listar) LISTAR=1;; esac; done
[[ "$DESTINO" == "prueba" || "$DESTINO" == "produccion" ]] || { echo "Uso: $0 prueba|produccion [--confirmo] [--solo-listar]"; exit 1; }

if [[ -n "$(git status --porcelain --untracked-files=no)" ]]; then echo "✗ Hay cambios sin confirmar en archivos del proyecto. Haz commit primero (se despliega lo confirmado, no lo del disco)."; exit 1; fi

ARCHIVOS=(assets colores.json favicon.ico index.html 404.html functions _redirects)
[[ "$DESTINO" == "prueba" ]] && ARCHIVOS+=(prototipo-panel.html revision.html)

TMP="$(mktemp -d)"; trap 'rm -rf "${TMP:?}"' EXIT
git archive HEAD "${ARCHIVOS[@]}" | tar -x -C "$TMP"
if [[ "$DESTINO" == "produccion" ]]; then
  for prohibido in prototipo-panel.html revision.html; do [[ ! -e "$TMP/$prohibido" ]] || { echo "✗ $prohibido no debe ir a producción"; exit 1; }; done
fi
echo "Rama: $(git branch --show-current)  commit: $(git rev-parse --short HEAD)  destino: $DESTINO"
echo "Archivos de primer nivel que se subirían:"; ls -1 "$TMP" | sed 's/^/  · /'
[[ $LISTAR -eq 1 ]] && exit 0

if [[ "$DESTINO" == "produccion" ]]; then
  [[ $CONFIRMO -eq 1 ]] || { echo "✗ Producción requiere --confirmo (y el OK de Leo)."; exit 1; }
  echo "Punto de retorno: anota el ID del despliegue de producción actual ANTES de seguir:"
  npx wrangler pages deployment list --project-name catalogo-supremenails --environment production 2>/dev/null | grep Production | head -1 | cut -c1-80 || true   # sin «|| true», el cierre anticipado de head abortaba el script (pipefail) antes de subir
  npx wrangler pages deploy "$TMP" --project-name catalogo-supremenails --branch main --commit-hash "$(git rev-parse HEAD)" --commit-message "deploy $(git rev-parse --short HEAD)"
else
  npx wrangler pages deploy "$TMP" --project-name catalogo-supremenails --branch prueba --commit-hash "$(git rev-parse HEAD)" --commit-message "prueba $(git rev-parse --short HEAD)"
fi
