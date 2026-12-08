import re
p = 'content_v2.py'; s = open(p).read()
def sub(a, b, cnt=1):
    global s
    assert s.count(a) == cnt, ('ANCHOR', a[:90], s.count(a)); s = s.replace(a, b)
def drop_line(prefix):
    global s
    lines = s.split('\n'); hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(hits) == 1, ('DROP', prefix[:60], len(hits)); del lines[hits[0]]; s = '\n'.join(lines)
def repl_line(prefix, new):
    global s
    lines = s.split('\n'); hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(hits) == 1, ('PREFIX', prefix[:60], len(hits)); lines[hits[0]] = new; s = '\n'.join(lines)

# 1. HOW TO USE shorter
repl_line("A.append('<div class=\"box\">HOW TO USE", '''A.append('<div class="box">HOW TO USE: find the question type by its SPOT IT line, then the lettered part whose wording matches yours ("Suppose instead" = switched-up versions, each solved from the start). Copy the steps with your numbers. Hints: "area to the LEFT of z" → less than = it, more than = 1 − it; "area to the RIGHT" or P(Z &gt; z) → more than = it, less than = 1 − it. Probabilities 4 decimals, z and t 2, SE 4.</div>')''')
# 2. remove KEY FACTS boxes
for pre in ['A.append(kf(', 'B.append(kf(']:
    lines = s.split('\n'); lines = [l for l in lines if not l.startswith(pre)]; s = '\n'.join(lines)
assert 'kf(' not in s.replace('def kf(', '')
# replacement facts inside parts
sub('''watch("do NOT say \\"95% probability that p is in the interval\\" or \\"95% of adults\\". The confidence is in the method.")''',
    '''watch("do NOT say \\"95% probability that p is in the interval\\" or \\"95% of adults\\". 95% confidence = 95 of every 100 such intervals (repeated samples) would contain the true p. E = critical value × SE: shrinks as n grows, grows with the confidence level.")''')
sub('''σ is unknown, so we use the t-distribution with df = n − 1 = 47.")))''', '''σ is unknown, so we use the t-distribution with df = n − 1 = 47.") + watch("t vs z: z for proportions or when σ is KNOWN; t when σ is unknown and s is used (df = n − 1) — symmetric about 0, fatter tails than z, gets closer to z as n grows.")))''')
sub('''B.append(part("(b)", "90% CI for p₂₀₂₅ − p₂₀₂₁ (zα/2 = 1.645)", D(''', '''B.append(part("(b)", "90% CI for p₂₀₂₅ − p₂₀₂₁ (zα/2 = 1.645)", wd("group 1 = the group named FIRST in the subtraction the question writes (p₂₀₂₅ − p₂₀₂₁ → 2025 is group 1 even though 2021 is listed first); swapping only flips the signs") + D(''')
sub('''wd("two-tailed → rejection region t &lt; −2.06 or t &gt; 2.06")''', '''wd("two-tailed → rejection region t &lt; −2.06 or t &gt; 2.06. df: use the printed df; none printed → the smaller of n₁ − 1 and n₂ − 1")''')
sub('''B.append(part("(c)", "test statistic", D(r"\\hat p=\\frac{x}{n}=\\frac{108}{300}''', '''B.append(part("(c)", "test statistic", wd("the SE of a TEST uses p₀ = 0.42 (the claimed value), not p̂") + D(r"\\hat p=\\frac{x}{n}=\\frac{108}{300}''')
# 3. matched pairs SPOT IT shorter
sub('''Classify (notes Ex. 3): lecture vs lab students, pass or not → independent, qualitative → two proportions (Q7) · 20 products priced at Amazon AND Walmart → dependent → matched pairs · alcohol vs placebo groups, reaction time → independent, quantitative → Q8/Q9.</div>''', '''Classify (notes Ex. 3): lecture vs lab students → independent, qualitative → Q7 · 20 products priced at Amazon AND Walmart → dependent → here · alcohol vs placebo groups → independent, quantitative → Q8/Q9.</div>''')
# 4. Q7: drop the template line and the Nasonex part; spot range
sub(''' + wd("Template when 0 is NOT inside: \\"We are 90% confident the proportion of [group 1] who [trait] is between __ and __ higher (all +) / lower (all −) than [group 2]; the proportions differ significantly.\\"")))''', '''))''')
drop_line('B.append(part("(f)", "Suppose instead a two-proportion TEST, right-tailed (notes Ex. 1)')
sub('''"test / changed / increased / is it greater" → (d)–(f).''', '''"test / changed / increased / is it greater" → (d)–(e).''')
# 5. split wide math lines
sub('''D(r"\\hat p=\\frac{62}{200}=%s\\qquad \\sigma_{\\hat p}=\\sqrt{\\frac{0.25(0.75)}{200}}=%s\\qquad z=\\frac{%s-0.25}{%s}=%s\\ \\to\\ \\text{left}=%s" % (f2(ph2b), f4(se2r), f2(ph2b), f4(se2r), f2(z2b), f4(L(z2b))))''',
    '''D(r"\\hat p=\\frac{62}{200}=%s\\qquad \\sigma_{\\hat p}=\\sqrt{\\frac{0.25(0.75)}{200}}=%s" % (f2(ph2b), f4(se2r))) + D(r"z=\\frac{%s-0.25}{%s}=%s\\ \\to\\ \\text{hint: left}=%s" % (f2(ph2b), f4(se2r), f2(z2b), f4(L(z2b))))''')
