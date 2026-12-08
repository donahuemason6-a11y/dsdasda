import re
HY = '''B.append('<div class="hy"><b>HOW TO WRITE H₀ AND H₁ — they are NOT the same every time.</b> ① Parameter from the wording: percent / proportion → p; mean / average / amount → μ; two groups\\' means → μ₁, μ₂ (or μA, μB); two groups\\' percents → p₁, p₂; the same subjects twice (before/after) → μd. ② H₀ ALWAYS has "=" and the number the problem states or claims (p₀, μ₀); with two groups the "no difference" value: μ₁ = μ₂, p₁ = p₂, μd = 0. ③ H₁ takes its sign from the KEY WORD of the claim / question: more · higher · increased · exceeds · longer · above → &gt; (right tail) · less · lower · decreased · reduced · shorter · fewer · below → &lt; (left tail) · different · changed · differs · not equal · "should be … / recalibrate?" → ≠ (two tails). ④ Two groups: group 1 = the group written first in the subtraction (else the row listed first); the key word describes group 1 ("A shorter than B" → μA &lt; μB). ⑤ The tail then fixes the rest: one tail → zα / tα and P = one tail area; two tails → zα/2 / tα/2 and P = 2 × tail area.</div>')
B.append('<table class="num hy2"><tr><th class="l">The question says…</th><th>param.</th><th>H₀ (always =)</th><th>H₁ (key word)</th><th>tail</th></tr>'
 '<tr><td class="l">"42% claimed; believes the rate is LOWER"</td><td>p</td><td>p = 0.42</td><td>p &lt; 0.42</td><td>left</td></tr>'
 '<tr><td class="l">"mean is 2.0 cups; adults drink MORE"</td><td>μ</td><td>μ = 2.0</td><td>μ &gt; 2.0</td><td>right</td></tr>'
 '<tr><td class="l">"bars should average 20.1 g; recalibrate?"</td><td>μ</td><td>μ = 20.1</td><td>μ ≠ 20.1</td><td>two</td></tr>'
 '<tr><td class="l">"programs A and B have DIFFERENT mean times"</td><td>μA, μB</td><td>μA = μB</td><td>μA ≠ μB</td><td>two</td></tr>'
 '<tr><td class="l">"Program A is SHORTER than Program B"</td><td>μA, μB</td><td>μA = μB</td><td>μA &lt; μB</td><td>left</td></tr>'
 '<tr><td class="l">"support INCREASED 2021 → 2025; p₂₀₂₅ − p₂₀₂₁"</td><td>p₁, p₂</td><td>p₁ = p₂</td><td>p₁ &gt; p₂</td><td>right</td></tr>'
 '<tr><td class="l">"drug REDUCES weight; d = before − after"</td><td>μd</td><td>μd = 0</td><td>μd &gt; 0</td><td>right</td></tr></table>')
'''
TAB = '''def dtab(rows):
    h = '<table class="num dt"><tr><th class="l">Group</th><th>n</th><th>x̄</th><th>s</th></tr>'
    for r in rows: h += '<tr><td class="l">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % r
    return h + '</table>'
def qrow(text, tab): return '<div class="qrow"><div class="qb"><span class="q">%s</span></div>%s</div>' % (text, tab)
'''
NEWD = '''B.append(part("(d)", "Suppose instead the interval does NOT contain 0: \\"2025: 525 of 700 support; 2021: 420 of 600. 90% CI for p₂₀₂₅ − p₂₀₂₁ (zα/2 = 1.645); interpret.\\"", wd("no 0 inside → the difference IS significant; the SIGN gives the direction: all positive → group 1 (2025) is HIGHER, all negative → group 1 is LOWER") + D(r"\\hat p_{2025}=\\frac{525}{700}=0.7500\\qquad \\hat p_{2021}=\\frac{420}{600}=0.7000\\qquad \\hat p_1-\\hat p_2=0.0500") + D(r"SE=\\sqrt{\\frac{0.75(0.25)}{700}+\\frac{0.70(0.30)}{600}}=0.0249\\qquad E=1.645(0.0249)=0.0410") + last(r"0.0500\\pm 0.0410\\ \\Rightarrow\\ (0.0090,\\ 0.0910)", "(0.0090, 0.0910)") + say("We are 90% confident that the difference in the proportion of adults supporting remote work (2025 minus 2021) is between 0.0090 and 0.0910. Because the interval does not contain 0 and lies entirely above 0, there is a significant difference: the proportion supporting remote work is higher in 2025 than in 2021. [Entirely below 0, e.g. (−0.0910, −0.0090): \\"…does not contain 0 and lies entirely below 0, so there is a significant difference: the proportion is LOWER in 2025 than in 2021.\\"]")))
'''
def sub1(s, old, new, tag):
    assert s.count(old) == 1, (tag, s.count(old))
    return s.replace(old, new)
