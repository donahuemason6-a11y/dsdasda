import sys, os, math, re
from math import erf, sqrt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
BASE = os.path.dirname(os.path.abspath(__file__)) + "/"
FS1 = float(sys.argv[1]) if len(sys.argv) > 1 else 6.4
FS2 = float(sys.argv[2]) if len(sys.argv) > 2 else 6.4
KATEX = sys.argv[3] if len(sys.argv) > 3 else "file://" + BASE + "katex/node_modules/katex/dist"
OUT = sys.argv[4] if len(sys.argv) > 4 else "/home/user/dsdasda/STA2023_FINAL_CHEAT_SHEET.html"
Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))
L = lambda z: round(Phi(z), 4)
# graph helper (normal curve with shading) from the Exam 2 work
ns = {'__file__': BASE + 'make_graphs.py'}
exec(open(BASE + 'make_graphs.py').read().split('\ndef inject(')[0], ns)
normal_graph = ns['normal_graph']

def esc(t): return t.replace("<", "&lt;").replace(">", "&gt;")
def M(tex): return "\\(" + esc(tex) + "\\)"
def D(tex): return "<div class='dm'>\\(" + esc(tex.replace("\\frac", "\\dfrac")) + "\\)</div>"
def part(label, question, body): return f'<div class="part"><span class="lab">{label}</span> <span class="q">{question}</span><br>{body}</div>'
def ans(t): return f'<span class="ans">{t}</span>'
def wd(t): return f'<div class="w">{t}</div>'
def say(t): return f'<div class="say"><b>Write:</b> {t}</div>'
def last(tex, a): return f"<div class='dm'>{M(tex.replace(chr(92)+'frac', chr(92)+'dfrac'))} {ans(a)}</div>"
def recipe(items): return '<div class="rec"><b>RECIPE</b><ol>' + "".join(f"<li>{i}</li>" for i in items) + '</ol></div>'
def quote(t): return f'<div class="qb"><span class="q">{t}</span></div>'
def watch(t): return f'<div class="watch"><b>Watch out:</b> {t}</div>'
def f2(v): return f"{v:.2f}"
def f4(v): return f"{v:.4f}"
def rr_fig(kind, c, label):
    """small rejection-region picture: kind = left | right | two ; c = critical value"""
    if kind == "left": g = normal_graph(0, 1, lo=None, hi=-abs(c), w=200, h=96, xlabel="", zrow=False, cut_labels={-abs(c): f"−{abs(c):g}"}, area_text="reject")
    elif kind == "right": g = normal_graph(0, 1, lo=abs(c), hi=None, w=200, h=96, xlabel="", zrow=False, cut_labels={abs(c): f"{abs(c):g}"}, area_text="reject")
    else:
        g = normal_graph(0, 1, lo=-abs(c), hi=abs(c), w=200, h=96, xlabel="", zrow=False, cut_labels={-abs(c): f"−{abs(c):g}", abs(c): f"{abs(c):g}"})
        full = normal_graph(0, 1, w=200, h=96, xlabel="", zrow=False)
        pf = re.search(r'<polygon[^>]*/>', full).group(0); pm = re.search(r'<polygon[^>]*/>', g).group(0)
        g = g.replace(pm, pf + pm.replace('fill="var(--accent)" fill-opacity="0.4"', 'fill="#fff" fill-opacity="1"'))
        g = g.replace('</svg>', '<text x="30" y="44" font-size="9" font-weight="700" text-anchor="middle">reject</text><text x="170" y="44" font-size="9" font-weight="700" text-anchor="middle">reject</text></svg>')
    return f'<div class="rr"><div class="rrt">{label}</div>{g}</div>'

CSS = """
@page { size: letter; margin: 0.2in; }
* { box-sizing: border-box; }
:root { --accent:#cc0000; --muted:#666; --ex:#0033cc; }
body { margin:0; font-family: Helvetica, Arial, "Liberation Sans", sans-serif; font-size: __FS1__pt; line-height: 1.0; color:#000; background:#fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.side { column-count: 3; column-gap: 4pt; column-rule: 0.5pt solid #999; column-fill: auto; }
.s2 { font-size: __FS2__pt; }
.pb { break-after: page; page-break-after: always; }
h1 { column-span: all; font-size: 1.1em; margin: 0 0 1pt 0; padding-bottom: 0.8pt; border-bottom: 1.2pt solid #000; }
h1 .legend { font-size: 0.6em; font-weight: normal; float: right; margin-top: 2.5pt; }
h2 { font-size: 1.18em; margin: 1.6pt 0 0.6pt 0; padding: 0.8pt 3pt; background:#000; color:#fff; break-after: avoid; }
ol { margin: 0 0 1pt 0; padding-left: 10pt; } ol li { margin: 0 0 0.4pt 0; }
ul { margin: 0 0 2pt 0; padding-left: 9pt; } li { margin: 0 0 0.6pt 0; }
p { margin: 0 0 2pt 0; }
.q { color:#007a1f; font-weight: bold; } .f { color:#cc0000; font-weight: bold; } .d { color:#0033cc; }
.box { border: 0.9pt solid #cc0000; color:#cc0000; padding: 1pt 3pt; margin: 0.8pt 0 1pt 0; font-weight: bold; break-inside: avoid; }
.rec { border: 0.9pt solid #cc0000; padding: 0.8pt 2.5pt; margin: 1.2pt 0 2pt 0; break-inside: avoid; } .rec > b { color:#cc0000; } .rec li b { color:#cc0000; }
.qb { border-left: 2.2pt solid #007a1f; padding: 0.3pt 0 0.3pt 3.5pt; margin: 0.8pt 0 0.8pt 0; }
.part { margin: 0 0 0.5pt 0; break-inside: avoid; } .part .lab { font-weight: bold; }
.part { break-inside: auto; } .part > .q, .part > .lab { break-after: avoid; } .dm, .say, .w, .watch { break-inside: avoid; }
.w { color:#0033cc; } .w b { color:#0033cc; }
.say { color:#007a1f; margin: 0.3pt 0 0 0; } .say b { color:#007a1f; }
.spot { color:#0033cc; border-left: 2pt solid #0033cc; padding: 0.2pt 0 0.2pt 3pt; margin: 0.5pt 0 0.8pt 0; font-weight: bold; }
.ans { color:#cc0000; font-weight: bold; border: 0.8pt solid #cc0000; padding: 0 2pt; display:inline-block; margin-left: 3pt; }
.watch { color:#cc0000; }
.dm { margin: 0 0 0 5pt; }
.qrow { display:flex; gap: 4pt; align-items: flex-start; } .qrow .qb { flex:1; } table.dt { width: 37%; flex: none; margin: 0.5pt 0 0.5pt 0; font-size: 1em; } table.dt th, table.dt td { border: 0.5pt solid #000; padding: 0.4pt 2pt; } table.dt th { background:#eee; }
.hy { border: 0.9pt solid #0033cc; color:#0033cc; padding: 1pt 3pt; margin: 0.8pt 0 0.8pt 0; break-inside: avoid; } .hy b { color:#0033cc; }
table.hy2 { margin: 0 0 2pt 0; font-size: 1em; } table.hy2 th, table.hy2 td { border: 0.5pt solid #0033cc; padding: 0.3pt 1.5pt; color:#0033cc; } table.hy2 th { background:#e8eeff; }
.katex { font-size: 0.91em; white-space: nowrap; }
table { border-collapse: collapse; width:100%; margin: 1pt 0 1.2pt 0; font-size: 0.95em; break-inside: avoid; }
td, th { border: 0.35pt solid #666; padding: 0.4pt 2pt; vertical-align: top; text-align: left; }
th { background:#e8e8e8; }
table.num td, table.num th { text-align: center; padding: 0.3pt 1.5pt; } table.num td.l, table.num th.l { text-align: left; }
.small { font-size: 0.93em; }
.rrs { display:flex; gap: 4pt; margin: 0.8pt 0 1pt 0; break-inside: avoid; width: 54%; } .rr { flex:1; } .rr svg { width:100%; height:auto; display:block; } .rrt { font-weight: bold; color:#0033cc; text-align:center; font-size: 0.95em; }
"""
LEG = '<span class="legend"><span class="q">■ GREEN = the question / what to write</span> &nbsp; <span class="d">■ BLUE = the words → what to do</span> &nbsp; ■ BLACK = the math &nbsp; <span class="f">■ RED = recipe / answer</span></span>'