sub('''D(r"\\bar x=\\frac{3+2+4+2+3+4}{6}=\\frac{18}{6}=%s\\qquad s=\\sqrt{\\frac{\\sum(x-\\bar x)^2}{n-1}}=\\sqrt{\\frac{0+1+1+1+0+1}{5}}=\\sqrt{0.8}=%s" % (f2(xr), f4(sr_r)))''',
    '''D(r"\\bar x=\\frac{3+2+4+2+3+4}{6}=\\frac{18}{6}=%s" % f2(xr)) + D(r"s=\\sqrt{\\frac{\\sum(x-\\bar x)^2}{n-1}}=\\sqrt{\\frac{0+1+1+1+0+1}{5}}=\\sqrt{0.8}=%s" % f4(sr_r))''')
sub('''D(r"\\bar d=\\frac{10+5+5+15+25}{5}=\\frac{60}{5}=12\\qquad s_d=\\sqrt{\\frac{\\sum(d-\\bar d)^2}{n-1}}=\\sqrt{\\frac{(-2)^2+(-7)^2+(-7)^2+3^2+13^2}{4}}") + D(r"=\\sqrt{\\frac{4+49+49+9+169}{4}}=\\sqrt{\\frac{280}{4}}=\\sqrt{70}=%s\\qquad H_0:\\ \\mu_d=0\\quad H_1:\\ \\mu_d>0\\ (\\text{weight went down})" % f4(sdd_r))''',
    '''D(r"\\bar d=\\frac{10+5+5+15+25}{5}=\\frac{60}{5}=12\\qquad H_0:\\ \\mu_d=0\\quad H_1:\\ \\mu_d>0\\ (\\text{weight went down})") + D(r"s_d=\\sqrt{\\frac{\\sum(d-\\bar d)^2}{n-1}}=\\sqrt{\\frac{(-2)^2+(-7)^2+(-7)^2+3^2+13^2}{4}}=\\sqrt{\\frac{280}{4}}=\\sqrt{70}=%s" % f4(sdd_r))''')
sub('''D(r"\\bar d=\\frac{-10-5-5-15-25}{5}=\\frac{-60}{5}=-12\\qquad s_d=\\sqrt{\\frac{2^2+7^2+7^2+(-3)^2+(-13)^2}{4}}=\\sqrt{70}=%s" % f4(sdd_r)) + D(r"H_0:\\ \\mu_d=0\\qquad H_1:\\ \\mu_d<0\\qquad t_0=\\frac{-12}{%s/\\sqrt5}=\\frac{-12}{%s}=-%s" % (f4(sdd_r), f4(semd_r), f2(tmp)))''',
    '''D(r"\\bar d=\\frac{-10-5-5-15-25}{5}=\\frac{-60}{5}=-12\\qquad H_0:\\ \\mu_d=0\\quad H_1:\\ \\mu_d<0") + D(r"s_d=\\sqrt{\\frac{2^2+7^2+7^2+(-3)^2+(-13)^2}{4}}=\\sqrt{70}=%s\\qquad t_0=\\frac{-12}{%s/\\sqrt5}=\\frac{-12}{%s}=-%s" % (f4(sdd_r), f4(sdd_r), f4(semd_r), f2(tmp)))''')
