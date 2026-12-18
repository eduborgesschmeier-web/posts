// Renderiza linkedin/html/carrossel.html em PNG (1080x1350, 2x) e PDF. Molde: posts/imagens/render.js
// Uso (na pasta do projeto): node scripts/render.js
const { chromium } = require('playwright');
const fs = require('fs'), path = require('path');
(async () => {
  const raiz = path.resolve(__dirname, '..'), out = path.join(raiz, 'linkedin');
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1080, height: 1350 }, deviceScaleFactor: 2 });
  await p.goto('file://' + path.join(out, 'html', 'carrossel.html'));
  await p.evaluate(() => document.fonts.ready); await p.waitForTimeout(400);
  const els = await p.$$('.slide');
  for (let i = 0; i < els.length; i++) await els[i].screenshot({ path: path.join(out, `carrossel-${String(i + 1).padStart(2, '0')}.png`) });
  await p.pdf({ path: path.join(out, 'carrossel.pdf'), width: '1080px', height: '1350px', printBackground: true });
  // conferência: nenhum texto pode transbordar a página
  const transb = await p.evaluate(() => [...document.querySelectorAll('.slide')].map((s, i) => [i + 1, s.scrollHeight > s.clientHeight || s.scrollWidth > s.clientWidth]).filter(x => x[1]).map(x => x[0]));
  console.log(`${els.length} páginas; transbordando: ${transb.length ? transb.join(',') : 'nenhuma'}`);
  await b.close();
})();
