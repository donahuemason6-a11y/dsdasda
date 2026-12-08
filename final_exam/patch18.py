import sys
NEW = '''B.append(part("(d)", "Suppose instead the interval does NOT contain 0: \\"2025: 525 of 700 support; 2021: 420 of 600. Give and interpret the 90% CI for p₂₀₂₅ − p₂₀₂₁ (zα/2 = 1.645).\\"", wd("no 0 inside → the difference IS significant; the SIGN tells the direction: all positive → group 1 (2025) is HIGHER; all negative → group 1 is LOWER") + D(r"\\hat p_{2025}=\\frac{525}{700}=0.7500\\qquad \\hat p_{2021}=\\frac{420}{600}=0.7000\\qquad \\hat p_1-\\hat p_2=0.0500") + D(r"SE=\\sqrt{\\frac{0.75(0.25)}{700}+\\frac{0.70(0.30)}{600}}=\\sqrt{0.0002679+0.0003500}=0.0249\\quad E=1.645(0.0249)=0.0410") + last(r"0.0500\\pm 0.0410\\ \\Rightarrow\\ (0.0090,\\ 0.0910)", "(0.0090, 0.0910)") + say("We are 90% confident that the difference in the proportion of adults supporting remote work (2025 minus 2021) is between 0.0090 and 0.0910. Because the interval does not contain 0 and lies entirely above 0, there is a significant difference: the proportion supporting remote work is higher in 2025 than in 2021.") + wd("if the interval were entirely below 0, e.g. (−0.0910, −0.0090): \\"…does not contain 0 and lies entirely below 0, so there is a significant difference: the proportion is LOWER in 2025 than in 2021.\\"")))
'''
for fn in ["content_v2.py", "build_final_sheet.py"]:
    s = open(fn).read()
    a = '"test / changed / increased / is it greater" → (d)–(e).'
    assert s.count(a) == 1, (fn, "spot")
    s = s.replace(a, '"test / changed / increased / is it greater" → (e)–(f).')
    b = 'B.append(part("(e)", "Suppose instead: \\"At α = 0.10, test whether support for remote work INCREASED'
    assert s.count(b) == 1, (fn, "e")
    s = s.replace(b, 'B.append(part("(f)", "Suppose instead: \\"At α = 0.10, test whether support for remote work INCREASED')
    c = 'B.append(part("(d)", "Suppose instead: \\"At α = 0.10, test whether support for remote work CHANGED'
    assert s.count(c) == 1, (fn, "d")
    s = s.replace(c, 'B.append(part("(e)", "Suppose instead: \\"At α = 0.10, test whether support for remote work CHANGED')
    # insert the new part right after (c)
    i = s.index('Because the interval contains 0, there is no significant difference between the two years.")))')
    j = s.index('\n', i) + 1
    s = s[:j] + NEW + s[j:]
    open(fn, "w").write(s)
    print("patched", fn)