# ============================================================ numbers (all computed here)
# Q1
mu1, sd1, n1 = 90, 35, 10
z1a = round((100 - mu1) / sd1, 2); p1a = round(1 - L(z1a), 4)
se1 = sd1 / sqrt(n1); se1r = round(se1, 2)
z1c = round((100 - mu1) / se1r, 2); p1c = round(1 - L(z1c), 4)
z1d = round((80 - mu1) / se1r, 2); p1d = L(z1d)
z1e = round((95 - mu1) / se1r, 2); p1e = round(L(z1e) - L(-z1e), 4)
x1g = round(mu1 + 1.645 * se1r, 1)
se1_49 = sd1 / 7
# Q2
p2, n2 = 0.25, 200
se2 = sqrt(p2 * (1 - p2) / n2); se2r = round(se2, 4)
z2a = round((0.20 - p2) / se2r, 2); p2a = L(z2a)
ph2b = 62 / 200; z2b = round((ph2b - p2) / se2r, 2); p2b = round(1 - L(z2b), 4)
z2c = round((0.30 - p2) / se2r, 2); p2c = round(1 - L(z2c), 4)
z2d = round((0.28 - p2) / se2r, 2); p2d = round(L(z2d) - L(-z2d), 4)
# Q3
x3, n3 = 512, 1850; ph3 = x3 / n3; ph3r = round(ph3, 4)
se3 = sqrt(ph3r * (1 - ph3r) / n3); se3r = round(se3, 4)
E3 = round(1.96 * se3r, 4); lo3, hi3 = round(ph3r - E3, 4), round(ph3r + E3, 4)
nq3 = ph3r * (1 - ph3r) * (1.96 / 0.03) ** 2; n3need = math.ceil(nq3)
E3_90 = round(1.645 * se3r, 4); E3_99 = round(2.575 * se3r, 4)
n3none = 0.25 * (1.96 / 0.03) ** 2; n3none_c = math.ceil(n3none)
# Q4
n4, xb4, s4, t4 = 48, 2.85, 1.40, 2.01
sem4 = s4 / sqrt(n4); sem4r = round(sem4, 4)
E4 = round(t4 * sem4r, 4); lo4, hi4 = round(xb4 - E4, 2), round(xb4 + E4, 2)
E4_90 = round(1.68 * sem4r, 2); E4_99 = round(2.68 * sem4r, 2)
n4need = math.ceil((1.96 * s4 / 0.25) ** 2)
# Q5
p05, n5, x5 = 0.42, 300, 108; ph5 = x5 / n5
se5 = sqrt(p05 * (1 - p05) / n5); se5r = round(se5, 4)
z5 = round((ph5 - p05) / se5r, 2); pv5 = L(z5)
# Q6
mu6, n6, xb6, s6 = 2.0, 64, 1.85, 0.55
sem6 = s6 / sqrt(n6); t6 = round((xb6 - mu6) / sem6, 2)
# Q7
x7a, n7a, x7b, n7b = 495, 700, 420, 600   # 2025 (group 1), 2021 (group 2)
ph7a = round(x7a / n7a, 4); ph7b = round(x7b / n7b, 4); d7 = round(ph7a - ph7b, 4)
se7 = sqrt(ph7a * (1 - ph7a) / n7a + ph7b * (1 - ph7b) / n7b); se7r = round(se7, 4)
E7 = round(1.645 * se7r, 4); lo7, hi7 = round(d7 - E7, 4), round(d7 + E7, 4)
pp7 = round((x7a + x7b) / (n7a + n7b), 4); sep7 = sqrt(pp7 * (1 - pp7) * (1 / n7a + 1 / n7b)); sep7r = round(sep7, 4)
z7 = round(d7 / sep7r, 2)
# Q8
nA, xA, sA, nB, xB, sB = 16, 28.4, 5.6, 14, 33.1, 6.2
v8 = sA ** 2 / nA + sB ** 2 / nB; se8 = sqrt(v8); se8r = round(se8, 4)
t8 = round((xA - xB) / se8r, 2)
E8 = round(2.06 * se8r, 2); lo8, hi8 = round((xA - xB) - E8, 2), round((xA - xB) + E8, 2)
# Q9
n9a, x9a, s9a, n9b, x9b, s9b = 35, 18.6, 7.4, 30, 13.2, 6.8
d9 = round(x9a - x9b, 2); v9 = s9a ** 2 / n9a + s9b ** 2 / n9b; se9 = sqrt(v9); se9r = round(se9, 4)
E9 = round(2.00 * se9r, 2); lo9, hi9 = round(d9 - E9, 2), round(d9 + E9, 2)
t9 = round(d9 / se9r, 2)
# sigma known (Q4h), raw data (Q4i), Snickers (Q6i), Nasonex (Q7e)
E4z = round(1.96 * sem4r, 4); lo4z, hi4z = round(xb4 - E4z, 2), round(xb4 + E4z, 2)
raw = [3, 2, 4, 2, 3, 4]; nr = len(raw); xr = sum(raw) / nr; sr = sqrt(sum((v - xr) ** 2 for v in raw) / (nr - 1)); sr_r = round(sr, 4)
semr = round(sr_r / sqrt(nr), 4); Er = round(2.571 * semr, 4); lor, hir = round(xr - Er, 2), round(xr + Er, 2)
ns_, xs_, ss_, mu0s = 11, 20.301, 0.64, 20.1; sems = round(ss_ / sqrt(ns_), 4); ts = round((xs_ - mu0s) / sems, 2)
xN1, nN1, xN2, nN2 = 547, 2103, 368, 1671; pN1 = round(xN1 / nN1, 4); pN2 = round(xN2 / nN2, 4); dN = round(pN1 - pN2, 4)
ppN = round((xN1 + xN2) / (nN1 + nN2), 4); seN = sqrt(ppN * (1 - ppN) * (1 / nN1 + 1 / nN2)); seN_r = round(seN, 4); zN = round(dN / seN_r, 2); pvN = round(1 - L(zN), 4)
# matched pairs
dif = [10, 5, 5, 15, 25]; dbar = sum(dif) / 5; sdd = sqrt(sum((d - dbar) ** 2 for d in dif) / 4); sdd_r = round(sdd, 4)
semd = sdd_r / sqrt(5); semd_r = round(semd, 4); tmp = round(dbar / semd_r, 2)
Emp = round(2.776 * semd_r, 2)

# ============================================================ SIDE A
def kf(t): return '<div class="rec"><b>KEY FACTS:</b> ' + t + '</div>'
n3old = 0.10 * 0.90 * (1.645 / 0.02) ** 2; n3old_c = math.ceil(n3old)
A = []
A.append('<div class="box">HOW TO USE: find the question type by its SPOT IT line, then the lettered part whose wording matches yours ("Suppose instead" = switched-up versions, each solved from the start). Copy the steps with your numbers. <br><b>READING THE HINT:</b> LEFT area, P(Z &lt; z): "less than" = it · "more than" = 1 − it · "between" = left(bigger z) − left(smaller z). RIGHT area, P(Z &gt; z): "more than" = it · "less than" = 1 − it · "between" = right(smaller z) − right(bigger z). Negative z: P(Z &lt; −a) = P(Z &gt; a) (symmetry). P-value: left-tailed = area left of z₀ · right-tailed = area right of z₀ · two-tailed = 2 × the small tail. Same rules for t. Probabilities 4 decimals, z and t 2, SE 4.</div>')

# ---------------- Q1
A.append('<h2>Q1 (6 pts) — SAMPLING DISTRIBUTION OF THE SAMPLE MEAN x̄ (Ch 7.1)</h2>')
A.append(quote('"The charge life of a lithium-ion battery is approximately normal with μ = 90 minutes and σ = 35 minutes."'))
A.append('<div class="spot"><b>SPOT IT:</b> a mean μ and SD σ are given, and the question asks about ONE value or about the AVERAGE of a sample of n. One value → use σ. Sample mean → use σ/√n.</div>')
A.append(part("(a)", "P(a battery lasts more than 100 minutes); unusual?", wd("one battery → use σ = 35. \"more than\" → 1 − left area") + D(r"z=\frac{100-90}{35}=\frac{10}{35}=%s\ \to\ \text{hint: area to the left}=%s" % (f2(z1a), f4(L(z1a)))) + last(r"P(X>100)=1-%s=%s" % (f4(L(z1a)), f4(p1a)), f4(p1a)) + say(f"P = {f4(p1a)} is not below 0.05 → not unusual.")))
A.append(part("(b)", "describe the sampling distribution of x̄ for n = 10", wd("three things: shape, mean, standard error") + D(r"\mu_{\bar x}=\mu=90\qquad \sigma_{\bar x}=\frac{\sigma}{\sqrt n}=\frac{35}{\sqrt{10}}=\frac{35}{3.1623}=11.0680\approx %s" % f2(se1r)) + say(f"x̄ is approximately normal (the population is normal) with mean 90 minutes and standard error {f2(se1r)} minutes.") + ans(f"normal, μx̄ = 90, σx̄ = {f2(se1r)}")))
A.append(part("(c)", "P(sample mean of 10 batteries &gt; 100); unusual?", wd("sample mean → use the standard error 11.07, not 35") + D(r"z=\frac{\bar x-\mu}{\sigma/\sqrt n}=\frac{100-90}{%s}=%s\ \to\ \text{hint: left}=%s" % (f2(se1r), f2(z1c), f4(L(z1c)))) + last(r"P(\bar X>100)=1-%s=%s" % (f4(L(z1c)), f4(p1c)), f4(p1c)) + say(f"{f4(p1c)} ≥ 0.05 → not unusual (but less likely than for one battery, because averages vary less).") + watch("the only difference between (a) and (c) is dividing by √n. Forgetting √n gives (a)'s answer again.")))
A.append(part("(d)", "Suppose instead: \"What is the probability that the sample mean of 10 batteries is LESS than 80 minutes? Hint: area left of 0.90 is 0.8159.\"", wd("sample mean → σx̄ = σ/√n. \"less than\" → the left area. The hint gives +0.90 but you have −0.90 → left of −0.90 = 1 − left of 0.90") + D(r"\sigma_{\bar x}=\frac{35}{\sqrt{10}}=11.07\qquad z=\frac{80-90}{11.07}=\frac{-10}{11.07}=-0.90") + last(r"P(\bar X<80)=\text{left of }-0.90=1-0.8159=0.1841", "0.1841")))
A.append(part("(e)", "Suppose instead: \"What is the probability that the sample mean of 10 batteries is BETWEEN 85 and 95 minutes? Hint: area left of 0.45 is 0.6736.\"", wd("sample mean → σx̄ = σ/√n. \"between\" → two z-scores → bigger left area − smaller left area") + D(r"\sigma_{\bar x}=\frac{35}{\sqrt{10}}=11.07\qquad z=\frac{85-90}{11.07}=-0.45\qquad z=\frac{95-90}{11.07}=0.45") + D(r"\text{left of }0.45=0.6736\qquad \text{left of }-0.45=1-0.6736=0.3264") + last(r"P(85<\bar X<95)=0.6736-0.3264=0.3472", "0.3472")))
A.append(part("(f)", "Suppose instead the population is SKEWED (notes Ex. 5): \"Weight gain in pregnancy averages 30 lb with SD 12.9 lb and is skewed right. A sample of 35 underweight patients averages 36.2 lb. Does this suggest anything unusual?\"", wd("n = 35 ≥ 30 → the CLT makes x̄ approximately normal even though the population is skewed:") + D(r"\sigma_{\bar x}=\frac{12.9}{\sqrt{35}}=\frac{12.9}{5.9161}=2.1805\qquad z=\frac{36.2-30}{2.1805}=2.84\to\text{hint: left}=0.9977") + last(r"P(\bar X\ge 36.2)=1-0.9977=0.0023<0.05", "unusual") + say("Only 0.23% of samples of 35 would average 36.2 lb if underweight women gained like everyone else → unusual → they appear to gain more.")))
A.append(part("(g)", "Suppose instead the population is SKEWED and the sample is SMALL: \"Weight gain in pregnancy averages 30 lb with SD 12.9 lb and is skewed right. Only 10 underweight patients are sampled; they average 36.2 lb. Can you find the probability of this?\"", say("n = 10 &lt; 30 and the population is skewed right, so the shape of the sampling distribution of x̄ is unknown → the normal table cannot be used and the probability cannot be computed. (The CLT needs n ≥ 30 unless the population itself is normal; the batteries in the main question ARE normal, which is why n = 10 was fine in (c) and (d).)")))
A.append(part("(h)", "Suppose instead: \"What is the probability that the sample mean of 10 batteries is more than 5 minutes away from 90? Hint: area left of 0.45 is 0.6736.\"", wd("\"more than 5 away from 90\" = below 85 OR above 95 = the two tails = 1 − P(between 85 and 95)") + D(r"\sigma_{\bar x}=\frac{35}{\sqrt{10}}=11.07\qquad z=\frac{85-90}{11.07}=-0.45,\ \ z=\frac{95-90}{11.07}=0.45") + D(r"P(85<\bar X<95)=0.6736-(1-0.6736)=0.6736-0.3264=0.3472") + last(r"P(\text{more than 5 away})=1-0.3472=0.6528", "0.6528")))
A.append(part("(i)", "Suppose instead (backwards): \"What sample mean separates the top 5% of all samples of 10 batteries? Hint: z = 1.645 has area 0.95 to its left.\"", wd("top 5% → left area 0.95 → hint z = 1.645; sample mean → σx̄ = σ/√n") + last(r"\bar x=\mu+z\,\sigma_{\bar x}=90+1.645\left(\frac{35}{\sqrt{10}}\right)=90+1.645(11.07)=90+18.21=108.2", "108.2 minutes")))
A.append(part("(j)", "Suppose instead: \"What charge life separates the top 5% of INDIVIDUAL batteries? Hint: z = 1.645 has area 0.95 to its left.\"", wd("one battery → σ = 35 (no √n); top 5% → z = 1.645") + last(r"x=\mu+z\sigma=90+1.645(35)=90+57.58=147.6", "147.6 minutes")))
A.append(part("(k)", "Suppose instead: \"What sample mean separates the BOTTOM 5% of samples of 10 batteries? Hint: z = 1.645 has area 0.95 to its left.\"", wd("bottom 5% → left area 0.05 → z = −1.645 (minus sign); sample mean → σx̄ = σ/√n") + last(r"\bar x=90-1.645\left(\frac{35}{\sqrt{10}}\right)=90-1.645(11.07)=90-18.21=71.8", "71.8 minutes")))

