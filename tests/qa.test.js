// QA do site (mesmo método do app e do Kitnô): 360 e 390 px, claro e escuro, pt/es/zh, sem vazar, sem erro, axe sem falha séria.
const { chromium } = require('playwright');
const AXE = require('fs').readFileSync(require.resolve('axe-core/axe.min.js', { paths: [...(process.env.NODE_PATH || '').split(':'), '/tmp/gs/node_modules'].filter(Boolean) }), 'utf8');
(async () => { const b = await chromium.launch(); const out = [];
  for (const pg of ['index.html', 'manual/index.html', 'privacidade/index.html', 'termos/index.html', '404.html', 'blog/index.html', 'blog/nota-fiscal-mei-2027/index.html', 'blog/teto-do-mei-110-mil-2027/index.html', 'blog/passou-limite-mei-2026-o-que-fazer-janeiro/index.html', 'blog/incendio-predio-25-de-marco-dezembro-2026/index.html', 'blog/fiado-simples-nacional-imposto-dezembro-2026/index.html']) for (const tema of ['light', 'dark']) for (const w of [360, 390]) {
    const p = await b.newPage({ viewport: { width: w, height: 800 }, colorScheme: tema, bypassCSP: true }); const errs = [];
    p.on('pageerror', e => errs.push(e.message)); p.on('console', m => { if (m.type() === 'error' && !/ERR_FAILED/.test(m.text()) && !(pg === '404.html' && /ERR_FILE_NOT_FOUND/.test(m.text()))) errs.push(m.text()); });
    await p.route(/fonts\.(googleapis|gstatic)/, r => r.abort());
    await p.route(/cdn\.jsdelivr\.net\/npm\/gsap/, r => r.fulfill({ path: require.resolve('gsap/dist/gsap.min.js', { paths: [...(process.env.NODE_PATH || '').split(':'), '/tmp/gs/node_modules'].filter(Boolean) }), contentType: 'text/javascript' }));
    await p.goto('file://' + require('path').join(__dirname, '..', pg)); await p.waitForTimeout(800);
    for (const l of pg === 'index.html' ? ['pt', 'es', 'zh'] : ['']) {
      if (l) await p.evaluate(l => { const b = document.querySelector(`[data-lang="${l}"]`); b && b.click(); }, l);
      await p.addScriptTag({ content: AXE });
      const over = await p.evaluate(() => document.documentElement.scrollWidth - innerWidth);
      const v = await p.evaluate(async () => (await axe.run(document, { preload: false })).violations.filter(v => ['serious', 'critical'].includes(v.impact)).map(v => `${v.id}×${v.nodes.length} ${v.nodes[0].target[0]} ${JSON.stringify(v.nodes[0].any[0]?.data || '').slice(0, 90)}`));
      if (over > 1 || v.length) out.push(`${pg} ${tema} ${w} ${l}: ${over > 1 ? 'vaza ' + over : ''} ${v.join(' | ')}`);
    }
    if (errs.length) out.push(`${pg} ${tema} ${w} console: ${errs.slice(0, 3)}`);
    await p.close(); }
  console.log(out.length ? out.join('\n') : 'ok qa'); await b.close(); if (out.length) process.exit(1); })();