for fn in ["content_v2.py", "build_final_sheet.py"]:
    s = open(fn).read()
    # helpers after B = []
    s = sub1(s, "B = []\n", "B = []\n" + TAB, "B=[]")
    # HT box: drop duplicated words line, add H0/H1 box + table before the figures
    s = sub1(s, ' <b>Words → H₁:</b> more / higher / increased / exceeds / longer → &gt; · less / lower / decreased / reduced / shorter → &lt; · different / changed / not equal → ≠. Percent / proportion → p (z-test); mean / average / amount → μ (t-test); the claimed number is p₀ or μ₀.', '', "words")
    s = sub1(s, "B.append('<div class=\"rrs\">' + rr_fig(\"left\"", HY + "B.append('<div class=\"rrs\">' + rr_fig(\"left\"", "rrs")
    # Q8 / Q9 exam-style tables
    s = sub1(s, '''B.append(quote('"Program A: n = 16, x̄ = 28.4, s = 5.6; Program B: n = 14, x̄ = 33.1, s = 6.2. DIFFERENT mean recovery times? α = 0.05. (a) hypotheses (b) t (c) decision, df ≈ 26, tα/2 = 2.06 (d) conclusion."'))''',
        '''B.append(qrow('"Two physical therapy programs after knee surgery; recovery time in days. Independent samples, normality OK. At α = 0.05, test the claim that the two programs have DIFFERENT mean recovery times. (a) hypotheses (b) t (c) decision, df ≈ 26, tα/2 = 2.06 (d) conclusion."', dtab([("Program A", 16, 28.4, 5.6), ("Program B", 14, 33.1, 6.2)])))''', "q8quote")
    s = sub1(s, '''B.append('<div class="spot"><b>SPOT IT:</b> TWO independent groups, each with n, x̄, s, and the words "test" / "claim" / "differ".</div>')''',
        '''B.append('<div class="spot"><b>SPOT IT:</b> TWO independent groups in a TABLE (one row per group; columns n = size, x̄ = mean, s = SD) + "test / claim / different" → two-sample t-test. Group 1 = the row listed first (A) unless the question writes μB − μA.</div>')''', "q8spot")
    s = sub1(s, '''B.append(quote('"Diet A: n = 35, x̄ = 18.6, s = 7.4; Diet B: n = 30, x̄ = 13.2, s = 6.8. 95% CI for μ₁ − μ₂, df ≈ 63, tα/2 = 2.00. (a) point estimate (b) interval (c) interpret."'))''',
        '''B.append(qrow('"Two diets; cholesterol reduction (mg/dL). Independent samples, approximately normal. Construct and interpret a 95% CI for μ₁ − μ₂; df ≈ 63, tα/2 = 2.00. (a) point estimate x̄₁ − x̄₂ (b) interval (c) interpret."', dtab([("Diet A", 35, 18.6, 7.4), ("Diet B", 30, 13.2, 6.8)])))''', "q9quote")
    s = sub1(s, '''B.append('<div class="spot"><b>SPOT IT:</b> TWO independent groups with n, x̄, s and "confidence interval for the difference of means".</div>')''',
        '''B.append('<div class="spot"><b>SPOT IT:</b> the same TABLE layout + "confidence interval for the difference of means" → CI, no hypotheses. Diet A = group 1 (listed first).</div>')''', "q9spot")
    # compress Q7(d)
    i = s.index('B.append(part("(d)", "Suppose instead the interval does NOT contain 0'); j = s.index('\n', i) + 1
    s = s[:i] + NEWD + s[j:]
    # compress Q6(i)
    i = s.index('B.append(part("(i)", "Suppose instead a small-sample TWO-tailed test'); j = s.index('\n', i) + 1
    s = s[:i] + '''B.append(part("(i)", "Suppose instead a small-sample TWO-tailed test at α = 0.01 (notes Ex. 7): \\"Fun-size Snickers bars should average 20.1 g. 11 bars: x̄ = 20.301 g, s = 0.64 g. Should the machine be recalibrated? α = 0.01, hint tα/2 = 3.169 (df 10).\\"", wd("\\"should average 20.1 / recalibrate?\\" → two-tailed; n = 11 &lt; 30 → the weights must be approximately normal with no outliers (boxplot) ✓") + D(r"H_0:\\ \\mu=20.1\\qquad H_1:\\ \\mu\\ne 20.1\\qquad \\frac{s}{\\sqrt n}=\\frac{0.64}{\\sqrt{11}}=\\frac{0.64}{3.3166}=%s" % f4(sems)) + last(r"t_0=\\frac{20.301-20.1}{%s}=\\frac{0.201}{%s}=%s;\\quad |%s|<3.169" % (f4(sems), f4(sems), f2(ts), f2(ts)), "do not reject H₀") + say("There is not sufficient evidence at α = 0.01 that the mean weight differs from 20.1 g; the machine does not need to be recalibrated. (P-value: 2(0.1614) = 0.3228 &gt; 0.01 → same.)")))
''' + s[j:]
    s = sub1(s, 'say("Statistically significant, but a 0.3-minute difference is meaningless in practice — the huge n made a tiny difference significant. Statistically significant ≠ practically important.")', 'say("Statistically significant, yet a 0.3-minute difference is meaningless in practice: the huge n made a tiny difference significant. Significant ≠ practically important.")', "q6l")
    open(fn, "w").write(s); print("patched", fn)