# ---------------- Q2
A.append('<h2>Q2 (4 pts) — SAMPLING DISTRIBUTION OF THE SAMPLE PROPORTION p̂ (Ch 7.2)</h2>')
A.append(quote('"25% of adults report trouble sleeping. (a) n = 200: P(fewer than 20% report it)? (b) 62 of 200 college students report it — what might you conclude?"'))
A.append('<div class="spot"><b>SPOT IT:</b> a population PERCENT is given and the question asks what percent of a SAMPLE will have the trait → sample proportion p̂.</div>')
A.append(part("(a)", "P(fewer than 20% of 200 report trouble)", wd("p = 0.25, n = 200; check 200(0.25)(0.75) = 37.5 ≥ 10 ✓ (and 200 adults is under 5% of all adults) → normal") + D(r"\sigma_{\hat p}=\sqrt{\frac{0.25(0.75)}{200}}=\sqrt{%s}=%s" % (f"{p2*(1-p2)/n2:.7f}", f4(se2r))) + D(r"z=\frac{0.20-0.25}{%s}=\frac{-0.05}{%s}=%s\ \to\ \text{hint: left}=%s" % (f4(se2r), f4(se2r), f2(z2a), f4(p2a))) + last(r"P(\hat p<0.20)=%s" % f4(p2a), f4(p2a))))
A.append(part("(b)", "62 of 200 college students report trouble — conclude?", wd("turn the count into p̂ and find how unlikely it is under p = 0.25; p̂ = 0.31 is ABOVE 0.25 → upper tail → 1 − left area (rule + more examples: WHICH TAIL box, end of side B)") + D(r"\hat p=\frac{62}{200}=%s\qquad \sigma_{\hat p}=\sqrt{\frac{0.25(0.75)}{200}}=%s" % (f2(ph2b), f4(se2r))) + D(r"z=\frac{%s-0.25}{%s}=%s\ \to\ \text{hint: left}=%s" % (f2(ph2b), f4(se2r), f2(z2b), f4(L(z2b)))) + last(r"P(\hat p\ge %s)=1-%s=%s" % (f2(ph2b), f4(L(z2b)), f4(p2b)), f4(p2b)) + say(f"{f4(p2b)} &lt; 0.05 → unusual if college students were like all adults → college students appear MORE likely to have sleep problems than the general adult population.")))
A.append(part("(c)", "Suppose instead: \"What is the probability that MORE than 30% of the 200 adults report trouble? Hint: area left of 1.63 is 0.9484.\"", wd("p = 0.25, n = 200; check 200(0.25)(0.75) = 37.5 ≥ 10 → normal → σp̂ first. \"more than\" → 1 − left area") + D(r"\sigma_{\hat p}=\sqrt{\frac{0.25(0.75)}{200}}=\sqrt{0.0009375}=0.0306\qquad z=\frac{0.30-0.25}{0.0306}=\frac{0.05}{0.0306}=1.63") + last(r"P(\hat p>0.30)=1-0.9484=0.0516", "0.0516")))
A.append(part("(d)", "Suppose instead: \"What is the probability that BETWEEN 22% and 28% of the 200 adults report trouble? Hint: area left of 0.98 is 0.8365.\"", wd("p = 0.25, n = 200; check 200(0.25)(0.75) = 37.5 ≥ 10 → normal → σp̂ first. \"between\" → two z-scores → bigger left area − smaller left area") + D(r"\sigma_{\hat p}=\sqrt{\frac{0.25(0.75)}{200}}=0.0306\qquad z=\frac{0.22-0.25}{0.0306}=-0.98\qquad z=\frac{0.28-0.25}{0.0306}=0.98") + D(r"\text{left of }0.98=0.8365\qquad\text{left of }-0.98=1-0.8365=0.1635") + last(r"P(0.22<\hat p<0.28)=0.8365-0.1635=0.6730", "0.6730")))
A.append(part("(e)", "Suppose instead: \"Describe the sampling distribution of the sample proportion for samples of 200 adults.\"", say(f"p̂ is approximately normal because np(1 − p) = 200(0.25)(0.75) = 37.5 ≥ 10 and n ≤ 0.05N, with mean μp̂ = p = 0.25 and standard error σp̂ = √(0.25(0.75)/200) = {f4(se2r)}.") + watch("σp̂ uses the POPULATION p (0.25), not the sample p̂. As n grows: center stays p, σp̂ shrinks, shape → normal once np(1 − p) ≥ 10. If np(1 − p) &lt; 10: not normal, no z — but μp̂ = p and σp̂ still hold.")))

# ---------------- Q3
A.append('<h2>Q3 (12 pts) — CONFIDENCE INTERVAL FOR A PROPORTION p (Ch 8.1)</h2>')
A.append(quote('"512 of 1,850 adults got a flu vaccine. (a) point estimate (b) conditions (c) 95% CI, zα/2 = 1.96 (d) interpret (e) n for a 3% margin at 95%."'))
A.append('<div class="spot"><b>SPOT IT:</b> "x out of n people…" + "confidence interval for the proportion" + a zα/2 hint. (Words like test / hypotheses / α / sufficient evidence → Q5. "Does the interval support… / is it plausible that…" stays here: check whether the value is inside the interval.)</div>')
A.append(part("(a)", "point estimate", last(r"\hat p=\frac{x}{n}=\frac{512}{1850}=%s" % f4(ph3r), f4(ph3r))))
A.append(part("(b)", "verify the conditions", say(f"(1) The 1,850 adults are a random sample. (2) np̂(1 − p̂) = 1850({f4(ph3r)})({f4(1-ph3r)}) = {1850*ph3r*(1-ph3r):.1f} ≥ 10 ✓. (3) 1,850 is less than 5% of all adults (n ≤ 0.05N) ✓, so the observations are independent and p̂ is approximately normal.") + ans("all three conditions hold")))
A.append(part("(c)", "95% confidence interval (zα/2 = 1.96)", wd("SE → margin of error → subtract and add") + D(r"SE=\sqrt{\frac{\hat p(1-\hat p)}{n}}=\sqrt{\frac{%s(%s)}{1850}}=\sqrt{%s}=%s" % (f4(ph3r), f4(1-ph3r), f"{ph3r*(1-ph3r)/n3:.8f}", f4(se3r))) + D(r"E=z_{\alpha/2}\cdot SE=1.96(%s)=%s" % (f4(se3r), f4(E3))) + last(r"\hat p\pm E=%s\pm %s\ \Rightarrow\ (%s,\ %s)" % (f4(ph3r), f4(E3), f4(lo3), f4(hi3)), f"({f4(lo3)}, {f4(hi3)})")))
A.append(part("(d)", "interpret", say(f"We are 95% confident that the true proportion of all adults who received a flu vaccination in the past year is between {f4(lo3)} and {f4(hi3)} (about {100*lo3:.1f}% to {100*hi3:.1f}%).") + watch("do NOT say \"95% probability that p is in the interval\" or \"95% of adults\". 95% confidence = 95 of every 100 such intervals (repeated samples) would contain the true p. E = critical value × SE: shrinks as n grows, grows with the confidence level.")))
A.append(part("(e)", "sample size for E = 3% at 95%, using the sample as the prior estimate", D(r"\hat p=\frac{512}{1850}=%s\qquad n=\hat p(1-\hat p)\left(\frac{z_{\alpha/2}}{E}\right)^2=%s(%s)\left(\frac{1.96}{0.03}\right)^2" % (f4(ph3r), f4(ph3r), f4(1-ph3r))) + D(r"=%s(%s)=%s" % (f4(ph3r*(1-ph3r)), f"{(1.96/0.03)**2:.2f}", f"{nq3:.1f}")) + last(r"\text{round UP}\ \Rightarrow\ n=%d" % n3need, f"{n3need} adults") + watch(f"{nq3:.1f} rounds UP to {n3need}, never down (and never to the nearest).")))
A.append(part("(f)", "Suppose instead: \"No prior estimate of p is available. How large a sample is needed for a 3% margin of error at 95% confidence (zα/2 = 1.96)?\"", wd("no estimate → use 0.25 (the largest possible p̂(1 − p̂))") + last(r"n=0.25\left(\frac{1.96}{0.03}\right)^2=0.25(%s)=%s\to\text{round UP}\to %d" % (f"{(1.96/0.03)**2:.2f}", f"{n3none:.1f}", n3none_c), f"{n3none_c} adults")))
A.append(part("(g)", "Suppose instead (notes Ex. 4): \"An older survey found 10% vaccinated. How many adults are needed to estimate p within 2 percentage points with 90% confidence (zα/2 = 1.645)?\"", wd("prior estimate 0.10 → p̂(1 − p̂) = 0.10(0.90); E = 0.02; 90% → 1.645") + last(r"n=0.10(0.90)\left(\frac{1.645}{0.02}\right)^2=0.09(%s)=%s\to %d" % (f"{(1.645/0.02)**2:.2f}", f"{n3old:.1f}", n3old_c), f"{n3old_c} adults")))
A.append(part("(h)", "Suppose instead: \"Construct a 90% confidence interval for the proportion vaccinated (zα/2 = 1.645).\"", wd("same recipe from the start: p̂ → SE → E with the 90% z → p̂ ± E") + D(r"\hat p=\frac{512}{1850}=%s\qquad SE=\sqrt{\frac{%s(%s)}{1850}}=%s" % (f4(ph3r), f4(ph3r), f4(1-ph3r), f4(se3r))) + last(r"E=1.645(%s)=%s\Rightarrow %s\pm %s=(%s,\ %s)" % (f4(se3r), f4(E3_90), f4(ph3r), f4(E3_90), f4(round(ph3r-E3_90,4)), f4(round(ph3r+E3_90,4))), f"({f4(round(ph3r-E3_90,4))}, {f4(round(ph3r+E3_90,4))}) — narrower than 95%")))
A.append(part("(i)", "Suppose instead: \"Construct a 99% confidence interval for the proportion vaccinated (zα/2 = 2.575).\"", D(r"\hat p=\frac{512}{1850}=%s\qquad SE=\sqrt{\frac{%s(%s)}{1850}}=%s" % (f4(ph3r), f4(ph3r), f4(1-ph3r), f4(se3r))) + last(r"E=2.575(%s)=%s\Rightarrow %s\pm %s=(%s,\ %s)" % (f4(se3r), f4(E3_99), f4(ph3r), f4(E3_99), f4(round(ph3r-E3_99,4)), f4(round(ph3r+E3_99,4))), f"({f4(round(ph3r-E3_99,4))}, {f4(round(ph3r+E3_99,4))}) — wider than 95%") + wd("Higher confidence → bigger z → WIDER interval. Bigger n → smaller SE → NARROWER interval.")))
A.append(part("(j)", "Suppose instead: \"Does a 95% confidence interval (zα/2 = 1.96) support the claim that 30% of adults were vaccinated?\"", wd("build the interval from scratch, then ask: is 0.30 inside it?") + D(r"\hat p=\frac{512}{1850}=%s\qquad SE=\sqrt{\frac{%s(%s)}{1850}}=%s" % (f4(ph3r), f4(ph3r), f4(1-ph3r), f4(se3r))) + last(r"E=1.96(%s)=%s\Rightarrow %s\pm %s=(%s,\ %s)" % (f4(se3r), f4(E3), f4(ph3r), f4(E3), f4(lo3), f4(hi3)), "0.30 is outside → NOT supported at 95%") + say(f"0.30 is not inside ({f4(lo3)}, {f4(hi3)}) (it is above {f4(hi3)}), so the data do not support the claim that 30% of adults were vaccinated.")))
A.append(part("(k)", f"Suppose instead a finished interval is GIVEN: \"A 95% confidence interval for p is ({f4(lo3)}, {f4(hi3)}). Find the point estimate and the margin of error.\"", wd("p̂ = the middle of the interval, E = half the width") + last(r"\hat p=\frac{%s+%s}{2}=%s\qquad E=\frac{%s-%s}{2}=%s" % (f4(lo3), f4(hi3), f4(round((lo3+hi3)/2,4)), f4(hi3), f4(lo3), f4(round((hi3-lo3)/2,4))), f"p̂ = {f4(round((lo3+hi3)/2,4))} · E = {f4(round((hi3-lo3)/2,4))}")))
A.append(part("(l)", "Suppose instead a PERCENT is given instead of a count: \"27.7% of 1,850 adults were vaccinated. Construct a 95% confidence interval for p (zα/2 = 1.96).\"", wd("p̂ = 0.277 directly (no division); the condition check uses p̂: np̂(1 − p̂) = 1850(0.277)(0.723) = 370.5 ≥ 10 ✓") + D(r"SE=\sqrt{\frac{0.277(0.723)}{1850}}=\sqrt{0.0001083}=0.0104\qquad E=1.96(0.0104)=0.0204") + last(r"0.277\pm 0.0204\Rightarrow(0.2566,\ 0.2974)", "(0.2566, 0.2974)") + say("We are 95% confident that the true proportion of all adults who were vaccinated is between 0.2566 and 0.2974.")))

