const { chromium } = require('playwright');
const assert = require('assert');
(async () => {
  const b = await chromium.launch();
  const page = await b.newPage({ viewport: { width: 390, height: 844 } });
  const errs = []; page.on('pageerror', e => errs.push(e.message)); page.on('console', m => { if (m.type() === 'error' && !/fonts|Failed to load resource/.test(m.text())) errs.push(m.text()); });
  await page.route(/fonts\.(googleapis|gstatic)/, r => r.abort());
  await page.goto('file://' + require('path').join(__dirname, '..', 'index.html') + '');
  // todas as chaves existem nas 3 línguas
  const faltas = await page.evaluate(() => { const ks = [...document.querySelectorAll('[data-i]')].map(e => e.dataset.i); return ks; });
  for (const l of ['pt', 'es', 'zh']) {
    await page.click(`[data-lang="${l}"]`);
    const vazio = await page.evaluate(() => [...document.querySelectorAll('#termometro [data-i]')].filter(e => !e.textContent.trim()).map(e => e.dataset.i));
    assert.deepEqual(vazio, [], l + ' vazio: ' + vazio);
  }
  // site enxuto: ordem das seções, nenhuma chave faltando nas 3 línguas, e bem mais curto
  const ordem = await page.evaluate(() => [...document.querySelectorAll('main#inicio, section[id]')].map(e => e.id));
  assert.deepEqual(ordem, ['inicio', 'termometro', 'como', 'comecar']);
  const faltam = await page.evaluate(() => { const ks = [...new Set([...document.querySelectorAll('[data-i]')].map(e => e.dataset.i))]; return ['pt', 'es', 'zh'].flatMap(l => ks.filter(k => !(k in window.__T[l])).map(k => l + ':' + k)); });
  assert.deepEqual(faltam, []);
  const telas = await page.evaluate(() => document.body.scrollHeight / 844);
  assert.ok(telas < 9.5, 'site ainda longo demais: ' + telas.toFixed(1) + ' telas');
  assert.equal(await page.getAttribute('#inicio .botoes a.botao', 'href'), '#termometro');
  await page.click('[data-lang="pt"]');
  assert.equal((await page.textContent('#termometro h2')).trim(), 'Seu negócio aguenta? Faça o teste em 1 minuto.');
  assert.match(await page.textContent('#ter-res'), /Responda as 3 perguntas/);
  // 20 mil/mês, metade fiado, 2-3 de 10 atrasam, 1 hábito marcado
  await page.click('#termometro [data-q="venda"] [data-v="20000"]');
  await page.click('#termometro [data-q="fiado"] [data-v="0.4"]');
  await page.click('#termometro [data-q="atraso"] [data-v="0.25"]');
  await page.check('#termometro [data-h="recibo"]');
  const r = await page.evaluate(() => window.__termometro());
  // 20000 × 0,4 × 0,25 = 2000/mês; 24000/ano; pontos 1×20 + 14 = 34 → perigo
  assert.deepEqual([r.mes, r.ano, r.pts, r.nivel], [2000, 24000, 34, 'out']);
  const t = (await page.textContent('#ter-res')).replace(/ /g, ' ');
  assert.ok(t.includes('R$ 2.000') && t.includes('R$ 24.000') && t.includes('Negócio em perigo'), t);
  assert.ok(!/recibo assinado/i.test(t), 'não deve oferecer o que já faz: ' + t);
  assert.ok(/Avisa todo dia de manhã/.test(t), t);
  // troca de língua refaz o resultado
  await page.click('[data-lang="zh"]');
  assert.match(await page.textContent('#ter-res'), /生意很危险/);
  await page.click('[data-lang="pt"]');
  await page.locator('#termometro').scrollIntoViewIfNeeded();
  await page.screenshot({ path: '/tmp/site_ter.png', fullPage: false });
  await page.locator('#ter-res').scrollIntoViewIfNeeded();
  await page.screenshot({ path: '/tmp/site_ter2.png' });
  const big = await b.newPage({ viewport: { width: 1280, height: 900 } });
  await big.route(/fonts\.(googleapis|gstatic)/, r => r.abort());
  await big.goto('file://' + require('path').join(__dirname, '..', 'index.html') + '');
  for (const [q, v] of [['venda', '55000'], ['fiado', '0.65'], ['atraso', '0.45']]) await big.click(`#termometro [data-q="${q}"] [data-v="${v}"]`);
  await big.locator('#termometro').scrollIntoViewIfNeeded();
  await big.screenshot({ path: '/tmp/site_ter_pc.png' });
  assert.deepEqual(errs, []);
  console.log('ok site');
  await b.close();
})().catch(e => { console.error(e.message); process.exit(1); });
