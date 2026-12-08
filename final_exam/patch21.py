def sub1(s, old, new, tag):
    assert s.count(old) == 1, (tag, s.count(old)); return s.replace(old, new)
TABLE = '''B.append('<table class="num hy2"><tr><th class="l">The question says…</th><th>H₀ (always =)</th><th>H₁ (from the key word)</th><th>tail</th></tr>'
 '<tr><td class="l">"42% claimed; believes the rate is LOWER"</td><td>p = 0.42</td><td>p &lt; 0.42</td><td>left</td></tr>'
 '<tr><td class="l">"mean is 2.0 cups; adults drink MORE"</td><td>μ = 2.0</td><td>μ &gt; 2.0</td><td>right</td></tr>'
 '<tr><td class="l">"should average 20.1 g; recalibrate?"</td><td>μ = 20.1</td><td>μ ≠ 20.1</td><td>two</td></tr>'
 '<tr><td class="l">"A and B have DIFFERENT mean times"</td><td>μA = μB</td><td>μA ≠ μB</td><td>two</td></tr>'
 '<tr><td class="l">"Program A is SHORTER than B"</td><td>μA = μB</td><td>μA &lt; μB</td><td>left</td></tr>'
 '<tr><td class="l">"support INCREASED; p₂₀₂₅ − p₂₀₂₁"</td><td>p₁ = p₂</td><td>p₁ &gt; p₂</td><td>right</td></tr>'
 '<tr><td class="l">"drug REDUCES weight; d = before − after"</td><td>μd = 0</td><td>μd &gt; 0</td><td>right</td></tr></table>')
'''
HY = '''B.append('<div class="hy"><b>HOW TO WRITE H₀ AND H₁ — they are NOT the same every time.</b> ① Parameter from the wording: percent / proportion → p; mean / average / amount → μ; two groups\\' means → μ₁, μ₂ (or μA, μB); two groups\\' percents → p₁, p₂; the same subjects twice (before / after) → μd. ② H₀ ALWAYS has "=" and the number the problem states or claims (p₀, μ₀); two groups → the "no difference" value: μ₁ = μ₂, p₁ = p₂, μd = 0. ③ H₁ takes its sign from the KEY WORD of the claim / question: more · higher · increased · exceeds · longer · above → &gt; (right tail) · less · lower · decreased · reduced · shorter · fewer · below → &lt; (left tail) · different · changed · differs · not equal · "should be … / recalibrate?" → ≠ (two tails). ④ Two groups: group 1 = the group written first in the subtraction (else listed first); the key word describes group 1 ("A shorter than B" → μA &lt; μB). ⑤ The tail fixes the rest: one tail → zα / tα and P = one tail area; two tails → zα/2 / tα/2 and P = 2 × tail area.</div>')
'''
for fn in ["content_v2.py", "build_final_sheet.py"]:
    s = open(fn).read()
    # 1. move WHICH TAIL block to side A, before Q3
    i = s.index("B.append('<h2>WHICH TAIL?")
    lines = s[i:].split('\n'); blk = []
    for ln in lines:
        if ln.startswith("B.append("): blk.append(ln)
        else: break
    assert len(blk) == 5, (fn, len(blk))
    block = '\n'.join(blk) + '\n'
    s = s.replace(block, '', 1)
    ablock = block.replace("B.append(", "A.append(")
    s = sub1(s, "A.append('<h2>Q3 (12 pts)", ablock + "A.append('<h2>Q3 (12 pts)", "q3")
    # 2. compact table
    i = s.index('B.append(\'<table class="num hy2">'); j = s.index("</table>')\n", i) + len("</table>')\n")
    s = s[:i] + TABLE + s[j:]
    # 3. hy box rewrite
    i = s.index('B.append(\'<div class="hy">'); j = s.index("</div>')\n", i) + len("</div>')\n")
    s = s[:i] + HY + s[j:]
    # 3b. HT box trims
    s = sub1(s, ' <b>Statistically significant</b> = the sample result would be unlikely (P &lt; α) if H₀ were true, so we reject H₀.', '', "statsig")
    s = sub1(s, '"Reject H₀" = "there IS sufficient evidence for H₁". "Do not reject H₀" = "there is NOT sufficient evidence for H₁" — never "accept H₀".', '"Reject H₀" = "there IS sufficient evidence for H₁"; "do not reject H₀" = "there is NOT sufficient evidence for H₁" — never "accept H₀".', "reject")
    # 4. Q7(d) bracket shorter
    s = sub1(s, ' [Entirely below 0, e.g. (−0.0910, −0.0090): \\"…does not contain 0 and lies entirely below 0, so there is a significant difference: the proportion is LOWER in 2025 than in 2021.\\"]', ' [If it were entirely below 0, e.g. (−0.0910, −0.0090): \\"…lies entirely below 0, so there is a significant difference: the proportion is LOWER in 2025 than in 2021.\\"]', "q7d")
    open(fn, "w").write(s); print("patched", fn)
fn = "build_final_sheet.py"; s = open(fn).read()
s = sub1(s, "table.hy2 { margin: 0 0 2pt 0; font-size: 1em; }", "table.hy2 { margin: 0 0 2pt 0; font-size: 0.95em; }", "hy2css")
open(fn, "w").write(s)
fn = "finalize.sh"; s = open(fn).read()
s = sub1(s, "grep -c 'no evidence the group differs'", "grep -c 'reductions of the two diets differ'", "endB")
open(fn, "w").write(s); print("finalize patched")