# ---------------- Q4
A.append('<h2>Q4 (8 pts) — CONFIDENCE INTERVAL FOR A MEAN μ, σ unknown → t (Ch 8.2)</h2>')
A.append(quote('"n = 48 employees: x̄ = 2.85 cups, s = 1.40. (a) conditions (b) 95% CI, df = 47, tα/2 ≈ 2.01 (c) interpret."'))
A.append('<div class="spot"><b>SPOT IT:</b> x̄, s and n are given + "confidence interval for the mean" + a tα/2 hint. (Words like test / hypotheses / α / sufficient evidence → Q6. "Is it reasonable that μ = …" stays here: is the value inside the interval?)</div>')
A.append(part("(a)", "assumptions / conditions", say("(1) The 48 employees are a simple random sample. (2) n = 48 ≥ 30, so by the Central Limit Theorem x̄ is approximately normal even if coffee consumption is not (no outliers assumed). (3) 48 is less than 5% of all office employees, so the observations are independent. σ is unknown, so we use the t-distribution with df = n − 1 = 47.") + watch("t vs z: z for proportions or when σ is KNOWN; t when σ is unknown and s is used (df = n − 1) — symmetric about 0, fatter tails than z, gets closer to z as n grows.")))
A.append(part("(b)", "95% CI (tα/2 = 2.01)", D(r"\frac{s}{\sqrt n}=\frac{1.40}{\sqrt{48}}=\frac{1.40}{6.9282}=%s" % f4(sem4r)) + D(r"E=t_{\alpha/2}\cdot\frac{s}{\sqrt n}=2.01(%s)=%s" % (f4(sem4r), f4(E4))) + last(r"\bar x\pm E=2.85\pm %s=(%s,\ %s)\ \Rightarrow\ (%s,\ %s)" % (f4(E4), f4(xb4-E4), f4(xb4+E4), f2(lo4), f2(hi4)), f"({f2(lo4)}, {f2(hi4)}) cups")))
A.append(part("(c)", "interpret", say(f"We are 95% confident that the mean number of cups of coffee per day for all office employees is between {f2(lo4)} and {f2(hi4)} cups.")))
A.append(part("(d)", "Suppose instead: \"Construct a 90% confidence interval for the mean (tα/2 ≈ 1.68).\"", wd("same recipe from the start: s/√n → E with the 90% t → x̄ ± E") + last(r"\frac{s}{\sqrt n}=\frac{1.40}{\sqrt{48}}=%s\qquad E=1.68(%s)=%s\Rightarrow 2.85\pm %s=(%s,\ %s)" % (f4(sem4r), f4(sem4r), f2(E4_90), f2(E4_90), f2(round(xb4-E4_90,2)), f2(round(xb4+E4_90,2))), f"({f2(round(xb4-E4_90,2))}, {f2(round(xb4+E4_90,2))}) — narrower than 95%")))
A.append(part("(e)", "Suppose instead: \"Construct a 99% confidence interval for the mean (tα/2 ≈ 2.68).\"", last(r"\frac{s}{\sqrt n}=\frac{1.40}{\sqrt{48}}=%s\qquad E=2.68(%s)=%s\Rightarrow 2.85\pm %s=(%s,\ %s)" % (f4(sem4r), f4(sem4r), f2(E4_99), f2(E4_99), f2(round(xb4-E4_99,2)), f2(round(xb4+E4_99,2))), f"({f2(round(xb4-E4_99,2))}, {f2(round(xb4+E4_99,2))}) — wider than 95%")))
A.append(part("(f)", "Suppose instead: \"Based on your 95% interval, is it reasonable to claim that office employees average 3 cups per day?\"", wd(f"build the interval: 2.85 ± 2.01(1.40/√48) = 2.85 ± {f4(E4)} = ({f2(lo4)}, {f2(hi4)}). Is 3 inside? yes") + ans("→ plausible / reasonable")))
A.append(part("(g)", "Suppose instead: \"…is it reasonable to claim they average 2 cups per day?\"", wd(f"build the interval: 2.85 ± 2.01(1.40/√48) = 2.85 ± {f4(E4)} = ({f2(lo4)}, {f2(hi4)}). Is 2 inside? no") + ans("→ not plausible at 95%")))
A.append(part("(h)", "Suppose instead: \"A random sample of only 15 employees is taken. What must be true for the interval to be valid?\"", say("n &lt; 30 → the CLT does not apply: we must assume the population is approximately normal with no outliers (normal probability plot roughly linear, boxplot without outliers); then the same formula with df = 14 and the printed t. Small AND clearly skewed → the t-interval is not appropriate.")))
A.append(part("(i)", "Suppose instead: \"The population standard deviation is KNOWN to be σ = 1.40 cups. Construct the 95% interval (zα/2 = 1.96).\"", wd("known σ → z instead of t, same steps: σ/√n → E → x̄ ± E") + last(r"\frac{\sigma}{\sqrt n}=\frac{1.40}{\sqrt{48}}=%s\qquad E=1.96(%s)=%s\Rightarrow 2.85\pm %s=(%s,\ %s)" % (f4(sem4r), f4(sem4r), f4(E4z), f4(E4z), f2(lo4z), f2(hi4z)), f"({f2(lo4z)}, {f2(hi4z)})") + say(f"Conditions: (1) the 48 employees are a simple random sample, (2) n = 48 ≥ 30 so x̄ is approximately normal by the CLT, (3) 48 is under 5% of all employees; σ is KNOWN, so use z (no df). We are 95% confident that the mean number of cups per day for all office employees is between {f2(lo4z)} and {f2(hi4z)}.")))
A.append(part("(j)", "Suppose instead RAW DATA are given: \"Six employees drank 3, 2, 4, 2, 3, 4 cups. Construct a 95% confidence interval for the mean (df = 5, tα/2 = 2.571).\"", wd("get x̄ and s first (TI-84: data in L1 → STAT → CALC → 1-Var Stats gives x̄ and Sx). By hand:") + D(r"\bar x=\frac{3+2+4+2+3+4}{6}=\frac{18}{6}=%s" % f2(xr)) + D(r"s=\sqrt{\frac{\sum(x-\bar x)^2}{n-1}}=\sqrt{\frac{0+1+1+1+0+1}{5}}=\sqrt{0.8}=%s" % f4(sr_r)) + last(r"E=t_{\alpha/2}\frac{s}{\sqrt n}=2.571\cdot\frac{%s}{\sqrt6}=2.571(%s)=%s\Rightarrow 3.00\pm %s=(%s,\ %s)" % (f4(sr_r), f4(semr), f4(Er), f4(Er), f2(lor), f2(hir)), f"({f2(lor)}, {f2(hir)}) cups") + say("n = 6 &lt; 30 → state that the population is approximately normal with no outliers.")))
A.append(part("(k)", "Suppose instead: \"How many employees must be sampled to estimate the mean within 0.25 cup with 95% confidence? Use s = 1.40 and zα/2 = 1.96.\"", last(r"n=\left(\frac{z_{\alpha/2}\,s}{E}\right)^2=\left(\frac{1.96(1.40)}{0.25}\right)^2=(%s)^2=%s\to %d" % (f"{1.96*s4/0.25:.3f}", f"{(1.96*s4/0.25)**2:.1f}", n4need), f"{n4need} employees")))

