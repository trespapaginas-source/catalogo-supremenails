// Cloudflare Pages Function: POST /api/evento
// Registra eventos ANÓNIMOS de uso del catálogo (qué se ve, se agrega al carrito y se pide) para el panel de métricas.
// No guarda IP, cookies, nombre ni la ciudad escrita por el cliente. Solo SKU, cantidades, texto buscado y la ciudad
// aproximada que calcula Cloudflare. Si la base no está enlazada (p. ej. en producción todavía) responde 204 y no hace nada.
const TIPOS = new Set(['visita', 'ficha', 'ficha_agotado', 'grupo', 'carrito_add', 'carrito_quitar', 'checkout', 'pedido', 'pedido_linea', 'busqueda']);
const HOSTS_OK = /^(catalogo\.supremenails\.co|([a-z0-9-]+\.)?catalogo-supremenails\.pages\.dev|localhost(:\d+)?)$/;
const SKU_OK = /^[A-Za-z0-9._\-]{1,40}$/;
const MAX_EVENTOS = 25;          // por envío
const MAX_POR_MINUTO = 80;       // por visita (sid)
const BOT = /bot|crawl|spider|slurp|headless|lighthouse|pingdom|uptime|monitor|preview|facebookexternalhit|whatsapp/i;

const dia = ts => new Date(ts - 5 * 3600e3).toISOString().slice(0, 10);   // hora de Colombia (UTC-5, sin horario de verano)
const entero = (v, min, max) => Number.isInteger(v) && v >= min && v <= max ? v : null;
const texto = (v, n) => typeof v === 'string' ? v.replace(/[\u0000-\u001f]/g, ' ').trim().slice(0, n) : null;

export async function onRequestPost({ request, env }) {
  const sinContenido = new Response(null, { status: 204, headers: { 'Cache-Control': 'no-store' } });
  const db = env.DB;
  if (!db) return sinContenido;                                                    // sin base enlazada: no hace nada
  if (BOT.test(request.headers.get('user-agent') || '')) return sinContenido;     // robots y vistas previas de enlaces

  let host = '';
  try { host = new URL(request.headers.get('origin') || request.headers.get('referer') || '').host; } catch { /* sin origen */ }
  if (!HOSTS_OK.test(host)) return sinContenido;                                  // solo desde el propio catálogo

  let cuerpo;
  try { cuerpo = JSON.parse((await request.text()).slice(0, 20000)); } catch { return sinContenido; }
  const sid = texto(cuerpo && cuerpo.sid, 40);
  const lista = cuerpo && Array.isArray(cuerpo.ev) ? cuerpo.ev.slice(0, MAX_EVENTOS) : [];
  if (!sid || !/^[A-Za-z0-9]{8,40}$/.test(sid) || !lista.length) return sinContenido;

  const ahora = Date.now(), cf = request.cf || {};
  const ciudad = texto(cf.city, 60) || null;
  const disp = cuerpo.disp === 'movil' ? 'movil' : 'escritorio';

  const reciente = await db.prepare('SELECT COUNT(*) AS n FROM eventos WHERE sid = ?1 AND ts > ?2').bind(sid, ahora - 60000).first();
  if (reciente && reciente.n >= MAX_POR_MINUTO) return sinContenido;

  const filas = [];
  for (const e of lista) {
    if (!e || !TIPOS.has(e.t)) continue;
    const sku = e.sku && SKU_OK.test(e.sku) ? e.sku : null;
    if (['ficha', 'ficha_agotado', 'grupo', 'carrito_add', 'carrito_quitar', 'pedido_linea'].includes(e.t) && !sku) continue;
    const ped = e.ped && /^[A-Za-z0-9]{6,24}$/.test(e.ped) ? e.ped : null;
    if ((e.t === 'pedido' || e.t === 'pedido_linea') && !ped) continue;
    filas.push(db.prepare('INSERT INTO eventos (ts, dia, host, sid, tipo, sku, cant, q, ped, total, ciudad, disp) VALUES (?1,?2,?3,?4,?5,?6,?7,?8,?9,?10,?11,?12)')
      .bind(ahora, dia(ahora), host, sid, e.t, sku, entero(e.n, 0, 100000), e.t === 'busqueda' ? texto(e.q, 60) : null, ped, entero(e.total, 0, 1e9), ciudad, disp));
  }
  if (filas.length) { try { await db.batch(filas); } catch { /* nunca debe romper el catálogo */ } }
  return sinContenido;
}