sub('''D(r"\\bar d=\\frac{60}{5}=12\\qquad s_d=\\sqrt{\\frac{4+49+49+9+169}{4}}=\\sqrt{70}=%s\\qquad H_0:\\ \\mu_d=0\\quad H_1:\\ \\mu_d\\ne 0" % f4(sdd_r))''',
    '''D(r"\\bar d=\\frac{60}{5}=12\\qquad s_d=\\sqrt{\\frac{4+49+49+9+169}{4}}=\\sqrt{70}=%s" % f4(sdd_r)) + D(r"H_0:\\ \\mu_d=0\\qquad H_1:\\ \\mu_d\\ne 0\\ (\\text{two-tailed})")''')
sub('''D(r"H_0:\\ p=0.42\\qquad H_1:\\ p>0.42\\qquad \\hat p=\\frac{108}{300}=%s\\qquad SE=\\sqrt{\\frac{0.42(0.58)}{300}}=%s" % (f2(ph5), f4(se5r)))''',
    '''D(r"H_0:\\ p=0.42\\quad H_1:\\ p>0.42\\quad \\hat p=\\frac{108}{300}=%s\\quad SE=\\sqrt{\\frac{0.42(0.58)}{300}}=%s" % (f2(ph5), f4(se5r)))''')
sub('''D(r"H_0:\\ p=0.42\\qquad H_1:\\ p\\ne 0.42\\qquad \\hat p=\\frac{108}{300}=%s\\qquad SE=\\sqrt{\\frac{0.42(0.58)}{300}}=%s" % (f2(ph5), f4(se5r)))''',
    '''D(r"H_0:\\ p=0.42\\quad H_1:\\ p\\ne 0.42\\quad \\hat p=\\frac{108}{300}=%s\\quad SE=\\sqrt{\\frac{0.42(0.58)}{300}}=%s" % (f2(ph5), f4(se5r)))''')
sub('''D(r"H_0:\\ \\mu=2.0\\qquad H_1:\\ \\mu>2.0\\qquad \\frac{s}{\\sqrt n}=\\frac{0.55}{\\sqrt{64}}=%s\\qquad t_0=\\frac{1.85-2.0}{%s}=%s" % (f"{sem6:.5f}", f"{sem6:.5f}", f2(t6)))''',
    '''D(r"H_0:\\ \\mu=2.0\\quad H_1:\\ \\mu>2.0\\quad \\frac{s}{\\sqrt n}=\\frac{0.55}{\\sqrt{64}}=%s\\quad t_0=\\frac{1.85-2.0}{%s}=%s" % (f"{sem6:.5f}", f"{sem6:.5f}", f2(t6)))''')
sub('''D(r"H_0:\\ \\mu=2.0\\qquad H_1:\\ \\mu\\ne 2.0\\qquad \\frac{s}{\\sqrt n}=\\frac{0.55}{\\sqrt{64}}=%s\\qquad t_0=\\frac{1.85-2.0}{%s}=%s" % (f"{sem6:.5f}", f"{sem6:.5f}", f2(t6)))''',
    '''D(r"H_0:\\ \\mu=2.0\\quad H_1:\\ \\mu\\ne 2.0\\quad \\frac{s}{\\sqrt n}=\\frac{0.55}{\\sqrt{64}}=%s\\quad t_0=\\frac{1.85-2.0}{%s}=%s" % (f"{sem6:.5f}", f"{sem6:.5f}", f2(t6)))''')
sub('''D(r"SE=\\sqrt{\\hat p(1-\\hat p)\\left(\\frac{1}{n_1}+\\frac{1}{n_2}\\right)}=\\sqrt{%s(%s)\\left(\\frac{1}{700}+\\frac{1}{600}\\right)}=\\sqrt{%s}=%s" % (f4(pp7), f4(1-pp7), f"{pp7*(1-pp7)*(1/n7a+1/n7b):.7f}", f4(sep7r)))''',
    '''D(r"SE=\\sqrt{\\hat p(1-\\hat p)\\left(\\tfrac{1}{n_1}+\\tfrac{1}{n_2}\\right)}=\\sqrt{%s(%s)\\left(\\tfrac{1}{700}+\\tfrac{1}{600}\\right)}=\\sqrt{%s}=%s" % (f4(pp7), f4(1-pp7), f"{pp7*(1-pp7)*(1/n7a+1/n7b):.7f}", f4(sep7r)))''')