# ---------------- matched pairs
A.append('<h2>IF THEY ASK MATCHED PAIRS (dependent samples, Ch 10.2)</h2>')
A.append('<div class="spot"><b>SPOT IT:</b> the SAME people measured twice (before/after, dominant/non-dominant hand) or natural pairs → NOT Q8/Q9; work with the differences. Independent = sample 1 does not determine who is in sample 2; dependent = each subject in sample 1 is paired with one in sample 2. Classify (notes Ex. 3): lecture vs lab students → independent, qualitative → Q7 · 20 products priced at Amazon AND Walmart → dependent → here · alcohol vs placebo groups → independent, quantitative → Q8/Q9.</div>')
A.append(wd("Work with the DIFFERENCES d = first − second; then it is a one-sample t on the d's: " + M(r"\bar d,\ s_d,\quad t_0=\frac{\bar d}{s_d/\sqrt n},\ df=n-1;\quad CI:\ \bar d\pm t_{\alpha/2}\frac{s_d}{\sqrt n}") + ". Conditions: random sample or matched-pairs experiment; the data are paired; the DIFFERENCES approximately normal with no outliers (n &lt; 30) or n ≥ 30; n ≤ 0.05N."))
A.append(quote('"A weight-loss drug is tested on 5 people; weights before − after are 10, 5, 5, 15, 25 lb. (a) Does the drug reduce weight? α = 0.05, hint tα = 2.132 (df 4). (b) Give a 95% CI for the mean loss (tα/2 = 2.776)."'))
A.append(part("(a)", "Does the drug reduce weight? (α = 0.05, tα = 2.132)", D(r"\bar d=\frac{10+5+5+15+25}{5}=\frac{60}{5}=12\quad H_0:\ \mu_d=0\quad H_1:\ \mu_d>0\ (\text{weight down})") + D(r"s_d=\sqrt{\frac{\sum(d-\bar d)^2}{n-1}}=\sqrt{\frac{(-2)^2+(-7)^2+(-7)^2+3^2+13^2}{4}}=\sqrt{\frac{280}{4}}=\sqrt{70}=%s" % f4(sdd_r)) + last(r"t_0=\frac{\bar d}{s_d/\sqrt n}=\frac{12}{%s/\sqrt5}=\frac{12}{%s}=%s>2.132" % (f4(sdd_r), f4(semd_r), f2(tmp)), "reject H₀ — the drug reduces weight") + say("H₀: μd = 0 vs H₁: μd &gt; 0 (right-tailed; d = before − after, so \"reduces\" means d &gt; 0). Conditions as above (n = 5 &lt; 30 → the differences must be approximately normal, no outliers). Reject H₀: there is sufficient evidence at α = 0.05 that the drug reduces weight.")))
A.append(part("(b)", "95% confidence interval for the mean weight loss (tα/2 = 2.776)", D(r"\bar d=\frac{60}{5}=12\qquad s_d=\sqrt{70}=%s\qquad \frac{s_d}{\sqrt n}=\frac{%s}{\sqrt5}=%s" % (f4(sdd_r), f4(sdd_r), f4(semd_r))) + last(r"\bar d\pm t_{\alpha/2}\frac{s_d}{\sqrt n}=12\pm 2.776(%s)=12\pm %s\Rightarrow(%s,\ %s)" % (f4(semd_r), f2(Emp), f2(12-Emp), f2(12+Emp)), f"({f2(12-Emp)}, {f2(12+Emp)})") + say(f"We are 95% confident the mean weight loss is between {f2(12-Emp)} and {f2(12+Emp)} lb (0 is not inside — agrees with the test).")))
A.append(part("(c)", "Suppose instead the differences are defined d = after − before: \"−10, −5, −5, −15, −25. Does the drug reduce weight? α = 0.05, tα = 2.132.\"", wd("\"reduces\" now means d &lt; 0 → left-tailed; every sign flips, the decision does not") + D(r"\bar d=\frac{-10-5-5-15-25}{5}=\frac{-60}{5}=-12\qquad H_0:\ \mu_d=0\quad H_1:\ \mu_d<0") + D(r"s_d=\sqrt{\frac{2^2+7^2+7^2+(-3)^2+(-13)^2}{4}}=\sqrt{70}=%s" % f4(sdd_r)) + D(r"t_0=\frac{\bar d}{s_d/\sqrt n}=\frac{-12}{%s/\sqrt5}=\frac{-12}{%s}=-%s" % (f4(sdd_r), f4(semd_r), f2(tmp))) + last(r"-%s<-2.132" % f2(tmp), "reject H₀ — the drug reduces weight")))
A.append(part("(d)", "Suppose instead: \"Does the drug CHANGE weight? α = 0.05, hint tα/2 = 2.776 (df 4).\" (d = before − after: 10, 5, 5, 15, 25)", wd("\"change\" → two-tailed → compare |t₀| with tα/2") + D(r"\bar d=\frac{60}{5}=12\qquad s_d=\sqrt{\frac{4+49+49+9+169}{4}}=\sqrt{70}=%s" % f4(sdd_r)) + D(r"H_0:\ \mu_d=0\qquad H_1:\ \mu_d\ne 0\ (\text{two-tailed})") + last(r"t_0=\frac{12}{%s/\sqrt5}=\frac{12}{%s}=%s;\quad |%s|>2.776" % (f4(sdd_r), f4(semd_r), f2(tmp), f2(tmp)), "reject H₀ — the mean weight changed")))
A.append(watch("Two separate groups (treatment vs placebo) = independent → Q8/Q9. The same people twice, or matched twins = dependent → this box."))
A.append('<div class="spot" style="margin-top:2pt"><b>BACKUP z-TABLE</b> (only if a hint is missing) — area to the LEFT of z; for negative z use 1 − value; halfway between two entries → average them. 0.0→0.5000 · 0.1→0.5398 · 0.2→0.5793 · 0.3→0.6179 · 0.4→0.6554 · 0.5→0.6915 · 0.6→0.7257 · 0.7→0.7580 · 0.8→0.7881 · 0.9→0.8159 · 1.0→0.8413 · 1.1→0.8643 · 1.2→0.8849 · 1.3→0.9032 · 1.4→0.9192 · 1.5→0.9332 · 1.6→0.9452 · 1.7→0.9554 · 1.8→0.9641 · 1.9→0.9713 · 2.0→0.9772 · 2.1→0.9821 · 2.2→0.9861 · 2.3→0.9893 · 2.4→0.9918 · 2.5→0.9938 · 2.6→0.9953 · 2.7→0.9965 · 2.8→0.9974 · 2.9→0.9981 · 3.0→0.9987</div>')

# ============================================================ SIDE B
B = []
def dtab(rows):
    h = '<table class="num dt"><tr><th class="l">Group</th><th>n</th><th>x̄</th><th>s</th></tr>'
    for r in rows: h += '<tr><td class="l">%s</td><td>%s</td><td>%s</td><td>%s</td></tr>' % r
    return h + '</table>'
def qrow(text, tab): return '<div class="qrow"><div class="qb"><span class="q">%s</span></div>%s</div>' % (text, tab)
B.append('<div class="box">HYPOTHESIS TEST — the same 5 steps every time: ① H₀ (=) and H₁ (&lt;, &gt;, ≠) + name the tail ② α and the conditions (write and check them) ③ test statistic (formula → plug in → number) ④ decision: classical = compare with the printed critical value · P-value = compare the printed probability with α (P &lt; α → reject) ⑤ conclusion in context. "Reject H₀" = "there IS sufficient evidence for H₁"; "do not reject H₀" = "there is NOT sufficient evidence for H₁" — never "accept H₀". <b>P-value sentence:</b> "If H₀ were true (p = 0.42), the probability of a sample proportion of 0.36 or lower is 0.0174." <b>Type I error</b> = rejecting a true H₀ (convicting an innocent defendant), probability α; <b>Type II</b> = not rejecting a false H₀ (letting a guilty one go), probability β. <b>CI ↔ test:</b> a two-tailed test at α rejects H₀ exactly when the H₀ value is outside the (1 − α) interval.</div>')
B.append('<div class="hy"><b>HOW TO WRITE H₀ AND H₁ — they are NOT the same every time.</b> ① Parameter from the wording: percent / proportion → p; mean / average / amount → μ; two groups\' means → μ₁, μ₂ (or μA, μB); two groups\' percents → p₁, p₂; the same subjects twice (before / after) → μd. ② H₀ ALWAYS has "=" and the number the problem states or claims (p₀, μ₀); two groups → the "no difference" value: μ₁ = μ₂, p₁ = p₂, μd = 0. ③ H₁ takes its sign from the KEY WORD of the claim / question: more · higher · increased · exceeds · longer · above → &gt; (right tail) · less · lower · decreased · reduced · shorter · fewer · below → &lt; (left tail) · different · changed · differs · not equal · "should be … / recalibrate?" → ≠ (two tails). ④ Two groups: group 1 = the group written first in the subtraction (else listed first); the key word describes group 1 ("A shorter than B" → μA &lt; μB). ⑤ The tail fixes the rest: one tail → zα / tα and P = one tail area; two tails → zα/2 / tα/2 and P = 2 × tail area.</div>')
B.append('<table class="num hy2"><tr><th class="l">The question says…</th><th>H₀ (always =)</th><th>H₁ (from the key word)</th><th>tail</th></tr>'
 '<tr><td class="l">"42% claimed; believes the rate is LOWER"</td><td>p = 0.42</td><td>p &lt; 0.42</td><td>left</td></tr>'
 '<tr><td class="l">"mean is 2.0 cups; adults drink MORE"</td><td>μ = 2.0</td><td>μ &gt; 2.0</td><td>right</td></tr>'
 '<tr><td class="l">"should average 20.1 g; recalibrate?"</td><td>μ = 20.1</td><td>μ ≠ 20.1</td><td>two</td></tr>'
 '<tr><td class="l">"A and B have DIFFERENT mean times"</td><td>μA = μB</td><td>μA ≠ μB</td><td>two</td></tr>'
 '<tr><td class="l">"Program A is SHORTER than B"</td><td>μA = μB</td><td>μA &lt; μB</td><td>left</td></tr>'
 '<tr><td class="l">"support INCREASED; p₂₀₂₅ − p₂₀₂₁"</td><td>p₁ = p₂</td><td>p₁ &gt; p₂</td><td>right</td></tr>'
 '<tr><td class="l">"drug REDUCES weight; d = before − after"</td><td>μd = 0</td><td>μd &gt; 0</td><td>right</td></tr></table>')
B.append('<div class="rrs">' + rr_fig("left", 1.645, "LEFT-tailed H₁: &lt; · reject if z₀ &lt; −zα") + rr_fig("right", 1.645, "RIGHT-tailed H₁: &gt; · reject if z₀ &gt; zα") + rr_fig("two", 1.96, "TWO-tailed H₁: ≠ · reject if |z₀| &gt; zα/2") + '</div>')
B.append('<p class="small"><b>Critical values</b> (printed; you pick the tail): one-tailed α = 0.05 → 1.645 · two-tailed → ±1.96 · α = 0.01 → 2.33 / ±2.575 · α = 0.10 → 1.28 / ±1.645 (t: the printed tα or tα/2, df = n − 1). H₁ with &lt; uses the NEGATIVE value. <b>P-value from a hint</b> (left area of z₀): left-tailed = it · right-tailed = 1 − it · two-tailed = 2 × the smaller tail.</p>')