# CSS (build file only)
fn = "build_final_sheet.py"; s = open(fn).read()
s = sub1(s, ".part { margin: 0 0 1pt 0; break-inside: avoid; }", ".part { margin: 0 0 0.6pt 0; break-inside: avoid; }", "partcss")
s = sub1(s, "h2 { font-size: 1.18em; margin: 2.5pt 0 1pt 0;", "h2 { font-size: 1.18em; margin: 2pt 0 0.8pt 0;", "h2css")
s = sub1(s, ".rrs { display:flex; gap: 4pt; margin: 1pt 0 2pt 0; break-inside: avoid; width: 66%; }", ".rrs { display:flex; gap: 4pt; margin: 1pt 0 1.5pt 0; break-inside: avoid; width: 58%; }", "rrscss")
s = sub1(s, ".say { color:#007a1f; margin: 0.5pt 0 0 0; }", ".say { color:#007a1f; margin: 0.3pt 0 0 0; }", "saycss")
s = sub1(s, ".dm { margin: 0 0 0 5pt; }", ".dm { margin: 0 0 0 5pt; }\n.qrow { display:flex; gap: 4pt; align-items: flex-start; } .qrow .qb { flex:1; } table.dt { width: 37%; flex: none; margin: 1pt 0 1pt 0; font-size: 1em; } table.dt th, table.dt td { border: 0.5pt solid #000; padding: 0.4pt 2pt; } table.dt th { background:#eee; }\n.hy { border: 0.9pt solid #0033cc; color:#0033cc; padding: 1.5pt 3pt; margin: 1pt 0 1pt 0; break-inside: avoid; } .hy b { color:#0033cc; }\ntable.hy2 { margin: 0 0 2pt 0; font-size: 1em; } table.hy2 th, table.hy2 td { border: 0.5pt solid #0033cc; padding: 0.3pt 1.5pt; color:#0033cc; } table.hy2 th { background:#e8eeff; }", "newcss")
open(fn, "w").write(s); print("css patched")