sub('''D(r"H_0:\\ p_1=p_2\\qquad H_1:\\ p_1>p_2\\qquad \\hat p_1=\\frac{495}{700}=%s\\quad \\hat p_2=\\frac{420}{600}=%s\\quad \\hat p=\\frac{915}{1300}=%s" % (f4(ph7a), f4(ph7b), f4(pp7)))''',
    '''D(r"H_0:\\ p_1=p_2\\qquad H_1:\\ p_1>p_2\\qquad \\hat p_1=\\frac{495}{700}=%s\\quad \\hat p_2=\\frac{420}{600}=%s" % (f4(ph7a), f4(ph7b))) + D(r"\\text{pooled }\\hat p=\\frac{495+420}{700+600}=\\frac{915}{1300}=%s" % f4(pp7))''')
sub('''D(r"SE=\\sqrt{%s(%s)\\left(\\frac{1}{700}+\\frac{1}{600}\\right)}=%s\\qquad z_0=\\frac{%s-%s}{%s}=%s" % (f4(pp7), f4(1-pp7), f4(sep7r), f4(ph7a), f4(ph7b), f4(sep7r), f2(z7)))''',
    '''D(r"SE=\\sqrt{%s(%s)\\left(\\tfrac{1}{700}+\\tfrac{1}{600}\\right)}=%s\\qquad z_0=\\frac{%s-%s}{%s}=%s" % (f4(pp7), f4(1-pp7), f4(sep7r), f4(ph7a), f4(ph7b), f4(sep7r), f2(z7)))''')
sub('''D(r"H_0:\\ \\mu_A=\\mu_B\\qquad H_1:\\ \\mu_A<\\mu_B\\qquad SE=\\sqrt{\\frac{5.6^2}{16}+\\frac{6.2^2}{14}}=\\sqrt{%s+%s}=\\sqrt{%s}=%s" % (f4(sA**2/nA), f4(sB**2/nB), f4(v8), f4(se8r)))''',
    '''D(r"H_0:\\ \\mu_A=\\mu_B\\qquad H_1:\\ \\mu_A<\\mu_B\\ (\\text{left-tailed})") + D(r"SE=\\sqrt{\\frac{5.6^2}{16}+\\frac{6.2^2}{14}}=\\sqrt{%s+%s}=\\sqrt{%s}=%s" % (f4(sA**2/nA), f4(sB**2/nB), f4(v8), f4(se8r)))''')
sub('''D(r"H_0:\\ \\mu_A=\\mu_B\\qquad H_1:\\ \\mu_A>\\mu_B\\qquad SE=\\sqrt{\\frac{5.6^2}{16}+\\frac{6.2^2}{14}}=%s\\qquad t_0=\\frac{28.4-33.1}{%s}=%s" % (f4(se8r), f4(se8r), f2(t8)))''',
    '''D(r"H_0:\\ \\mu_A=\\mu_B\\qquad H_1:\\ \\mu_A>\\mu_B\\ (\\text{right-tailed})") + D(r"SE=\\sqrt{\\frac{5.6^2}{16}+\\frac{6.2^2}{14}}=%s\\qquad t_0=\\frac{28.4-33.1}{%s}=%s" % (f4(se8r), f4(se8r), f2(t8)))''')
sub('''D(r"H_1:\\ \\mu_A\\ne\\mu_B\\qquad SE=\\sqrt{\\frac{5.6^2}{16}+\\frac{6.2^2}{14}}=%s\\qquad t_0=\\frac{28.4-33.1}{%s}=%s" % (f4(se8r), f4(se8r), f2(t8)))''',
    '''D(r"H_1:\\ \\mu_A\\ne\\mu_B\\quad SE=\\sqrt{\\frac{5.6^2}{16}+\\frac{6.2^2}{14}}=%s\\quad t_0=\\frac{28.4-33.1}{%s}=%s" % (f4(se8r), f4(se8r), f2(t8)))''')