# ---------------- Q5
B.append('<h2>Q5 (10 pts) — ONE-SAMPLE z-TEST FOR A PROPORTION (Ch 9.2)</h2>')
B.append(quote('"Nationally p₀ = 0.42. Is the county rate LOWER? n = 300, x = 108, α = 0.05. (a) hypotheses + type (b) assumptions (c) z (d) decision, zα = 1.645 (e) conclusion."'))
B.append('<div class="spot"><b>SPOT IT:</b> a claimed or national PERCENT p₀, a sample count x of n, α, a zα hint, and words like "believes it is lower / higher / different", "test", "evidence".</div>')
B.append(part("(a)", "hypotheses and type of test", last(r"H_0:\ p=0.42\qquad H_1:\ p<0.42", "left-tailed") + say("H₀: p = 0.42 vs H₁: p &lt; 0.42; \"lower than\" → a left-tailed one-sample z-test for a population proportion.")))
B.append(part("(b)", "assumptions", say(f"(1) The 300 adults are a random sample from the county. (2) np₀(1 − p₀) = 300(0.42)(0.58) = {300*0.42*0.58:.2f} ≥ 10 ✓. (3) 300 is less than 5% of the county's adults (n ≤ 0.05N) ✓ → the z-test is valid.")))
B.append(part("(c)", "test statistic", wd("the SE of a TEST uses p₀ = 0.42 (the claimed value), not p̂") + D(r"\hat p=\frac{x}{n}=\frac{108}{300}=%s\qquad SE=\sqrt{\frac{p_0(1-p_0)}{n}}=\sqrt{\frac{0.42(0.58)}{300}}=\sqrt{%s}=%s" % (f2(ph5), f"{0.42*0.58/300:.6f}", f4(se5r))) + last(r"z_0=\frac{\hat p-p_0}{SE}=\frac{%s-0.42}{%s}=\frac{-0.06}{%s}=%s" % (f2(ph5), f4(se5r), f4(se5r), f2(z5)), f"z₀ = {f2(z5)}")))
B.append(part("(d)", "critical value approach (zα = 1.645)", wd("left-tailed → the critical value is NEGATIVE: −1.645; rejection region z &lt; −1.645") + last(r"z_0=%s<-1.645\ \Rightarrow\ \text{in the rejection region}" % f2(z5), "reject H₀")))
B.append(part("(e)", "conclusion", say("Reject H₀. There is sufficient evidence at the α = 0.05 level of significance to conclude that the flu vaccination rate in this county is lower than the national rate of 42%.")))
B.append(part("(f)", "Suppose instead: \"Use the P-value approach to decide. Hint: the area to the left of z = −2.11 is 0.0174.\"", wd("H₁: p &lt; 0.42 (left-tailed) → P-value = the area to the LEFT of z₀ = the hint") + D(r"\hat p=\frac{108}{300}=%s\qquad SE=\sqrt{\frac{0.42(0.58)}{300}}=%s\qquad z_0=\frac{%s-0.42}{%s}=%s" % (f2(ph5), f4(se5r), f2(ph5), f4(se5r), f2(z5))) + last(r"P\text{-value}=%s<\alpha=0.05" % f4(pv5), "reject H₀ (same conclusion as (e))")))
B.append(part("(g)", "Suppose instead: \"A county official believes the vaccination rate is HIGHER than the national 42%. n = 300, x = 108. Test at α = 0.05 (zα = 1.645; the area left of z = −2.11 is 0.0174).\"", wd("\"higher\" → right-tailed → reject only if z₀ &gt; +1.645") + D(r"H_0:\ p=0.42\quad H_1:\ p>0.42\quad \hat p=\frac{108}{300}=%s\quad SE=\sqrt{\frac{0.42(0.58)}{300}}=%s" % (f2(ph5), f4(se5r))) + D(r"z_0=\frac{%s-0.42}{%s}=%s" % (f2(ph5), f4(se5r), f2(z5))) + last(r"\text{reject if } z_0>1.645:\ %s\text{ is not}" % f2(z5), "do not reject H₀") + say(f"There is not sufficient evidence at α = 0.05 to conclude that the county vaccination rate is higher than 42%. (P-value: right tail = 1 − {f4(pv5)} = {f4(1-pv5)} &gt; 0.05 → same.)")))
B.append(part("(h)", "Suppose instead: \"…believes the county rate DIFFERS from the national 42%. n = 300, x = 108. Test at α = 0.05 (zα/2 = 1.96).\"", wd("\"differs\" → two-tailed → compare |z₀| with zα/2 = 1.96") + D(r"H_0:\ p=0.42\quad H_1:\ p\ne 0.42\quad \hat p=\frac{108}{300}=%s\quad SE=\sqrt{\frac{0.42(0.58)}{300}}=%s" % (f2(ph5), f4(se5r))) + D(r"z_0=\frac{%s-0.42}{%s}=%s" % (f2(ph5), f4(se5r), f2(z5))) + last(r"\text{reject if } |z_0|>1.96:\ |%s|=%s>1.96" % (f2(z5), f2(abs(z5))), "reject H₀") + say(f"There is sufficient evidence at α = 0.05 to conclude that the county vaccination rate differs from 42%. (P-value version: P = 2({f4(pv5)}) = {f4(2*pv5)} &lt; 0.05 → same.)")))
B.append(part("(i)", "Also asked, for the original left-tailed test (H₁: p &lt; 0.42): \"Describe a Type I error and a Type II error in the context of this study.\"", say("Type I (probability α = 0.05): concluding the county's rate is lower than 42% when it is not. Type II: not rejecting H₀ (finding no evidence the rate is below 42%) when the county rate really is lower. After REJECTING only a Type I error is possible; after NOT rejecting only a Type II.")))

# ---------------- Q6
B.append('<h2>Q6 (10 pts) — ONE-SAMPLE t-TEST FOR A MEAN (Ch 9.3)</h2>')
B.append(quote('"Guideline 2.0 L of water/day. Do adults drink LESS? n = 64, x̄ = 1.85, s = 0.55, α = 0.05. (a) hypotheses (b) assumptions (c) t (d) decision, tα ≈ −1.67 (e) conclusion."'))
B.append('<div class="spot"><b>SPOT IT:</b> a claimed MEAN μ₀, then x̄, s, n, α and a tα hint, with "less / more / different than".</div>')
B.append(part("(a)", "hypotheses", last(r"H_0:\ \mu=2.0\qquad H_1:\ \mu<2.0", "left-tailed") + say("\"less than the recommended 2.0 liters\" → H₁: μ &lt; 2.0.")))
B.append(part("(b)", "assumptions", say("(1) The 64 adults are a random sample. (2) n = 64 ≥ 30, so x̄ is approximately normal by the CLT (no outliers assumed). (3) 64 adults is under 5% of all adults → independent. σ unknown → one-sample t-test with df = 63.")))
B.append(part("(c)", "test statistic", D(r"\frac{s}{\sqrt n}=\frac{0.55}{\sqrt{64}}=\frac{0.55}{8}=%s" % f"{sem6:.5f}") + last(r"t_0=\frac{\bar x-\mu_0}{s/\sqrt n}=\frac{1.85-2.0}{%s}=\frac{-0.15}{%s}=%s" % (f"{sem6:.5f}", f"{sem6:.5f}", f2(t6)), f"t₀ = {f2(t6)}")))
B.append(part("(d)", "critical value decision (tα ≈ −1.67, df = 63)", wd("left-tailed → rejection region t &lt; −1.67") + last(r"t_0=%s<-1.67" % f2(t6), "reject H₀")))
B.append(part("(e)", "conclusion", say("Reject H₀. There is sufficient evidence at α = 0.05 to conclude that adults drink less than 2.0 liters of water per day on average.")))
B.append(part("(f)", "Suppose instead: \"A researcher claims adults drink MORE than 2.0 L per day. n = 64, x̄ = 1.85, s = 0.55. Test at α = 0.05 (tα ≈ 1.67).\"", wd("\"more\" → right-tailed → reject only if t₀ &gt; +1.67") + D(r"H_0:\ \mu=2.0\quad H_1:\ \mu>2.0\quad \frac{s}{\sqrt n}=\frac{0.55}{\sqrt{64}}=%s\quad t_0=\frac{1.85-2.0}{%s}=%s" % (f"{sem6:.5f}", f"{sem6:.5f}", f2(t6))) + last(r"\text{reject if } t_0>1.67:\ %s\text{ is not}" % f2(t6), "do not reject H₀") + say("There is not sufficient evidence at α = 0.05 to conclude that adults drink more than 2.0 L per day.")))
B.append(part("(g)", "Suppose instead: \"…claims the mean amount DIFFERS from 2.0 L. n = 64, x̄ = 1.85, s = 0.55. Test at α = 0.05 (tα/2 ≈ 2.00).\"", wd("\"differs\" → two-tailed → compare |t₀| with tα/2 = 2.00") + D(r"H_0:\ \mu=2.0\quad H_1:\ \mu\ne 2.0\quad \frac{s}{\sqrt n}=\frac{0.55}{\sqrt{64}}=%s\quad t_0=\frac{1.85-2.0}{%s}=%s" % (f"{sem6:.5f}", f"{sem6:.5f}", f2(t6))) + last(r"\text{reject if } |t_0|>2.00:\ |%s|=%s>2.00" % (f2(t6), f2(abs(t6))), "reject H₀") + say("There is sufficient evidence at α = 0.05 to conclude that the mean amount adults drink differs from 2.0 L per day.")))
B.append(part("(h)", "Suppose instead: \"Use the P-value approach for the original test (do adults drink LESS than 2.0 L? n = 64, x̄ = 1.85, s = 0.55, α = 0.05). Hint: P(T &lt; −2.18) = 0.0165 with df = 63.\"", wd("H₀: μ = 2.0, H₁: μ &lt; 2.0 (left-tailed) → P-value = area to the LEFT of t₀ = the hint") + D(r"\frac{s}{\sqrt n}=\frac{0.55}{\sqrt{64}}=%s\qquad t_0=\frac{1.85-2.0}{%s}=%s" % (f"{sem6:.5f}", f"{sem6:.5f}", f2(t6))) + last(r"P\text{-value}=P(T<%s)=0.0165<0.05" % f2(t6), "reject H₀") + say("Reject H₀. There is sufficient evidence at α = 0.05 that adults drink less than 2.0 L of water per day (same conclusion as (e)).")))
B.append(part("(i)", "Suppose instead: \"Only 12 adults were sampled. What extra condition is needed?\"", say("n = 12 &lt; 30: the population must be approximately normal with no outliers; then the same t formula with df = 11 (small-sample method worked in (i), which has df = 10).")))
B.append(part("(j)", "Suppose instead: \"The population standard deviation is KNOWN to be σ = 0.55 L. n = 64, x̄ = 1.85. Test at α = 0.05 (zα = 1.645).\"", wd("σ KNOWN → z instead of t: same steps, z critical value") + D(r"H_0:\ \mu=2.0\qquad H_1:\ \mu<2.0\qquad \frac{\sigma}{\sqrt n}=\frac{0.55}{\sqrt{64}}=0.06875") + last(r"z_0=\frac{\bar x-\mu_0}{\sigma/\sqrt n}=\frac{1.85-2.0}{0.06875}=\frac{-0.15}{0.06875}=-2.18<-1.645", "reject H₀ (same conclusion as (e))")))
B.append(part("(k)", "Suppose instead a HUGE sample: \"μ₀ = 29.3 minutes; n = 2500, x̄ = 29.0, s = 8.5. Is the mean LESS? α = 0.05 (tα = −1.645). Is the result practically important?\"", last(r"H_1:\ \mu<29.3;\quad t_0=\frac{29.0-29.3}{8.5/\sqrt{2500}}=\frac{-0.3}{0.17}=-1.76<-1.645", "reject H₀") + say("Reject H₀: there is sufficient evidence at α = 0.05 that the mean is less than 29.3 minutes. Yet 0.3 minutes is meaningless in practice: the huge n made a tiny difference significant. Significant ≠ practically important.")))

