def sub1(s, old, new, tag):
    assert s.count(old) == 1, (tag, s.count(old)); return s.replace(old, new)
for fn in ["content_v2.py", "build_final_sheet.py"]:
    s = open(fn).read()
    s = sub1(s, 'Hints: "area to the LEFT of z" → less than = it, more than = 1 − it; "area to the RIGHT" or P(Z &gt; z) → more than = it, less than = 1 − it. Probabilities 4 decimals, z and t 2, SE 4.</div>',
               'Hints: "area to the LEFT of z" → "less than" = it, "more than" = 1 − it; a RIGHT area or P(Z &gt; z) → the reverse. Probabilities 4 decimals, z and t 2, SE 4.</div>', "howto")
    s = sub1(s, 'wd("turn the count into p̂, find how unlikely it is under p = 0.25. Which tail: p̂ ABOVE p → P(p̂ ≥ …) = 1 − left area · p̂ BELOW p → P(p̂ ≤ …) = the left area as is")',
               'wd("turn the count into p̂ and find how unlikely it is under p = 0.25; p̂ = 0.31 is ABOVE 0.25 → upper tail → 1 − left area (rule + more examples: WHICH TAIL box below)")', "q2b")
    s = sub1(s, 'wd("get x̄ and s first (TI-84: STAT → EDIT, list in L1 → STAT → CALC → 1-Var Stats → x̄ and Sx). By hand:")',
               'wd("get x̄ and s first (TI-84: data in L1 → STAT → CALC → 1-Var Stats gives x̄ and Sx). By hand:")', "q4j-wd")
    s = sub1(s, ''' + D(r"n=6,\\ df=5,\\ t_{\\alpha/2}=2.571:\\ \\frac{s}{\\sqrt n}=\\frac{%s}{\\sqrt6}=%s" % (f4(sr_r), f4(semr))) + last(r"E=2.571(%s)=%s\\Rightarrow 3.00\\pm %s=(%s,\\ %s)" % (f4(semr), f4(Er), f4(Er), f2(lor), f2(hir)), f"({f2(lor)}, {f2(hir)}) cups")''',
               ''' + last(r"E=t_{\\alpha/2}\\frac{s}{\\sqrt n}=2.571\\cdot\\frac{%s}{\\sqrt6}=2.571(%s)=%s\\Rightarrow 3.00\\pm %s=(%s,\\ %s)" % (f4(sr_r), f4(semr), f4(Er), f4(Er), f2(lor), f2(hir)), f"({f2(lor)}, {f2(hir)}) cups")''', "q4j-math")
    s = sub1(s, 'the SAME people measured twice (before/after, dominant/non-dominant hand) or natural pairs → NOT Q8/Q9; work with the differences. Independent = the individuals in sample 1 do not determine who is in sample 2; dependent (matched pairs) = each subject in sample 1 is paired with one in sample 2.',
               'the SAME people measured twice (before/after, dominant/non-dominant hand) or natural pairs → NOT Q8/Q9; work with the differences. Independent = sample 1 does not determine who is in sample 2; dependent = each subject in sample 1 is paired with one in sample 2.', "mp-spot")
    open(fn, "w").write(s); print("patched", fn)
fn = "build_final_sheet.py"; s = open(fn).read()
s = sub1(s, "h1 { column-span: all; font-size: 1.45em; margin: 0 0 2pt 0; padding-bottom: 1.5pt; border-bottom: 1.2pt solid #000; }", "h1 { column-span: all; font-size: 1.25em; margin: 0 0 1.5pt 0; padding-bottom: 1pt; border-bottom: 1.2pt solid #000; }", "h1css")
s = sub1(s, "<h1>STA2023 FINAL — SIDE A — Q1 x̄ · Q2 p̂ · Q3 CI for p · Q4 CI for μ · matched pairs · concepts — the practice final solved, with the switched-up versions ' + LEG + '</h1>", "<h1>STA2023 FINAL — SIDE A — Q1 x̄ · Q2 p̂ · which tail · Q3 CI for p · Q4 CI for μ · matched pairs ' + LEG + '</h1>", "h1a")
s = sub1(s, "<h1>STA2023 FINAL — SIDE B — HYPOTHESIS TESTS: Q5 z-test for p · Q6 t-test for μ · Q7 two proportions · Q8–Q9 two means ' + LEG + '</h1>", "<h1>STA2023 FINAL — SIDE B — HYPOTHESIS TESTS: H₀/H₁ · Q5 z-test for p · Q6 t-test for μ · Q7 two proportions · Q8–Q9 two means ' + LEG + '</h1>", "h1b")
s = sub1(s, ".spot { color:#0033cc; border-left: 2pt solid #0033cc; padding: 0.3pt 0 0.3pt 3pt; margin: 1pt 0 1.5pt 0; font-weight: bold; }", ".spot { color:#0033cc; border-left: 2pt solid #0033cc; padding: 0.3pt 0 0.3pt 3pt; margin: 0.6pt 0 1pt 0; font-weight: bold; }", "spotcss")
s = sub1(s, ".qb { border-left: 2.2pt solid #007a1f; padding: 0.5pt 0 0.5pt 3.5pt; margin: 1.5pt 0 1.5pt 0; }", ".qb { border-left: 2.2pt solid #007a1f; padding: 0.5pt 0 0.5pt 3.5pt; margin: 1pt 0 1pt 0; }", "qbcss")
s = sub1(s, ".box { border: 0.9pt solid #cc0000; color:#cc0000; padding: 1.5pt 3pt; margin: 1.5pt 0 2.5pt 0; font-weight: bold; break-inside: avoid; }", ".box { border: 0.9pt solid #cc0000; color:#cc0000; padding: 1.5pt 3pt; margin: 1pt 0 1.5pt 0; font-weight: bold; break-inside: avoid; }", "boxcss")
open(fn, "w").write(s); print("css patched")
