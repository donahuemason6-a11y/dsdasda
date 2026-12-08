const { chromium } = require('playwright');
(async () => {
  const browser = await chromium.launch();
  const page = await browser.newPage({ viewport: { width: 1200, height: 900 } });
  const errors = [];
  page.on('pageerror', e => errors.push('PAGEERROR ' + e.message));
  page.on('console', m => { if (m.type() === 'error') errors.push('CONSOLE ' + m.text()); });
  // mock window.claude BEFORE scripts run: a fake sample that grades by keyword
  await page.addInitScript(() => {
    window.__mockMode = 'ok';
    window.claude = { use: (name) => Promise.resolve(name === 'sample' ? Object.freeze({
      json: async (prompt, opts) => {
        window.__lastPrompt = prompt; window.__lastOpts = opts;
        if (window.__mockMode === 'not_granted') { const e = new Error('no'); e.code = 'not_granted'; throw e; }
        if (window.__mockMode === 'rate') { const e = new Error('busy'); e.code = 'rate_limited'; throw e; }
        const ans = prompt.split('STUDENT ANSWER:')[1] || '';
        if (/p > 0.30/.test(ans)) return { verdict: 'correct', missing: [], feedback: 'Nice.' };
        if (/p < 0.30/.test(ans)) return { verdict: 'incorrect', missing: ['direction of H1'], feedback: 'Higher means >.' };
        return { verdict: 'partial', missing: ['type of test'], feedback: 'Say right-tailed z-test.' };
      }
    }) : null) };
  });
  await page.goto('file:///tmp/claude-0/s/622945319682/scratchpad/final/study_hub.html');
  await page.click('button[data-tab="final"]');
  await page.waitForSelector('#view-final:not([hidden])');
  const nQ = await page.$$eval('#final-root .q', q => q.length).catch(() => -1);
  const nParts = await page.$$eval('#final-root .part', p => p.length).catch(() => -1);
  const nTA = await page.$$eval('#final-root textarea.ta', p => p.length);
  const timer = await page.$eval('#final-root [id^=tmv-]', e => e.textContent);
  const startBtn = await page.$eval('#final-root [data-act=start]', e => e.textContent);
  console.log('questions', nQ, 'parts', nParts, 'textareas', nTA, 'timer', timer, '|', startBtn);

  // numeric: Q1(a) 0.2810 correct, then wrong
  const inputs = await page.$$('#final-root input.inp');
  console.log('numeric inputs', inputs.length);
  async function tryNum(idx, val) {
    const inp = (await page.$$('#final-root input.inp'))[idx];
    await inp.fill(String(val));
    const pd = await inp.evaluateHandle(e => e.closest('.part'));
    const btn = await pd.$('[data-act=check]');
    await btn.click();
    const fb = await pd.$eval('[id^=fb-]', e => e.className + ' :: ' + e.textContent.slice(0, 80));
    return fb;
  }
  console.log('Q1a 0.2810 →', await tryNum(0, '0.2810'));
  console.log('Q1a 0.281 →', await tryNum(0, '0.281'));
  console.log('Q1a 0.7190 →', await tryNum(0, '0.7190'));
  console.log('Q1c 0.0099 →', await tryNum(1, '0.0099'));
  console.log('Q2a 0.0384 →', await tryNum(2, '0.0384'));
  console.log('Q3a 0.3250 →', await tryNum(3, '0.325'));
  // Q3c two bounds
  console.log('Q3c lower 0.2989 →', await tryNum(4, '0.2989'));
  await (await page.$$('#final-root input.inp'))[5].fill('0.3511');
  {
    const inp = (await page.$$('#final-root input.inp'))[5];
    const pd = await inp.evaluateHandle(e => e.closest('.part'));
    await (await pd.$('[data-act=check]')).click();
    console.log('Q3c both →', await pd.$eval('[id^=fb-]', e => e.className + ' :: ' + e.textContent.slice(0, 80)));
  }
  console.log('Q3e 1349 →', await tryNum(6, '1349'));
  console.log('Q3e 1348 →', await tryNum(6, '1348'));
  // Q4b
  await (await page.$$('#final-root input.inp'))[7].fill('24.15');
  console.log('Q4b →', await tryNum(8, '30.65'));
  console.log('Q5c 2.34 →', await tryNum(9, '2.34'));
  console.log('Q5c 2.35 →', await tryNum(9, '2.35'));
  console.log('Q6c -2.00 →', await tryNum(10, '-2.00'));
  console.log('Q6c −2 (typographic) →', await tryNum(10, '−2'));
  await (await page.$$('#final-root input.inp'))[11].fill('0.0430');
  console.log('Q7b →', await tryNum(12, '0.1370'));
  console.log('Q8b 1.86 →', await tryNum(13, '1.86'));
  console.log('Q9a 2.5 →', await tryNum(14, '2.5'));
  await (await page.$$('#final-root input.inp'))[15].fill('0.21');
  console.log('Q9b →', await tryNum(16, '4.79'));
  // choices
  const choiceBtns = await page.$$('#final-root [data-act=choose]');
  console.log('choice buttons', choiceBtns.length);
  await choiceBtns[0].click(); // Q5 Reject
  console.log('Q5d Reject →', await choiceBtns[0].evaluate(b => { const pd = b.closest('.part'); return pd.querySelector('[id^=fb-]').className + ' :: ' + pd.querySelector('[id^=fb-]').textContent.slice(0, 60); }));
  await choiceBtns[4].click(); // Q8 Reject (wrong)
  console.log('Q8c Reject (wrong) →', await choiceBtns[4].evaluate(b => { const pd = b.closest('.part'); return pd.querySelector('[id^=fb-]').className + ' :: ' + pd.querySelector('[id^=fb-]').textContent.slice(0, 60); }));

  // AI check on Q5(a)
  const tas = await page.$$('#final-root textarea.ta');
  async function aiTry(idx, text, mode) {
    await page.evaluate(m => { window.__mockMode = m; }, mode || 'ok');
    const ta = (await page.$$('#final-root textarea.ta'))[idx];
    await ta.fill(text);
    const pd = await ta.evaluateHandle(e => e.closest('.part'));
    await (await pd.$('[data-act=ai]')).click();
    await page.waitForFunction(el => { const o = el.querySelector('.aifb'); return o && o.textContent && !/Thinking/.test(o.textContent); }, pd, { timeout: 5000 });
    return await pd.evaluate(el => { const o = el.querySelector('.aifb'); const a = el.querySelector('.ans'); return o.className + ' :: ' + o.textContent.slice(0, 90) + ' | model shown=' + !a.hidden + ' | selfbtns=' + !!el.querySelector('[data-act=okai]'); });
  }
  // find Q5(a) textarea index: count textareas before Q5. Q1b, Q2b, Q3b, Q3d, Q4a, Q4c = 6 → index 6 is Q5a
  console.log('Q5a correct →', await aiTry(6, 'H0: p = 0.30, H1: p > 0.30, right-tailed z test', 'ok'));
  console.log('Q5a partial →', await aiTry(6, 'H0: p = 0.30, H1: p ≠ 0.30', 'ok'));
  console.log('Q5a incorrect →', await aiTry(6, 'H0: p = 0.30, H1: p < 0.30', 'ok'));
  console.log('Q5a rate →', await aiTry(6, 'H0: p = 0.30, H1: p > 0.30', 'rate'));
  console.log('Q5a not_granted →', await aiTry(6, 'H0: p = 0.30, H1: p > 0.30', 'not_granted'));
  // after not_granted, SAMPLE is null → next click shows model + self-mark
  console.log('Q5a after revoke →', await aiTry(7, 'random sample; np0(1-p0)=52.5', 'ok'));
  const prompt = await page.evaluate(() => window.__lastPrompt);
  console.log('prompt length', prompt.length, '| has rubric:', /RUBRIC/.test(prompt), '| has model:', /MODEL ANSWER/.test(prompt), '| opts:', JSON.stringify(await page.evaluate(() => ({ tier: window.__lastOpts.modelTier, cache: window.__lastOpts.cache, sig: !!window.__lastOpts.signal }))));
  // score line
  const score = await page.$eval('#final-root .scoreline, #final-root [id^=score-]', e => e.textContent).catch(() => '(no scoreline selector)');
  console.log('score:', score);
  // empty-answer guard
  // reload: state persists?
  await page.reload(); await page.click('button[data-tab="final"]');
  const persisted = await page.$$eval('#final-root .fb.ok, #final-root .aifb.ok', e => e.length);
  console.log('persisted ok marks after reload:', persisted);
  await page.screenshot({ path: 'final_tab.png', fullPage: false });
  console.log('errors:', errors.length ? errors : 'none');
  await browser.close();
})().catch(e => { console.error('FAILED', e); process.exit(1); });