# ---------------- Q7
B.append('<h2>Q7 (8 pts) — TWO PROPORTIONS: CI for p₁ − p₂ (Ch 10.1)</h2>')
B.append(quote('"2021: 420 of 600 support remote work; 2025: 495 of 700. (a) conditions (b) 90% CI for p₂₀₂₅ − p₂₀₂₁, zα/2 = 1.645 (c) interpret."'))
B.append('<div class="spot"><b>SPOT IT:</b> TWO groups, each "x of n" (percents) → two proportions. "confidence interval" → (a)–(c); "test / changed / increased / is it greater" → (e)–(f).</div>')
B.append(part("(a)", "conditions", say(f"First p̂₂₀₂₅ = 495/700 = {f4(ph7a)} and p̂₂₀₂₁ = 420/600 = 0.7000. (1) The two surveys are independent random samples. (2) n₁p̂₁(1 − p̂₁) = 700({f4(ph7a)})({f4(1-ph7a)}) = {n7a*ph7a*(1-ph7a):.1f} ≥ 10 and n₂p̂₂(1 − p̂₂) = 600(0.70)(0.30) = {n7b*ph7b*(1-ph7b):.0f} ≥ 10 ✓. (3) Each sample is under 5% of all adults ✓.")))
B.append(part("(b)", "90% CI for p₂₀₂₅ − p₂₀₂₁ (zα/2 = 1.645)", wd("group 1 = the group named FIRST in the subtraction the question writes (p₂₀₂₅ − p₂₀₂₁ → 2025 is group 1 even though 2021 is listed first); swapping only flips the signs") + D(r"\hat p_{2025}=\frac{495}{700}=%s\qquad \hat p_{2021}=\frac{420}{600}=%s\qquad \hat p_1-\hat p_2=%s" % (f4(ph7a), f4(ph7b), f4(d7))) + D(r"SE=\sqrt{\frac{\hat p_1(1-\hat p_1)}{n_1}+\frac{\hat p_2(1-\hat p_2)}{n_2}}=\sqrt{\frac{%s(%s)}{700}+\frac{0.70(0.30)}{600}}" % (f4(ph7a), f4(1-ph7a))) + D(r"=\sqrt{%s+%s}=\sqrt{%s}=%s" % (f"{ph7a*(1-ph7a)/n7a:.7f}", f"{ph7b*(1-ph7b)/n7b:.7f}", f"{ph7a*(1-ph7a)/n7a + ph7b*(1-ph7b)/n7b:.7f}", f4(se7r))) + D(r"E=z_{\alpha/2}\cdot SE=1.645(%s)=%s" % (f4(se7r), f4(E7))) + last(r"%s\pm %s\ \Rightarrow\ (%s,\ %s)" % (f4(d7), f4(E7), f4(lo7), f4(hi7)), f"({f4(lo7)}, {f4(hi7)})")))
B.append(part("(c)", "interpret", say(f"We are 90% confident that the difference in the proportion of adults supporting remote work (2025 minus 2021) is between {f4(lo7)} and {f4(hi7)}. Because the interval contains 0, there is no significant difference between the two years.")))
B.append(part("(d)", "Suppose instead the interval does NOT contain 0: \"2025: 525 of 700 support; 2021: 420 of 600. 90% CI for p₂₀₂₅ − p₂₀₂₁ (zα/2 = 1.645); interpret.\"", wd("no 0 inside → the difference IS significant; the SIGN gives the direction: all positive → group 1 (2025) is HIGHER, all negative → group 1 is LOWER") + D(r"\hat p_{2025}=\frac{525}{700}=0.7500\qquad \hat p_{2021}=\frac{420}{600}=0.7000\qquad \hat p_1-\hat p_2=0.0500") + D(r"SE=\sqrt{\frac{0.75(0.25)}{700}+\frac{0.70(0.30)}{600}}=0.0249\qquad E=1.645(0.0249)=0.0410") + last(r"0.0500\pm 0.0410\ \Rightarrow\ (0.0090,\ 0.0910)", "(0.0090, 0.0910)") + say("We are 90% confident that the difference in the proportion of adults supporting remote work (2025 minus 2021) is between 0.0090 and 0.0910. Because the interval does not contain 0 and lies entirely above 0, there is a significant difference: the proportion supporting remote work is higher in 2025 than in 2021. [If it were entirely below 0, e.g. (−0.0910, −0.0090): \"…lies entirely below 0, so there is a significant difference: the proportion is LOWER in 2025 than in 2021.\"]")))
B.append(part("(e)", "Suppose instead: \"At α = 0.10, test whether support for remote work CHANGED between 2021 and 2025. Hint zα/2 = 1.645.\"", wd("\"changed\" → two-tailed; the TEST pools the two samples for the SE (the CI does not)") + D(r"H_0:\ p_1=p_2\qquad H_1:\ p_1\ne p_2\qquad \hat p_1=\frac{495}{700}=%s\quad \hat p_2=\frac{420}{600}=%s" % (f4(ph7a), f4(ph7b))) + D(r"\text{pooled }\hat p=\frac{x_1+x_2}{n_1+n_2}=\frac{495+420}{700+600}=\frac{915}{1300}=%s" % f4(pp7)) + D(r"SE=\sqrt{\hat p(1-\hat p)\left(\tfrac{1}{n_1}+\tfrac{1}{n_2}\right)}=\sqrt{%s(%s)\left(\tfrac{1}{700}+\tfrac{1}{600}\right)}=\sqrt{%s}=%s" % (f4(pp7), f4(1-pp7), f"{pp7*(1-pp7)*(1/n7a+1/n7b):.7f}", f4(sep7r))) + last(r"z_0=\frac{\hat p_1-\hat p_2}{SE}=\frac{%s-%s}{%s}=\frac{%s}{%s}=%s;\quad |%s|<1.645" % (f4(ph7a), f4(ph7b), f4(sep7r), f4(d7), f4(sep7r), f2(z7), f2(z7)), "do not reject H₀") + say("There is not sufficient evidence at α = 0.10 that support for remote work changed between 2021 and 2025. (P-value version: hint left of 0.28 = 0.6103 → two-tailed P = 2(1 − 0.6103) = 0.7794 &gt; 0.10 → same.)")))
B.append(part("(f)", "Suppose instead: \"At α = 0.10, test whether support for remote work INCREASED from 2021 to 2025. Hint zα = 1.28; the area left of z = 0.28 is 0.6103.\"", wd("\"increased\" → right-tailed (2025 is group 1) → reject only if z₀ &gt; 1.28; pooled SE again") + D(r"H_0:\ p_1=p_2\qquad H_1:\ p_1>p_2\qquad \hat p_1=\frac{495}{700}=%s\quad \hat p_2=\frac{420}{600}=%s" % (f4(ph7a), f4(ph7b))) + D(r"\text{pooled }\hat p=\frac{495+420}{700+600}=\frac{915}{1300}=%s" % f4(pp7)) + D(r"SE=\sqrt{%s(%s)\left(\tfrac{1}{700}+\tfrac{1}{600}\right)}=%s\qquad z_0=\frac{%s-%s}{%s}=%s" % (f4(pp7), f4(1-pp7), f4(sep7r), f4(ph7a), f4(ph7b), f4(sep7r), f2(z7))) + last(r"\text{reject if } z_0>1.28:\ %s\text{ is not}" % f2(z7), "do not reject H₀") + say("There is not sufficient evidence at α = 0.10 that support for remote work increased. (P-value: area right of 0.28 = 1 − 0.6103 = 0.3897 &gt; 0.10 → same.)")))

# ---------------- Q8
B.append('<h2>Q8 (10 pts) — TWO INDEPENDENT MEANS: t-TEST (Ch 10.3)</h2>')
B.append(qrow('"Two physical therapy programs after knee surgery; recovery time in days. Independent samples, normality OK. At α = 0.05, test the claim that the two programs have DIFFERENT mean recovery times. (a) hypotheses (b) t (c) decision, df ≈ 26, tα/2 = 2.06 (d) conclusion."', dtab([("Program A", 16, 28.4, 5.6), ("Program B", 14, 33.1, 6.2)])))
B.append('<div class="spot"><b>SPOT IT:</b> TWO independent groups in a TABLE (one row per group; columns n = size, x̄ = mean, s = SD) + "test / claim / different" → two-sample t-test. Group 1 = the row listed first (A) unless the question writes μB − μA. Which H₁? → table at the end of side B.</div>')
B.append(part("(a)", "hypotheses", last(r"H_0:\ \mu_A=\mu_B\qquad H_1:\ \mu_A\ne\mu_B", "two-tailed")))
B.append(part("(b)", "test statistic", D(r"\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}=\frac{5.6^2}{16}+\frac{6.2^2}{14}=\frac{31.36}{16}+\frac{38.44}{14}=%s+%s=%s" % (f4(sA**2/nA), f4(sB**2/nB), f4(v8))) + last(r"t_0=\frac{\bar x_A-\bar x_B}{\sqrt{%s}}=\frac{28.4-33.1}{%s}=\frac{-4.7}{%s}=%s" % (f4(v8), f4(se8r), f4(se8r), f2(t8)), f"t₀ = {f2(t8)}")))
B.append(part("(c)", "classical decision (df ≈ 26, tα/2 = 2.06)", wd("two-tailed → rejection region t &lt; −2.06 or t &gt; 2.06. df: use the printed df; none printed → the smaller of n₁ − 1 and n₂ − 1") + last(r"|t_0|=%s>2.06" % f2(abs(t8)), "reject H₀")))
B.append(part("(d)", "conclusion", say("Reject H₀. There is sufficient evidence at α = 0.05 that the two physical therapy programs have different mean recovery times (Program A's sample mean is lower).")))
B.append(part("(e)", "Suppose instead the claim is one-sided: \"Test whether Program A has a SHORTER mean recovery time than Program B (α = 0.05, hint tα = 1.71, df 26).\"", wd("\"shorter\" → H₁: μA &lt; μB (left-tailed) → reject if t₀ &lt; −1.71") + D(r"H_0:\ \mu_A=\mu_B\qquad H_1:\ \mu_A<\mu_B\ (\text{left-tailed})") + D(r"SE=\sqrt{\frac{5.6^2}{16}+\frac{6.2^2}{14}}=\sqrt{%s+%s}=\sqrt{%s}=%s" % (f4(sA**2/nA), f4(sB**2/nB), f4(v8), f4(se8r))) + D(r"t_0=\frac{28.4-33.1}{%s}=\frac{-4.7}{%s}=%s" % (f4(se8r), f4(se8r), f2(t8))) + last(r"%s<-1.71" % f2(t8), "reject H₀") + say("There is sufficient evidence at α = 0.05 that Program A has a shorter mean recovery time than Program B.")))
B.append(part("(f)", "Suppose instead: \"Test whether Program A has a LONGER mean recovery time than Program B (α = 0.05, hint tα = 1.71, df 26).\"", wd("\"longer\" → H₁: μA &gt; μB (right-tailed) → reject only if t₀ &gt; +1.71") + D(r"H_0:\ \mu_A=\mu_B\qquad H_1:\ \mu_A>\mu_B\ (\text{right-tailed})") + D(r"SE=\sqrt{\frac{5.6^2}{16}+\frac{6.2^2}{14}}=%s\qquad t_0=\frac{28.4-33.1}{%s}=%s" % (f4(se8r), f4(se8r), f2(t8))) + last(r"\text{reject if } t_0>1.71:\ %s\text{ is not}" % f2(t8), "do not reject H₀") + say("There is not sufficient evidence at α = 0.05 that Program A has a longer mean recovery time than Program B.")))
B.append(part("(g)", "Suppose instead: \"Use the P-value approach for the two-tailed test (different mean times). Hint: P(T &lt; −2.17) = 0.0197 with df = 26.\"", wd("H₀: μA = μB, H₁: μA ≠ μB; two-tailed → P-value = 2 × the tail area of t₀") + D(r"H_1:\ \mu_A\ne\mu_B\quad SE=\sqrt{\frac{5.6^2}{16}+\frac{6.2^2}{14}}=%s\quad t_0=\frac{28.4-33.1}{%s}=%s" % (f4(se8r), f4(se8r), f2(t8))) + last(r"P\text{-value}=2(0.0197)=0.0394<0.05", "reject H₀ (same conclusion as (d))")))
B.append(part("(h)", "Suppose instead: \"Construct and interpret a 95% confidence interval for μA − μB (hint tα/2 = 2.06).\"", D(r"\bar x_A-\bar x_B=28.4-33.1=-4.7\qquad SE=\sqrt{\frac{5.6^2}{16}+\frac{6.2^2}{14}}=%s" % f4(se8r)) + D(r"E=t_{\alpha/2}\cdot SE=2.06(%s)=%s" % (f4(se8r), f2(E8))) + last(r"(\bar x_A-\bar x_B)\pm E=-4.7\pm %s\Rightarrow(%s,\ %s)" % (f2(E8), f2(lo8), f2(hi8)), f"({f2(lo8)}, {f2(hi8)}) days") + say(f"We are 95% confident that the mean recovery time for Program A is between {f2(abs(hi8))} and {f2(abs(lo8))} days shorter than for Program B; the interval does not contain 0, consistent with rejecting H₀.")))

