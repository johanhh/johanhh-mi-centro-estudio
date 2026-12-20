/* =====================================================================
   app.js: la lógica de la interfaz.

   La idea general:
   1. Al abrir, pedimos al servidor GET /api/estado y lo guardamos en E.
   2. Con E dibujamos todo (inicio, niveles, temas, quizzes, retos).
   3. Cuando haces algo (comentar, guardar código, cambiar estado…),
      mandamos la petición a Flask con fetch, volvemos a pedir el estado
      y redibujamos. El navegador NUNCA decide las reglas: solo muestra
      lo que el servidor contesta.
   ===================================================================== */
(() => {
const R = window.RUTA;            // los niveles, desde contenido.js
let E = null;                     // el estado que manda el servidor
let cargadoEn = 0;                // cuándo llegó E (para la cuenta regresiva del quiz)
let view = 'home', curStage = null, addStage = null;
const openSet = new Set();        // temas que tienes desplegados
const quizRun = {};               // quizzes que estás respondiendo ahora mismo

const lockSvg = '<svg viewBox="0 0 24 24" width="18" height="18" aria-hidden="true"><rect x="5" y="10" width="14" height="10" rx="3" fill="currentColor"/><path d="M8 10V7a4 4 0 0 1 8 0v3" fill="none" stroke="currentColor" stroke-width="2.5"/></svg>';
const LBL = {pend: 'Pendiente', est: 'Estudiando', dom: 'Dominado'};
const MOT = ['¡Tú puedes!', 'Paso a paso se llega lejos', 'Hoy cuenta', 'Lo difícil hoy, fácil mañana', 'Un tema a la vez', 'Constancia > motivación', 'Tu yo del futuro te lo agradece'];
const $ = i => document.getElementById(i);
// esc() convierte < > & " ' en texto seguro, para que nada de lo que escribas se ejecute como HTML.
const esc = s => String(s ?? '').replace(/[&<>"']/g, c => ({'&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;'}[c]));
const md = s => esc(s).replace(/`([^`]+)`/g, '<code>$1</code>').replace(/\n/g, '<br>');
const enc = encodeURIComponent;

/* ---------- hablar con el servidor ---------- */
async function api(metodo, url, cuerpo) {
  try {
    const r = await fetch(url, {
      method: metodo,
      headers: cuerpo ? {'Content-Type': 'application/json'} : {},
      body: cuerpo ? JSON.stringify(cuerpo) : undefined,
    });
    const d = await r.json().catch(() => ({}));
    if (!r.ok) { toast(d.error || 'Algo salió mal'); return null; }
    return d;
  } catch (e) {
    toast('No pude hablar con el servidor');
    return null;
  }
}
async function cargar() {
  const d = await api('GET', '/api/estado');
  if (!d) return false;
  E = d; cargadoEn = Date.now();
  return true;
}
// Hace un cambio, muestra un aviso, recarga el estado y redibuja.
async function cambiar(metodo, url, cuerpo, aviso) {
  const d = await api(metodo, url, cuerpo);
  if (!d) { await cargar(); refresh(); return null; }
  if (aviso) toast(aviso);
  const n = d.niveles_nuevos;
  if (n && n.length) toast(`¡Desbloqueaste el Nivel ${n[0].numero}: ${n[0].nombre}!`);
  await cargar(); refresh();
  return d;
}

/* ---------- ayudas para leer el estado ---------- */
const g = id => (E && E.temas[id]) || {};
const stat = id => g(id).estado || 'pend';
const canDom = id => !!g(id).puede_dominar;
const reto = sid => (E && E.retos[sid]) || {};
const lvl = st => R.indexOf(st) + 1;
const vars = st => `--c:${st.c};--s:${st.s};--d:${st.d}`;
function topicsOf(st) {
  const t = st.topics.map(o => Object.assign({id: st.id + '-' + o.k}, o));
  (E ? E.temas_propios : []).filter(p => p.nivel_id === st.id)
    .forEach(p => t.push({id: 'p' + p.id, n: p.nombre, custom: true, pid: p.id}));
  return t;
}
const req = st => topicsOf(st).filter(t => !t.opt && !t.custom);
const isDone = st => req(st).every(t => stat(t.id) === 'dom') && !!reto(st.id).entregado;
const isOpen = st => !!E && E.desbloqueados.includes(st.id);
const stageOf = id => R.find(st => st.id === id) || R.find(st => topicsOf(st).some(t => t.id === id));
function topicObj(id) { const st = stageOf(id); return st && topicsOf(st).find(t => t.id === id); }
const comments = id => (g(id).comentarios || []).map(c => ({id: c.id, t: c.texto, at: c.fecha}));
const MINC = () => (E ? E.reglas.min_comentario : 60);
const MINR = () => (E ? E.reglas.min_reto : 80);
const nTxt = (n, a, b) => n ? n + ' ' + (n > 1 ? b : a) : '';
function hl(code, lang) {
  try { if (window.hljs) return lang && hljs.getLanguage(lang) ? hljs.highlight(code, {language: lang}).value : hljs.highlightAuto(code, ['python', 'sql', 'bash']).value; } catch (e) {}
  return esc(code);
}
const lines = c => Array.from({length: Math.max(1, c.split('\n').length)}, (_, i) => i + 1).join('\n');
const fmt = t => t ? new Date(t).toLocaleString('es-CO', {day: 'numeric', month: 'short', hour: 'numeric', minute: '2-digit'}) : '';
function langOf(name) { const m = (name || '').toLowerCase().match(/\.(\w+)$/); return m ? ({py: 'python', sql: 'sql', sh: 'bash', js: 'javascript', html: 'xml', css: 'css', json: 'json', txt: 'plaintext'}[m[1]] || 'python') : 'python'; }
function win(file, code, lang, btns) { return `<div class="win"><div class="wbar"><span class="dots"><i></i><i></i><i></i></span><span class="ftab">${esc(file)}</span><span class="sp"></span>${btns}</div><div class="code"><div class="gut">${lines(code)}</div><pre><code>${hl(code, lang)}</code></pre></div></div>`; }

/* ---------- INICIO ---------- */
function renderHome() {
  if (!E) return;
  const q = $('q').value.trim().toLowerCase();
  let all = 0, dom = 0, est = 0;
  $('grid').innerHTML = R.map(st => {
    const ts = topicsOf(st), d = ts.filter(t => stat(t.id) === 'dom').length;
    all += ts.length; dom += d; est += ts.filter(t => stat(t.id) === 'est').length;
    const vis = ts.filter(t => {
      if (!q) return true;
      const x = g(t.id);
      return [t.n, t.e, ...comments(t.id).map(c => c.t), ...(x.codigos || []).map(k => k.nombre_archivo + ' ' + k.codigo), ...(x.links || []).map(l => l.titulo + ' ' + l.url)].join(' ').toLowerCase().includes(q);
    });
    if (q && !vis.length) return '';
    const p = ts.length ? Math.round(d / ts.length * 100) : 0, open = isOpen(st), done = isDone(st), i = R.indexOf(st);
    const rq = req(st), rd = rq.filter(t => stat(t.id) === 'dom').length;
    const state = done ? '<span class="badge ok">Completado</span>' : open ? '<span class="badge now">Disponible</span>' : `<span class="badge lk">${lockSvg} Bloqueado</span>`;
    return `<article class="sc${open ? '' : ' locked'}${done ? ' done' : ''}" style="${vars(st)}">
      <div class="head"><span class="lv">Nivel ${lvl(st)}</span>${state}</div>
      <div class="head"><span class="tag">${esc(st.name)}</span><span class="pc">${p}%</span></div>
      <p class="why">${esc(st.why)}</p>
      <div class="bar"><i style="width:${p}%"></i></div>
      ${open ? `<p class="need">${rd} de ${rq.length} temas obligatorios dominados${reto(st.id).entregado ? ' · reto superado' : ' · reto pendiente'}</p>` : `<p class="need">Se desbloquea cuando domines los temas obligatorios del Nivel ${i} y superes su reto.</p>`}
      <ul class="tlist">${vis.map(t => { const s = stat(t.id), x = g(t.id), n = comments(t.id).length + (x.codigos || []).length + (x.links || []).length; return `<li><button class="trow ${s}" ${open ? `data-go="${esc(t.id)}"` : 'disabled'}><span class="ck ${s}" aria-label="${LBL[s]}"></span><span class="tn">${esc(t.n)}</span>${t.h ? '<span class="chip h">Herramienta</span>' : ''}${t.opt ? '<span class="chip o">Opcional</span>' : ''}${n ? `<small>${n} guardado${n > 1 ? 's' : ''}</small>` : ''}</button></li>`; }).join('')}</ul>
      <button class="open" data-go="${st.id}">${open ? 'Abrir cuaderno →' : 'Ver qué trae este nivel'}</button>
    </article>`;
  }).join('') || '<p class="empty">No encontré nada con esa búsqueda.</p>';
  // "Enfoque de hoy": el primer tema obligatorio que estés estudiando o que esté pendiente.
  let next = null;
  for (const st of R) { if (!isOpen(st)) break; next = req(st).find(t => stat(t.id) === 'est') || req(st).find(t => stat(t.id) === 'pend'); if (next) break; }
  const p = all ? Math.round(dom / all * 100) : 0;
  $('pct').textContent = p + '%'; $('pbar').style.width = Math.max(p, 2) + '%';
  const qz = Object.values(E.temas).filter(t => t.quiz && t.quiz.aprobado), q1 = qz.filter(t => t.quiz.intento_aprobado === 1).length;
  $('counts').innerHTML = `<span><b>${dom}</b> dominados</span><span><b>${est}</b> estudiando</span><span><b>${all - dom - est}</b> pendientes</span><span><b>${qz.length}</b> quizzes aprobados${qz.length ? ` (${q1} al primer intento)` : ''}</span>`;
  $('focus').innerHTML = next ? `<button class="vl" data-go="${esc(next.id)}">${esc(next.n)}</button>` : '<span class="vl">¡Ruta completa!</span>';
}

/* ---------- ETAPA (un nivel) ---------- */
function showStage(sid, tid) {
  const st = R.find(s => s.id === sid); if (!st) { go(''); return; }
  view = 'stage'; curStage = sid; mostrar('stage');
  if (tid) openSet.add(tid);
  buildStage(st);
  if (tid) { const el = $('tp-' + tid); if (el) setTimeout(() => el.scrollIntoView({behavior: 'smooth', block: 'start'}), 60); } else scrollTo(0, 0);
}
// TODO (Johan): agrega un botón "Cerrar todos los temas" al lado de "+ Agregar un tema propio"
// que contraiga todos los temas abiertos del nivel. Pistas:
//   - en buildStage, agrega un <button class="add" data-closeall="1">…</button>
//   - en el document.addEventListener('click', …) de más abajo, atrapa D.closeall
//   - por cada elemento de document.querySelectorAll('#stage .tp.on'): quítale la clase 'on',
//     y vacía openSet con openSet.clear()
//   - no necesitas hablar con el servidor: esto solo cambia lo que se ve.
function buildStage(st) {
  const keep = collectDrafts();
  $('stage').dataset.abiertos = E.desbloqueados.join();
  const ts = topicsOf(st);
  const open = isOpen(st);
  const tabs = `<nav class="tabs" style="--c:${st.c}"><button class="home" data-go="">← Inicio</button>${R.map(s => `<button data-go="${s.id}" style="--tc:${s.c};--ts:${s.s};--td:${s.d}" aria-current="${s.id === st.id}" title="${esc(s.name)}">${isOpen(s) ? '' : lockSvg} ${s.id === st.id ? 'Nivel ' + lvl(s) + ' · ' + esc(s.name) : 'Nivel ' + lvl(s)}</button>`).join('')}</nav>`;
  const head = `<div class="shead" style="${vars(st)}"><div><span class="lv">Nivel ${lvl(st)} de ${R.length}</span><h2>${esc(st.name)}</h2><p>${esc(st.why)}</p></div><div><div class="pc" id="spc"></div><div class="bar"><i id="sbar"></i></div><div class="reto" style="margin-top:14px"><h4>Reto del nivel</h4>${esc(st.reto)}<div id="retobox"></div></div></div></div>`;
  if (!open) {
    const prev = R[R.indexOf(st) - 1];
    $('stage').innerHTML = tabs + head + `<div class="lockbox" style="${vars(st)}"><div class="lkicon">${lockSvg}</div><h3>Este nivel está bloqueado</h3><p>Para abrirlo, domina todos los temas obligatorios del <b>Nivel ${lvl(prev)}: ${esc(prev.name)}</b> y entrega su reto. Mientras tanto, esto es lo que vas a aprender:</p><ul class="tlist">${ts.map(t => `<li class="trow" style="cursor:default"><span class="ck"></span><span class="tn">${esc(t.n)}</span>${t.h ? '<span class="chip h">Herramienta</span>' : ''}${t.opt ? '<span class="chip o">Opcional</span>' : ''}</li>`).join('')}</ul><button class="open" data-go="${prev.id}">Ir al Nivel ${lvl(prev)} →</button></div>`;
    fillStage(); return;
  }
  const body = ts.map(t => { const id = esc(t.id); return `<article class="tp${openSet.has(t.id) ? ' on' : ''}" id="tp-${id}" style="${vars(st)}">
    <button class="th" data-tog="${id}" aria-expanded="${openSet.has(t.id)}"><span class="ck" id="ck-${id}"></span><h3>${esc(t.n)}</h3>${t.custom ? '' : t.opt ? '<span class="chip o">Opcional</span>' : '<span class="chip r">Obligatorio</span>'}${t.h ? '<span class="chip h">Herramienta</span>' : ''}<small id="cnt-${id}"></small><span class="arr">›</span></button>
    <div class="tb">
      ${t.e ? `<div class="pane"><span class="tag t-ex">Qué es</span><p>${esc(t.e)}</p></div>` : ''}
      <div class="pane quiz${t.e ? '' : ' full'}"><span class="tag t-q">Ponte a prueba</span><p><b>${esc(t.q || 'Explica este tema con tus propias palabras, como si se lo enseñaras a un amigo.')}</b></p><ul><li>Respóndelo en tus comentarios sin mirar el ejemplo.</li><li>Solo márcalo como dominado si puedes escribir un ejemplo tú solo.</li></ul></div>
      ${t.x ? `<div class="full">${win('ejemplo.' + ({sql: 'sql', bash: 'sh', plaintext: 'txt'}[t.l] || 'py'), t.x.trim(), t.l, `<button data-copyex="${id}">Copiar</button>`)}</div>` : ''}
      ${t.custom || t.opt ? '' : `<div class="pane full qz" id="qz-${id}"></div>`}
      <div class="full"><div class="seg" role="group" aria-label="Estado">${['pend', 'est', 'dom'].map(v => `<button data-st="${id}" data-v="${v}" aria-pressed="false">${LBL[v]}</button>`).join('')}</div><p class="segnote" id="sn-${id}"></p></div>
      <div class="pane full"><span class="tag t-cm">Mis comentarios</span><div class="cmts" id="cm-${id}"></div>
        <textarea class="ta" id="cmi-${id}" placeholder="Lo que entendí, mis dudas, la respuesta a la pregunta…"></textarea>
        <button class="btn" data-cadd="${id}">Comentar</button></div>
      <div class="pane full"><span class="tag t-cd">Mi código</span><div class="codes" id="kd-${id}"></div>
        <div class="kn"><input class="fn" id="kn-${id}" placeholder="nombre_del_archivo.py" aria-label="Nombre del archivo"></div>
        <div class="win"><div class="wbar"><span class="dots"><i></i><i></i><i></i></span><span class="ftab" id="kt-${id}">nuevo.py</span></div>
          <div class="ed"><div class="gut"><div id="kg-${id}">1</div></div><div class="area"><pre aria-hidden="true"><code id="kp-${id}"></code></pre><textarea id="ke-${id}" data-ed="${id}" spellcheck="false" autocapitalize="off" autocomplete="off" placeholder="# Escribe tu código aquí" aria-label="Editor de código"></textarea></div></div></div>
        <div class="row"><button class="btn" data-ksave="${id}">Guardar código</button><button class="btn alt hide" id="kc-${id}" data-kcancel="${id}">Cancelar edición</button></div></div>
      <div class="pane full"><span class="tag t-ln">Videos y links</span>
        <form class="lf" data-lform="${id}"><input id="lt-${id}" placeholder="Título del video" aria-label="Título del link"><input id="lu-${id}" placeholder="Pega el link de YouTube o la página" aria-label="Link" inputmode="url"><button class="btn" type="submit">Guardar</button></form>
        <ul class="ll" id="ll-${id}"></ul></div>
      ${t.custom ? `<button class="tdel full" data-tdel="${t.pid}">Borrar este tema</button>` : ''}
    </div></article>`; }).join('');
  $('stage').innerHTML = tabs + head + `<div class="tops">${body}<button class="add" data-add="${st.id}" style="${vars(st)}">+ Agregar un tema propio</button></div>`;
  fillStage(); restoreDrafts(keep);
}
// fillStage actualiza lo que cambia (estados, comentarios…) sin volver a armar toda la página.
function fillStage() {
  const st = R.find(s => s.id === curStage); if (!st) return;
  const ts = topicsOf(st), open = isOpen(st), locked = !!$('stage').querySelector('.lockbox');
  // Si cambió algo grande (se abrió un nivel, apareció o se borró un tema), armamos todo de nuevo.
  const abiertos = E.desbloqueados.join();
  if ($('stage').dataset.abiertos !== abiertos || open === locked || (open && (ts.some(t => !$('tp-' + t.id)) || document.querySelectorAll('#stage .tp').length !== ts.length))) { buildStage(st); return; }
  const rq = req(st), d = rq.filter(t => stat(t.id) === 'dom').length, p = rq.length ? Math.round(d / rq.length * 100) : 0;
  $('spc').textContent = `${d} de ${rq.length} obligatorios dominados · ${p}%`; $('sbar').style.width = Math.max(p, 2) + '%';
  fillReto(st, open);
  if (!open) return;
  ts.forEach(t => fillTopic(t.id));
}
function fillTopic(id) {
  const x = g(id), s = stat(id), cm = comments(id), ks = x.codigos || [], ls = x.links || [];
  $('ck-' + id).className = 'ck ' + s;
  $('cnt-' + id).textContent = [LBL[s], nTxt(cm.length, 'comentario', 'comentarios'), nTxt(ks.length, 'código', 'códigos'), nTxt(ls.length, 'link', 'links')].filter(Boolean).join(' · ');
  const cd = canDom(id);
  document.querySelectorAll(`[data-st="${CSS.escape(id)}"]`).forEach(b => { b.setAttribute('aria-pressed', String(b.dataset.v === s)); if (b.dataset.v === 'dom') { b.disabled = !cd; b.classList.toggle('lockd', !cd); } });
  $('sn-' + id).textContent = cd ? '' : x.quiz ? 'Para marcarlo como dominado tienes que aprobar el quiz.' : `Para marcarlo como dominado, responde la pregunta de "Ponte a prueba" en tus comentarios (mínimo ${MINC()} caracteres).`;
  if ($('qz-' + id) && !quizRun[id]) fillQuiz(id);
  $('cm-' + id).innerHTML = cm.length ? cm.map(c => `<div class="cm"><p>${esc(c.t)}</p><time>${esc(fmt(c.at))}</time><button class="x" data-crm="${c.id}" aria-label="Borrar comentario">×</button></div>`).join('') : '<p class="empty" style="margin:0">Aún no hay comentarios. Escribe lo que vas entendiendo.</p>';
  $('kd-' + id).innerHTML = ks.map(k => win(k.nombre_archivo || 'codigo.py', k.codigo, langOf(k.nombre_archivo), `<button data-kcopy="${esc(id)}" data-k="${k.id}">Copiar</button><button data-kedit="${esc(id)}" data-k="${k.id}">Editar</button><button data-krm="${k.id}">Borrar</button>`)).join('');
  $('ll-' + id).innerHTML = ls.map(l => { const yt = /youtu\.?be/i.test(l.url), ok = /^https:\/\//i.test(l.url); return `<li><span class="lk${yt ? '' : ' w'}">${yt ? 'Video' : 'Web'}</span>${ok ? `<a href="${esc(l.url)}" target="_blank" rel="noopener">${esc(l.titulo || l.url)}</a>` : `<span>${esc(l.titulo || l.url)}</span>`}<button class="x" data-lrm="${l.id}" aria-label="Quitar link">×</button></li>`; }).join('');
}

/* ---------- quizzes ---------- */
function fillQuiz(id) {
  const el = $('qz-' + id); if (!el) return;
  const q = g(id).quiz;
  if (!q) {
    const ok = canDom(id);
    el.innerHTML = `<span class="tag t-q">Prueba para dominar</span><p>Este tema no tiene quiz: demuestra que lo entiendes respondiendo la pregunta de "Ponte a prueba" en tus comentarios, con tus propias palabras (mínimo ${MINC()} caracteres).</p><p class="qstate ${ok ? 'ok' : ''}">${ok ? '✓ Ya respondiste. Puedes marcarlo como dominado.' : 'Aún no hay una respuesta suficiente en tus comentarios.'}</p>`;
    return;
  }
  if (q.aprobado) {
    el.innerHTML = `<span class="tag t-ok">Quiz aprobado</span><p class="qstate ok">✓ Aprobado el ${esc(fmt(q.aprobado_en))} · ${q.intento_aprobado === 1 ? 'al primer intento' : 'en el intento ' + q.intento_aprobado}</p><button class="btn alt" data-qstart="${esc(id)}" data-p="1">Practicar otra vez</button>`;
    return;
  }
  // El servidor nos dijo cuántos segundos faltaban cuando cargamos; descontamos lo que ha pasado.
  const left = q.espera_seg * 1000 - (Date.now() - cargadoEn);
  if (q.intentos && left > 0) {
    el.innerHTML = `<span class="tag t-q">Quiz para dominar</span><p class="qstate bad">Sacaste ${q.ultimo_puntaje} de ${q.total}. Repasa la explicación, el ejemplo y tus notas, y piensa en qué te equivocaste.</p><p>Podrás intentarlo de nuevo en ${Math.ceil(left / 60000)} min.</p>`;
    return;
  }
  el.innerHTML = `<span class="tag t-q">Quiz para dominar</span><p>${q.total} preguntas. Necesitas <b>${q.total} de ${q.total}</b>. Sin IA, sin buscar y sin mirar el ejemplo: piensa cada respuesta.</p>${q.intentos ? `<p class="qstate">Intentos hasta ahora: ${q.intentos}</p>` : ''}<button class="btn" data-qstart="${esc(id)}">Empezar quiz</button>`;
}
async function startQuiz(id, practice) {
  // El servidor manda las preguntas ya mezcladas y SIN la respuesta correcta.
  const d = await api('GET', `/api/temas/${enc(id)}/${practice ? 'practica' : 'quiz'}`);
  if (!d) { await cargar(); refresh(); return; }
  quizRun[id] = {practice, qs: d.preguntas};
  const el = $('qz-' + id);
  el.innerHTML = `<span class="tag t-q">${practice ? 'Práctica' : 'Quiz para dominar'}</span>${d.preguntas.map((q, i) => `<fieldset class="qq"><legend><b>${i + 1}.</b> ${md(q.pregunta)}</legend>${q.opciones.map((o, j) => `<label class="qo"><input type="radio" name="qr-${esc(id)}-${i}" value="${j}"> <span>${md(o)}</span></label>`).join('')}</fieldset>`).join('')}<div class="row"><button class="btn" data-qsend="${esc(id)}">Enviar respuestas</button><button class="btn alt" data-qcancel="${esc(id)}">Cancelar</button></div>`;
  el.scrollIntoView({block: 'start', behavior: 'smooth'});
}
async function sendQuiz(id) {
  const r = quizRun[id], el = $('qz-' + id); if (!r) return;
  const picks = r.qs.map((q, i) => { const c = el.querySelector(`input[name="qr-${CSS.escape(id)}-${i}"]:checked`); return c ? +c.value : -1; });
  if (picks.includes(-1)) { toast('Responde todas las preguntas'); return; }
  const respuestas = r.qs.map((q, i) => ({n: q.n, opcion: q.opciones[picks[i]]}));
  if (r.practice) {
    const d = await api('POST', `/api/temas/${enc(id)}/practica`, {respuestas});
    if (!d) return;
    // Solo en práctica el servidor devuelve las correctas: las pintamos de verde.
    el.querySelectorAll('fieldset.qq').forEach((f, i) => f.querySelectorAll('label.qo').forEach((l, j) => {
      const ok = r.qs[i].opciones[j] === d.correctas[String(r.qs[i].n)];
      l.classList.toggle('right', ok); l.classList.toggle('wrong', j === picks[i] && !ok);
    }));
    el.querySelector('.row').innerHTML = `<p class="qstate ${d.puntaje === d.total ? 'ok' : 'bad'}">Práctica: ${d.puntaje} de ${d.total}</p><button class="btn alt" data-qcancel="${esc(id)}">Cerrar</button>`;
    return;
  }
  delete quizRun[id];
  const d = await api('POST', `/api/temas/${enc(id)}/quiz`, {respuestas});
  if (d) toast(d.aprobado ? '¡Quiz aprobado! Ya puedes marcarlo como dominado' : `${d.puntaje} de ${d.total}. Repasa y vuelve en 5 minutos`);
  await cargar(); refresh();
}
// Cada 30 s actualizamos la cuenta regresiva de los quizzes en espera.
setInterval(() => { if (view === 'stage') document.querySelectorAll('.qz').forEach(e => { const id = e.id.slice(3); if (!quizRun[id]) fillQuiz(id); }); }, 30000);

/* ---------- reto ---------- */
const RLANG = {s3: 'sql', s8: 'sql', s6: 'plaintext', s10: 'plaintext', s5: 'python'};
function fillReto(st, open) {
  const box = $('retobox'); if (!box) return;
  const r = reto(st.id), miss = req(st).filter(t => stat(t.id) !== 'dom').length;
  const state = !open ? 'lock' : r.entregado ? 'done:' + r.fecha : miss ? 'wait:' + miss : 'ready';
  if (box.dataset.state === state) return; box.dataset.state = state;
  if (state === 'lock') { box.innerHTML = '<p class="rnote">Se activa cuando desbloquees este nivel.</p>'; return; }
  if (r.entregado) { box.innerHTML = `<p class="qstate ok">✓ Entregado el ${esc(fmt(r.fecha))}</p>${r.texto ? win('mi_reto.' + ({sql: 'sql', plaintext: 'txt'}[RLANG[st.id]] || 'py'), r.texto, RLANG[st.id] || 'python', '') : ''}<button class="btn alt" data-rundo="${st.id}">Retirar entrega</button>`; return; }
  if (miss) { box.innerHTML = `<p class="rnote">El reto se activa cuando domines todos los temas obligatorios de este nivel. Te faltan <b>${miss}</b>.</p>`; return; }
  box.innerHTML = `<p class="rnote">Pega aquí tu solución: tu código o tu explicación (mínimo ${MINR()} caracteres). Hazlo tú, sin IA.</p><textarea class="ta mono" id="rsub-${st.id}" placeholder="# Mi solución"></textarea><button class="btn" data-rsend="${st.id}">Entregar reto</button>`;
}

/* ---------- editor de código ---------- */
function syncEd(id) {
  const ta = $('ke-' + id); if (!ta) return; const v = ta.value;
  $('kp-' + id).innerHTML = hl(v + '\n ', langOf($('kn-' + id).value));
  $('kg-' + id).textContent = lines(v);
  $('kt-' + id).textContent = $('kn-' + id).value.trim() || 'nuevo.py';
}
function clearEd(id) { const ta = $('ke-' + id); if (!ta) return; ta.value = ''; delete ta.dataset.editing; $('kn-' + id).value = ''; $('kc-' + id).classList.add('hide'); syncEd(id); }

/* ---------- MIS ESTADÍSTICAS ---------- */
async function showStats() {
  view = 'stats'; curStage = null; mostrar('stats'); scrollTo(0, 0);
  const box = $('stats');
  box.innerHTML = '<p class="empty">Cargando tus estadísticas…</p>';
  const d = await api('GET', '/api/estadisticas'); if (!d) return;
  const p = d.primer_intento, sem = d.dominados_por_semana, max = Math.max(1, ...sem.map(w => w.temas_dominados));
  const semana = s => 'Semana del ' + new Date(s + 'T00:00').toLocaleDateString('es-CO', {day: 'numeric', month: 'short'});
  box.innerHTML = `<div class="sthead"><h2>Mis estadísticas</h2><button class="btn" data-go="">← Volver al inicio</button></div>
    <div class="cards">
      <div class="ic"><span class="lb">Quizzes aprobados</span><span class="big">${d.quizzes_aprobados}</span><small>de 52 quizzes en la ruta</small></div>
      <div class="ic"><span class="lb">Aprobados al primer intento</span><span class="big">${p.porcentaje == null ? '—' : p.porcentaje + '%'}</span><small>${p.aprobados_al_primero} de ${p.quizzes_intentados} quizzes que has intentado</small></div>
      <div class="ic"><span class="lb">Intentos en total</span><span class="big">${d.total_intentos}</span><small>cada intento queda guardado</small></div>
    </div>
    <div class="weeks"><h3>Temas dominados por semana</h3>${sem.length ? sem.map(w => `<div class="wk"><span>${esc(semana(w.semana_desde))}</span><div class="bar"><i style="width:${w.temas_dominados / max * 100}%"></i></div><b>${w.temas_dominados}</b></div>`).join('') : '<p class="empty" style="margin:0">Todavía no has dominado temas. ¡El primero cuenta!</p>'}</div>
    <details class="sqlbox"><summary>Ver la consulta SQL del primer intento</summary>${win('primer_intento.sql', d.consultas.primer_intento, 'sql', '')}</details>
    <details class="sqlbox"><summary>Ver la consulta SQL por semana</summary>${win('por_semana.sql', d.consultas.por_semana, 'sql', '')}</details>`;
}

/* ---------- utilidades ---------- */
function refresh() { if (view === 'home') renderHome(); else if (view === 'stage') fillStage(); }
function mostrar(cual) { ['home', 'stage', 'stats'].forEach(s => $(s).classList.toggle('hide', s !== cual)); }
let tt; function toast(m) { $('toast').textContent = m; $('toast').classList.add('on'); clearTimeout(tt); tt = setTimeout(() => $('toast').classList.remove('on'), 2200); }
function copy(t) { try { navigator.clipboard.writeText(t).then(() => toast('Copiado'), () => toast('No se pudo copiar')); } catch (e) { toast('No se pudo copiar'); } }

/* ---------- borradores: lo que estás escribiendo no se pierde al redibujar ---------- */
function collectDrafts() { const d = {}; document.querySelectorAll('#stage textarea,#stage input[id]').forEach(e => { if (e.value) d[e.id] = e.value; }); document.querySelectorAll('[data-editing]').forEach(e => { d['@' + e.id] = e.dataset.editing; }); return d; }
function restoreDrafts(d) { if (!d) return; for (const k in d) { if (k[0] === '@') { const e = $(k.slice(1)); if (e) { e.dataset.editing = d[k]; const c = $('kc-' + e.dataset.ed); if (c) c.classList.remove('hide'); } continue; } const e = $(k); if (e && !e.value) e.value = d[k]; } document.querySelectorAll('[data-ed]').forEach(t => syncEd(t.dataset.ed)); }

/* ---------- navegación con #: #s1 = nivel, #s1-var = tema, #estadisticas ---------- */
function go(h) { if (location.hash.slice(1) === h) route(); else location.hash = h; }
function route() {
  const h = decodeURIComponent(location.hash.slice(1));
  if (!h) { view = 'home'; curStage = null; mostrar('home'); renderHome(); return; }
  if (h === 'estadisticas') { showStats(); return; }
  const st = stageOf(h); if (!st) { go(''); return; }
  showStage(st.id, h === st.id ? null : h);
}
addEventListener('hashchange', route);

/* ---------- clics ---------- */
document.addEventListener('click', e => {
  const t = e.target.closest('button'); if (!t) return; const D = t.dataset;
  if ('go' in D) { go(D.go); return; }
  if (D.tog) { const el = $('tp-' + D.tog), on = !el.classList.contains('on'); el.classList.toggle('on', on); t.setAttribute('aria-expanded', on); on ? openSet.add(D.tog) : openSet.delete(D.tog); return; }
  if (D.st) { if (D.v === 'dom' && !canDom(D.st)) return; cambiar('POST', `/api/temas/${enc(D.st)}/estado`, {estado: D.v}, D.v === 'dom' ? '¡Tema dominado!' : null); return; }
  if (D.qstart) { startQuiz(D.qstart, !!D.p); return; }
  if (D.qsend) { sendQuiz(D.qsend); return; }
  if (D.qcancel) { delete quizRun[D.qcancel]; fillQuiz(D.qcancel); return; }
  if (D.rsend) {
    const v = $('rsub-' + D.rsend).value.trim();
    if (v.length < MINR()) { toast(`Tu entrega necesita al menos ${MINR()} caracteres`); return; }
    cambiar('POST', `/api/niveles/${enc(D.rsend)}/reto`, {texto: v}, '¡Reto entregado!'); return;
  }
  if (D.rundo) { cambiar('DELETE', `/api/niveles/${enc(D.rundo)}/reto`); return; }
  if (D.cadd) {
    const ta = $('cmi-' + D.cadd), v = ta.value.trim(); if (!v) return;
    cambiar('POST', `/api/temas/${enc(D.cadd)}/comentarios`, {texto: v}).then(r => { if (r) ta.value = ''; }); return;
  }
  if (D.crm) { cambiar('DELETE', `/api/comentarios/${D.crm}`); return; }
  if (D.copyex) { const tp = topicObj(D.copyex); if (tp && tp.x) copy(tp.x.trim()); return; }
  if (D.kcopy) { const k = (g(D.kcopy).codigos || []).find(k => String(k.id) === D.k); if (k) copy(k.codigo); return; }
  if (D.krm) { cambiar('DELETE', `/api/codigos/${D.krm}`); return; }
  if (D.kedit) {
    const k = (g(D.kedit).codigos || []).find(k => String(k.id) === D.k); if (!k) return;
    const ta = $('ke-' + D.kedit); ta.value = k.codigo; ta.dataset.editing = k.id; $('kn-' + D.kedit).value = k.nombre_archivo || '';
    $('kc-' + D.kedit).classList.remove('hide'); syncEd(D.kedit); ta.focus(); ta.scrollIntoView({block: 'center'}); return;
  }
  if (D.kcancel) { clearEd(D.kcancel); return; }
  if (D.ksave) {
    const id = D.ksave, ta = $('ke-' + id), codigo = ta.value.replace(/\s+$/, '');
    if (!codigo.trim()) { toast('Escribe algo de código primero'); return; }
    const nombre = $('kn-' + id).value.trim() || 'codigo.py', ed = ta.dataset.editing;
    const p = ed ? cambiar('PUT', `/api/codigos/${ed}`, {nombre, codigo}, 'Código actualizado')
                 : cambiar('POST', `/api/temas/${enc(id)}/codigos`, {nombre, codigo}, 'Código guardado');
    p.then(r => { if (r) clearEd(id); }); return;
  }
  if (D.lrm) { cambiar('DELETE', `/api/links/${D.lrm}`); return; }
  if (D.add) { addStage = D.add; $('aftitle').textContent = 'Nuevo tema en ' + R.find(s => s.id === addStage).name; $('an').value = ''; $('addf').classList.remove('hide'); $('an').focus(); return; }
  if (D.tdel) { if (!confirm('¿Borrar este tema y todo lo que guardaste en él?')) return; openSet.delete('p' + D.tdel); cambiar('DELETE', `/api/temas-propios/${D.tdel}`, null, 'Tema borrado'); return; }
});

/* ---------- formularios y teclado ---------- */
document.addEventListener('submit', e => {
  const f = e.target.closest('[data-lform]'); if (!f) return; e.preventDefault();
  const id = f.dataset.lform, url = $('lu-' + id).value.trim(); if (!url) return;
  cambiar('POST', `/api/temas/${enc(id)}/links`, {titulo: $('lt-' + id).value.trim(), url}).then(r => { if (r) { $('lt-' + id).value = ''; $('lu-' + id).value = ''; } });
});
document.addEventListener('input', e => { const t = e.target; if (t.dataset.ed) syncEd(t.dataset.ed); else if (t.id && t.id.startsWith('kn-')) syncEd(t.id.slice(3)); });
// Mantiene alineados el texto coloreado y los números de línea cuando haces scroll en el editor.
document.addEventListener('scroll', e => { const t = e.target; if (t.dataset && t.dataset.ed) { const id = t.dataset.ed; const p = $('kp-' + id).parentElement; p.scrollTop = t.scrollTop; p.scrollLeft = t.scrollLeft; $('kg-' + id).style.transform = `translateY(${-t.scrollTop}px)`; } }, true);
document.addEventListener('keydown', e => {
  const t = e.target;
  // Tab = 4 espacios, como en VS Code.
  if (t.dataset && t.dataset.ed && e.key === 'Tab' && !e.shiftKey) { e.preventDefault(); t.setRangeText('    ', t.selectionStart, t.selectionEnd, 'end'); syncEd(t.dataset.ed); return; }
  // Enter = misma sangría que la línea anterior, y 4 espacios más si la línea termina en ":".
  if (t.dataset && t.dataset.ed && e.key === 'Enter') { const before = t.value.slice(0, t.selectionStart), line = before.split('\n').pop(), ind = (line.match(/^\s*/) || [''])[0] + (/:\s*$/.test(line) ? '    ' : ''); e.preventDefault(); t.setRangeText('\n' + ind, t.selectionStart, t.selectionEnd, 'end'); syncEd(t.dataset.ed); return; }
  if (e.key === 'Escape' && !$('addf').classList.contains('hide')) $('addf').classList.add('hide');
});
$('q').addEventListener('input', renderHome);
$('af').addEventListener('submit', async e => {
  e.preventDefault(); const n = $('an').value.trim(); if (!n) return;
  const d = await api('POST', '/api/temas-propios', {nivel_id: addStage, nombre: n});
  $('addf').classList.add('hide'); if (!d) return;
  await cargar(); openSet.add(d.id); go(d.id);
});
$('acancel').onclick = () => $('addf').classList.add('hide');

/* ---------- arranque ---------- */
const now = new Date();
$('today').textContent = now.toLocaleDateString('es-CO', {weekday: 'long', day: 'numeric', month: 'long'});
$('moti').textContent = MOT[(now.getDate() + now.getMonth()) % MOT.length];
cargar().then(ok => {
  $('msg').textContent = ok ? 'Todo se guarda en tu computador (estudio.db).' : 'No pude cargar tu cuaderno. Cierra y vuelve a abrir la app.';
  route();
});
})();
