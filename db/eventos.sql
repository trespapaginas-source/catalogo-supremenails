-- Registro anónimo de uso del catálogo (sin cookies, sin IP, sin nombre ni ciudad escrita por el cliente).
CREATE TABLE IF NOT EXISTS eventos (
  id      INTEGER PRIMARY KEY AUTOINCREMENT,
  ts      INTEGER NOT NULL,          -- milisegundos (UTC)
  dia     TEXT    NOT NULL,          -- AAAA-MM-DD en hora de Colombia
  host    TEXT    NOT NULL,          -- catalogo.supremenails.co | prueba... (para separar pruebas)
  sid     TEXT    NOT NULL,          -- id aleatorio de la visita (sessionStorage), no identifica personas
  tipo    TEXT    NOT NULL,          -- visita | ficha | grupo | carrito_add | carrito_quitar | checkout | pedido | pedido_linea | busqueda
  sku     TEXT,                      -- SKU de la variante (llave única del Sheet)
  cant    INTEGER,                   -- cantidad (carrito/pedido_linea) o nº de resultados (busqueda)
  q       TEXT,                      -- texto buscado (solo busqueda)
  ped     TEXT,                      -- id del pedido (pedido / pedido_linea)
  total   INTEGER,                   -- total estimado en pesos (solo pedido)
  ciudad  TEXT,                      -- ciudad aproximada que calcula Cloudflare (no la que escribe el cliente)
  disp    TEXT                       -- movil | escritorio
);
CREATE INDEX IF NOT EXISTS ev_tipo_dia ON eventos (tipo, dia);
CREATE INDEX IF NOT EXISTS ev_sku      ON eventos (sku, tipo);
CREATE INDEX IF NOT EXISTS ev_sid      ON eventos (sid, ts);