# ---------------- Q9
B.append('<h2>Q9 (8 pts) — TWO INDEPENDENT MEANS: CI for μ₁ − μ₂ (Ch 10.3)</h2>')
B.append(qrow('"Two diets; cholesterol reduction (mg/dL). Independent samples, approximately normal. Construct and interpret a 95% CI for μ₁ − μ₂; df ≈ 63, tα/2 = 2.00. (a) point estimate x̄₁ − x̄₂ (b) interval (c) interpret."', dtab([("Diet A", 35, 18.6, 7.4), ("Diet B", 30, 13.2, 6.8)])))
B.append('<div class="spot"><b>SPOT IT:</b> the same TABLE layout + "confidence interval for the difference of means" → CI, no hypotheses. Diet A = group 1 (listed first).</div>')
B.append(part("(a)", "point estimate", last(r"\bar x_1-\bar x_2=18.6-13.2=%s" % f"{d9:g}", f"{d9:g}")))
B.append(part("(b)", "95% CI (tα/2 = 2.00)", D(r"SE=\sqrt{\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}}=\sqrt{\frac{7.4^2}{35}+\frac{6.8^2}{30}}=\sqrt{\frac{54.76}{35}+\frac{46.24}{30}}") + D(r"=\sqrt{%s+%s}=\sqrt{%s}=%s" % (f4(s9a**2/n9a), f4(s9b**2/n9b), f4(v9), f4(se9r))) + D(r"E=2.00(%s)=%s" % (f4(se9r), f2(E9))) + last(r"%s\pm %s\ \Rightarrow\ (%s,\ %s)" % (f"{d9:g}", f2(E9), f2(lo9), f2(hi9)), f"({f2(lo9)}, {f2(hi9)})")))
B.append(part("(c)", "interpret", say(f"We are 95% confident that the mean cholesterol reduction with Diet A exceeds that with Diet B by between {f2(lo9)} and {f2(hi9)} points. The interval is entirely positive, so Diet A produces a larger mean reduction.")))
B.append(part("(d)", "Suppose instead: \"Test at α = 0.05 whether Diet A produces a GREATER mean reduction than Diet B (hint tα = 1.67).\"", wd("\"greater\" → H₁: μ₁ &gt; μ₂ (right-tailed) → reject if t₀ &gt; 1.67") + D(r"H_0:\ \mu_1=\mu_2\quad H_1:\ \mu_1>\mu_2\quad SE=\sqrt{\frac{7.4^2}{35}+\frac{6.8^2}{30}}=\sqrt{%s+%s}=%s" % (f4(s9a**2/n9a), f4(s9b**2/n9b), f4(se9r))) + last(r"t_0=\frac{\bar x_1-\bar x_2}{SE}=\frac{18.6-13.2}{%s}=\frac{5.4}{%s}=%s>1.67" % (f4(se9r), f4(se9r), f2(t9)), "reject H₀") + say("There is sufficient evidence at α = 0.05 that Diet A produces a greater mean cholesterol reduction than Diet B.")))
B.append(part("(e)", "Suppose instead: \"Test at α = 0.05 whether the two diets DIFFER in mean reduction (hint tα/2 = 2.00).\"", wd("\"differ\" → H₁: μ₁ ≠ μ₂ (two-tailed) → reject if |t₀| &gt; 2.00") + D(r"H_0:\ \mu_1=\mu_2\qquad H_1:\ \mu_1\ne\mu_2\ (\text{two-tailed})") + D(r"SE=\sqrt{\frac{7.4^2}{35}+\frac{6.8^2}{30}}=%s\qquad t_0=\frac{18.6-13.2}{%s}=%s" % (f4(se9r), f4(se9r), f2(t9))) + last(r"|t_0|=%s>2.00" % f2(t9), "reject H₀") + say("There is sufficient evidence at α = 0.05 that the mean cholesterol reductions of the two diets differ.")))
B.append('<h2>WHICH TAIL? — "what might you conclude" / "is this unusual" (Q1, Q2)</h2>')
B.append('<div class="spot"><b>RULE:</b> compare your p̂ (or x̄) with the claimed p (or μ). ABOVE → upper tail → P(p̂ ≥ …) = 1 − (left area from the hint). BELOW → lower tail → P(p̂ ≤ …) = the left area as is. If the hint gives the area to the RIGHT, it is the reverse. Negative z goes with BELOW. Under 0.05 → unusual → the group differs (MORE likely if above, LESS likely if below); otherwise no evidence of a difference.</div>')
B.append(part("(a)", "BELOW → keep the hint: \"40% of adults have a gym membership. 85 of 250 nurses do. What might you conclude? Hint: area left of z = −1.94 is 0.0262.\"", D(r"\hat p=\frac{85}{250}=0.34<0.40\ (\text{below})\qquad \sigma_{\hat p}=\sqrt{\frac{0.40(0.60)}{250}}=0.0310") + last(r"z=\frac{0.34-0.40}{0.0310}=-1.94\to P(\hat p\le 0.34)=\text{left of }-1.94=0.0262<0.05", "unusual → nurses LESS likely")))
B.append(part("(b)", "ABOVE → 1 − hint: \"12% of people are left-handed. 64 of 400 art students are. Conclude? Hint: area left of z = 2.47 is 0.9932.\"", D(r"\hat p=\frac{64}{400}=0.16>0.12\ (\text{above})\qquad \sigma_{\hat p}=\sqrt{\frac{0.12(0.88)}{400}}=0.0162") + last(r"z=\frac{0.16-0.12}{0.0162}=2.47\to P(\hat p\ge 0.16)=1-0.9932=0.0068<0.05", "unusual → art students MORE likely")))
B.append(part("(c)", "ABOVE but hint given as a RIGHT area: \"25% of adults report sleep trouble. 63 of 200 shift workers do. Conclude? Hint: area to the RIGHT of z = 2.12 is 0.0170.\"", D(r"\hat p=\frac{63}{200}=0.315>0.25\ (\text{above})\qquad \sigma_{\hat p}=\sqrt{\frac{0.25(0.75)}{200}}=0.0306") + last(r"z=\frac{0.315-0.25}{0.0306}=2.12\to P(\hat p\ge 0.315)=\text{right area}=0.0170\ (\text{left hint: }1-0.9830)", "unusual → shift workers MORE likely")))
B.append('<table class="num hy2" style="margin-top:2pt"><tr><th class="l" colspan="4">Q8 — WHICH H₁? H₀ is ALWAYS μA = μB (same as μA − μB = 0); the key word in the claim picks H₁</th></tr><tr><th class="l">the claim says…</th><th>H₁</th><th>tail</th><th>reject H₀ if</th></tr>'
 '<tr><td class="l">"DIFFERENT / differ / not the same" (practice final)</td><td>μA ≠ μB</td><td>two</td><td>|t₀| &gt; tα/2</td></tr>'
 '<tr><td class="l">"A is SHORTER / less / lower / smaller than B"</td><td>μA &lt; μB</td><td>left</td><td>t₀ &lt; −tα</td></tr>'
 '<tr><td class="l">"A is LONGER / greater / higher / more than B"</td><td>μA &gt; μB</td><td>right</td><td>t₀ &gt; tα</td></tr></table>')
B.append(wd('The direction word describes the group named FIRST: "B is shorter than A" = μB &lt; μA = μA &gt; μB. Use the question\'s subscripts (A/B or 1/2).'))

# ---------------- which tail box (Q2(b)-type questions)

HTML = ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>STA2023 Final Exam Cheat Sheet — Chapters 7–10, every question solved</title>"
 f"<link rel='stylesheet' href='{KATEX}/katex.min.css'><script src='{KATEX}/katex.min.js'></script><script src='{KATEX}/contrib/auto-render.min.js'></script>"
 "<style>" + CSS.replace("__FS1__", str(FS1)).replace("__FS2__", str(FS2)) + "</style></head><body>"
 '<div class="side pb"><h1>STA2023 FINAL — SIDE A — Q1 x̄ · Q2 p̂ · Q3 CI for p · Q4 CI for μ · matched pairs ' + LEG + '</h1>' + "\n".join(A) + '</div>'
 '<div class="side s2"><h1>STA2023 FINAL — SIDE B — HYPOTHESIS TESTS: H₀/H₁ · Q5 z-test for p · Q6 t-test for μ · Q7 two proportions · Q8–Q9 two means · WHICH TAIL (Q1/Q2) ' + LEG + '</h1>' + "\n".join(B) + '</div>'
 "<script>renderMathInElement(document.body,{delimiters:[{left:'\\\\[',right:'\\\\]',display:true},{left:'\\\\(',right:'\\\\)',display:false}],throwOnError:false});</script>"
 + ("<script>var out=[];var cw=((8.5-0.34)*96-2*8)/3;document.querySelectorAll('.katex').forEach(function(e){var w=e.getBoundingClientRect().width;if(w>cw){out.push(Math.round(w)+'px > '+Math.round(cw)+' : '+e.textContent.slice(0,70));}});var pageH=(11-0.34)*96;document.querySelectorAll('.side').forEach(function(sd,i){var h1=sd.querySelector('h1');var hh=h1?h1.getBoundingClientRect().height:0;var cwpx=(8.5-0.34)*96;var colw=(cwpx-2*(6*96/72))/3;var cl=sd.cloneNode(true);cl.style.columnCount='1';cl.style.width=colw+'px';cl.style.position='absolute';cl.style.left='-99999px';cl.querySelector('h1').remove();document.body.appendChild(cl);var ch=(pageH-hh-4);var need=cl.getBoundingClientRect().height/ch;out.push('SIDE'+(i+1)+' needs '+need.toFixed(2)+' columns');var secs=cl.querySelectorAll('h2');secs.forEach(function(h,k){var hh2=h.getBoundingClientRect().top;var nxt=secs[k+1];var bot=nxt?nxt.getBoundingClientRect().top:cl.getBoundingClientRect().bottom;out.push('  '+h.textContent.slice(0,40)+' : '+((bot-hh2)/ch).toFixed(2));});cl.remove();});var p=document.createElement('pre');p.id='dbg';p.textContent=out.length?out.join('\\n'):'NO-OVERFLOW';document.body.appendChild(p);</script>" if os.environ.get('DEBUG') else "")
 + "</body></html>")
open(OUT, "w").write(HTML)
print("written", OUT, len(HTML), "FS", FS1, FS2)