sub('''D(r"\\bar x_A-\\bar x_B=28.4-33.1=-4.7\\qquad SE=\\sqrt{\\frac{5.6^2}{16}+\\frac{6.2^2}{14}}=%s\\qquad E=2.06(%s)=%s" % (f4(se8r), f4(se8r), f2(E8)))''',
    '''D(r"\\bar x_A-\\bar x_B=28.4-33.1=-4.7\\qquad SE=\\sqrt{\\frac{5.6^2}{16}+\\frac{6.2^2}{14}}=%s" % f4(se8r)) + D(r"E=t_{\\alpha/2}\\cdot SE=2.06(%s)=%s" % (f4(se8r), f2(E8)))''')
sub('''D(r"SE=\\sqrt{\\frac{s_1^2}{n_1}+\\frac{s_2^2}{n_2}}=\\sqrt{\\frac{7.4^2}{35}+\\frac{6.8^2}{30}}=\\sqrt{\\frac{54.76}{35}+\\frac{46.24}{30}}=\\sqrt{%s+%s}=\\sqrt{%s}=%s" % (f4(s9a**2/n9a), f4(s9b**2/n9b), f4(v9), f4(se9r)))''',
    '''D(r"SE=\\sqrt{\\frac{s_1^2}{n_1}+\\frac{s_2^2}{n_2}}=\\sqrt{\\frac{7.4^2}{35}+\\frac{6.8^2}{30}}=\\sqrt{\\frac{54.76}{35}+\\frac{46.24}{30}}") + D(r"=\\sqrt{%s+%s}=\\sqrt{%s}=%s" % (f4(s9a**2/n9a), f4(s9b**2/n9b), f4(v9), f4(se9r)))''')
sub('''D(r"H_0:\\ \\mu_1=\\mu_2\\qquad H_1:\\ \\mu_1>\\mu_2\\qquad SE=\\sqrt{\\frac{7.4^2}{35}+\\frac{6.8^2}{30}}=\\sqrt{%s+%s}=%s" % (f4(s9a**2/n9a), f4(s9b**2/n9b), f4(se9r)))''',
    '''D(r"H_0:\\ \\mu_1=\\mu_2\\quad H_1:\\ \\mu_1>\\mu_2\\quad SE=\\sqrt{\\frac{7.4^2}{35}+\\frac{6.8^2}{30}}=\\sqrt{%s+%s}=%s" % (f4(s9a**2/n9a), f4(s9b**2/n9b), f4(se9r)))''')
sub('''D(r"H_0:\\ \\mu_1=\\mu_2\\qquad H_1:\\ \\mu_1\\ne\\mu_2\\qquad SE=\\sqrt{\\frac{7.4^2}{35}+\\frac{6.8^2}{30}}=%s\\qquad t_0=\\frac{18.6-13.2}{%s}=%s" % (f4(se9r), f4(se9r), f2(t9)))''',
    '''D(r"H_0:\\ \\mu_1=\\mu_2\\qquad H_1:\\ \\mu_1\\ne\\mu_2\\ (\\text{two-tailed})") + D(r"SE=\\sqrt{\\frac{7.4^2}{35}+\\frac{6.8^2}{30}}=%s\\qquad t_0=\\frac{18.6-13.2}{%s}=%s" % (f4(se9r), f4(se9r), f2(t9)))''')
open(p, 'w').write(s)

# splice + CSS
b = open('build_final_sheet.py').read()
i = b.index('# ============================================================ SIDE A'); j = b.index('HTML = (')
b = b[:i] + s + b[j:]
b = b.replace('line-height: 1.03;', 'line-height: 1.0;')
b = b.replace('.part { margin: 0 0 1.3pt 0; break-inside: avoid; }', '.part { margin: 0 0 1pt 0; break-inside: avoid; }')
b = b.replace('h2 { font-size: 1.18em; margin: 3.5pt 0 1.5pt 0;', 'h2 { font-size: 1.18em; margin: 2.5pt 0 1pt 0;')
b = b.replace('break-inside: avoid; width: 82%; }', 'break-inside: avoid; width: 66%; }')
open('build_final_sheet.py', 'w').write(b); print('patch17 ok')
