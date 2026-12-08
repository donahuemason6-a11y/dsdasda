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
@page { size: letter; margin: 0.17in; }
* { box-sizing: border-box; }
:root { --accent:#cc0000; --muted:#666; --ex:#0033cc; }
body { margin:0; font-family: Helvetica, Arial, "Liberation Sans", sans-serif; font-size: __FS1__pt; line-height: 1.03; color:#000; background:#fff; -webkit-print-color-adjust: exact; print-color-adjust: exact; }
.side { column-count: 3; column-gap: 5pt; column-rule: 0.5pt solid #999; column-fill: auto; }
.s2 { font-size: __FS2__pt; }
.pb { break-after: page; page-break-after: always; }
h1 { column-span: all; font-size: 1.45em; margin: 0 0 2pt 0; padding-bottom: 1.5pt; border-bottom: 1.2pt solid #000; }
h1 .legend { font-size: 0.6em; font-weight: normal; float: right; margin-top: 2.5pt; }
h2 { font-size: 1.18em; margin: 3.5pt 0 1.5pt 0; padding: 1pt 3pt; background:#000; color:#fff; break-after: avoid; }
ol { margin: 0 0 1pt 0; padding-left: 10pt; } ol li { margin: 0 0 0.4pt 0; }
ul { margin: 0 0 2pt 0; padding-left: 9pt; } li { margin: 0 0 0.6pt 0; }
p { margin: 0 0 2pt 0; }
.q { color:#007a1f; font-weight: bold; } .f { color:#cc0000; font-weight: bold; } .d { color:#0033cc; }
.box { border: 0.9pt solid #cc0000; color:#cc0000; padding: 1.5pt 3pt; margin: 1.5pt 0 2.5pt 0; font-weight: bold; break-inside: avoid; }
.rec { border: 0.9pt solid #cc0000; padding: 0.8pt 2.5pt; margin: 1.2pt 0 2pt 0; break-inside: avoid; } .rec > b { color:#cc0000; } .rec li b { color:#cc0000; }
.qb { border-left: 2.2pt solid #007a1f; padding: 0.5pt 0 0.5pt 3.5pt; margin: 1.5pt 0 1.5pt 0; }
.part { margin: 0 0 1.8pt 0; break-inside: avoid; } .part .lab { font-weight: bold; }
.part { break-inside: auto; } .part > .q, .part > .lab { break-after: avoid; } .dm, .say, .w, .watch { break-inside: avoid; }
.w { color:#0033cc; } .w b { color:#0033cc; }
.say { color:#007a1f; margin: 0.5pt 0 0 0; } .say b { color:#007a1f; }
.spot { color:#0033cc; border-left: 2pt solid #0033cc; padding: 0.3pt 0 0.3pt 3pt; margin: 1pt 0 1.5pt 0; font-weight: bold; }
.ans { color:#cc0000; font-weight: bold; border: 0.8pt solid #cc0000; padding: 0 2pt; display:inline-block; margin-left: 3pt; }
.watch { color:#cc0000; }
.dm { margin: 0 0 0 5pt; }
.katex { font-size: 0.93em; white-space: nowrap; }
table { border-collapse: collapse; width:100%; margin: 1.5pt 0 2pt 0; font-size: 0.95em; break-inside: avoid; }
td, th { border: 0.35pt solid #666; padding: 0.4pt 2pt; vertical-align: top; text-align: left; }
th { background:#e8e8e8; }
table.num td, table.num th { text-align: center; padding: 0.3pt 1.5pt; } table.num td.l, table.num th.l { text-align: left; }
.small { font-size: 0.93em; }
.rrs { display:flex; gap: 4pt; margin: 1pt 0 2pt 0; break-inside: avoid; } .rr { flex:1; } .rr svg { width:100%; height:auto; display:block; } .rrt { font-weight: bold; color:#0033cc; text-align:center; font-size: 0.95em; }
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
A = []
A.append('<div class="box">HOW TO USE: every exam question is one of the 9 types below. ① SPOT IT line → the type. ② Find the lettered part whose question sounds like yours ("Suppose instead" = the switched-up versions). ③ Copy its steps with your numbers: formula → plug in → number → green sentence. All z-probabilities and critical values are PRINTED as hints. Probabilities 4 decimals, z and t 2, SE 4.</div>')

# ---------------- Q1
A.append('<h2>Q1 (6 pts) — SAMPLING DISTRIBUTION OF THE SAMPLE MEAN x̄ (Ch 7.1)</h2>')
A.append(quote('"The charge life of a lithium-ion battery is approximately normal with μ = 90 minutes and σ = 35 minutes."'))
A.append('<div class="spot"><b>SPOT IT:</b> a mean μ and SD σ are given, and the question asks about ONE value or about the AVERAGE of a sample of n. One value → use σ. Sample mean → use σ/√n.</div>')
A.append(recipe(["<b>One value X:</b> " + M(r"z=\frac{x-\mu}{\sigma}") + " → the hint gives the area to the LEFT. <b>Words → area:</b> at most / no more than / below / less than → LEFT · at least / exceeds / more than / above → 1 − LEFT · within k of μ → between = left(bigger z) − left(smaller z) · more than k away → 1 − between. Symmetry: left of −z = 1 − left of +z (left of −0.90 = 1 − 0.8159 = 0.1841).",
                 "<b>Sample mean x̄ of n values</b> (sampling distribution = how x̄ varies over all samples of size n): mean " + M(r"\mu_{\bar x}=\mu") + ", standard error " + M(r"\sigma_{\bar x}=\frac{\sigma}{\sqrt n}") + " (mean stays μ, spread shrinks as n grows: σ = 5 → 3.54 for n = 2, 0.91 for n = 30). Then " + M(r"z=\frac{\bar x-\mu}{\sigma/\sqrt n}") + ".",
                 "<b>Shape:</b> normal if the population is normal (any n) or n ≥ 30 (CLT). Skewed/uniform population and n &lt; 30 → x̄ keeps roughly the population's shape (less skewed as n grows; uniform, n = 2 → triangular), so no z-probability — but μx̄ = μ and σx̄ = σ/√n still hold for any n.",
                 "<b>Unusual</b> = probability below 0.05. <b>Backwards</b> (find the cut-off value): x = μ + z·(σ for one value, σ/√n for a mean); top k% → z from the hint (10% → 1.28, 5% → 1.645, 2.5% → 1.96, 1% → 2.33); bottom k% → the same z with a MINUS sign."]))
A.append(part("(a)", "P(a battery lasts more than 100 minutes); unusual?", wd("one battery → use σ = 35. \"more than\" → 1 − left area") + D(r"z=\frac{100-90}{35}=\frac{10}{35}=%s\ \to\ \text{hint: area to the left}=%s" % (f2(z1a), f4(L(z1a)))) + last(r"P(X>100)=1-%s=%s" % (f4(L(z1a)), f4(p1a)), f4(p1a)) + say(f"P = {f4(p1a)} is not below 0.05 → not unusual.")))
A.append(part("(b)", "describe the sampling distribution of x̄ for n = 10", wd("three things: shape, mean, standard error") + D(r"\mu_{\bar x}=\mu=90\qquad \sigma_{\bar x}=\frac{\sigma}{\sqrt n}=\frac{35}{\sqrt{10}}=\frac{35}{3.1623}=11.0680\approx %s" % f2(se1r)) + say(f"x̄ is approximately normal (the population is normal) with mean 90 minutes and standard error {f2(se1r)} minutes.") + ans(f"normal, μx̄ = 90, σx̄ = {f2(se1r)}")))
A.append(part("(c)", "P(sample mean of 10 batteries &gt; 100); unusual?", wd("sample mean → use the standard error 11.07, not 35") + D(r"z=\frac{\bar x-\mu}{\sigma/\sqrt n}=\frac{100-90}{%s}=%s\ \to\ \text{hint: left}=%s" % (f2(se1r), f2(z1c), f4(L(z1c)))) + last(r"P(\bar X>100)=1-%s=%s" % (f4(L(z1c)), f4(p1c)), f4(p1c)) + say(f"{f4(p1c)} ≥ 0.05 → not unusual (but less likely than for one battery, because averages vary less).") + watch("the only difference between (a) and (c) is dividing by √n. Forgetting √n gives (a)'s answer again.")))
A.append(part("(d)", "Suppose instead: \"What is the probability that the sample mean of 10 batteries is LESS than 80 minutes? BETWEEN 85 and 95 minutes? Hints: area left of 0.90 is 0.8159, left of 0.45 is 0.6736.\"", wd("\"less than\" → the left area · \"between\" → bigger left − smaller left") + D(r"z=\frac{80-90}{%s}=%s\to P(\bar X<80)=\text{left of }-0.90" % (f2(se1r), f2(z1d))) + D(r"=1-0.8159=%s" % f4(p1d)) + last(r"z=\pm\frac{5}{%s}=\pm%s\to %s-%s=%s" % (f2(se1r), f2(z1e), f4(L(z1e)), f4(L(-z1e)), f4(p1e)), f"{f4(p1d)} · {f4(p1e)}")))
A.append(part("(e)", "Suppose instead the population is SKEWED (notes Ex. 5): \"Weight gain in pregnancy averages 30 lb with SD 12.9 lb and is skewed right. A sample of 35 underweight patients averages 36.2 lb. Does this suggest anything unusual? What if only 10 patients were sampled?\"", wd("n &lt; 30 from a skewed population → the shape of x̄ is unknown, you cannot compute it (say so). n = 35 ≥ 30 → the CLT makes x̄ approximately normal anyway:") + D(r"\sigma_{\bar x}=\frac{12.9}{\sqrt{35}}=\frac{12.9}{5.9161}=2.1805") + D(r"z=\frac{36.2-30}{2.1805}=2.84\to\text{hint: left}=0.9977") + last(r"P(\bar X\ge 36.2)=1-0.9977=0.0023<0.05", "unusual") + say("Only 0.23% of samples of 35 would average 36.2 lb if underweight women gained like everyone else → unusual → they appear to gain more. With only 10 patients: n &lt; 30 and the population is skewed, so the shape of x̄ is unknown and the probability cannot be computed.")))
A.append(part("(f)", "Suppose instead: \"What is the probability that the sample mean of 10 batteries is more than 5 minutes away from 90?\"", wd("two tails → 1 − P(between 85 and 95) from (d)") + last(r"1-%s=%s" % (f4(p1e), f4(round(1-p1e,4))), f4(round(1-p1e,4)))))
A.append(part("(g)", "Suppose instead (backwards): \"What sample mean separates the top 5% of all samples of 10 batteries? What charge life separates the top 5% of individual batteries? Hint: z = 1.645 has area 0.95 to its left.\"", wd("top 5% → left area 0.95 → hint z = 1.645 → x̄ = μ + z·σx̄") + last(r"\bar x=90+1.645(%s)=%s\qquad \text{one battery: }x=90+1.645(35)=147.6" % (f2(se1r), x1g), f"x̄ = {x1g} min · X = 147.6 min") + wd("(extra: bottom 5% of sample means = 90 − 1.645(11.07) = 71.8)")))

# ---------------- Q2
A.append('<h2>Q2 (4 pts) — SAMPLING DISTRIBUTION OF THE SAMPLE PROPORTION p̂ (Ch 7.2)</h2>')
A.append(quote('"25% of adults report trouble sleeping. (a) n = 200: P(fewer than 20% report it)? (b) 62 of 200 college students report it — what might you conclude?"'))
A.append('<div class="spot"><b>SPOT IT:</b> a population PERCENT is given and the question asks what percent of a SAMPLE will have the trait → sample proportion p̂.</div>')
A.append(recipe(["<b>Set up:</b> p = the population percent as a decimal, n = sample size. " + M(r"\mu_{\hat p}=p,\qquad \sigma_{\hat p}=\sqrt{\frac{p(1-p)}{n}}"),
                 "<b>Check</b> np(1 − p) ≥ 10 and n ≤ 0.05N → p̂ is approximately normal.",
                 "<b>Convert</b> the percent asked about to a decimal (a count → ÷ n first), " + M(r"z=\frac{\hat p-p}{\sigma_{\hat p}}") + " → hint = left area → fewer than: left · more than: 1 − left · between: subtract.",
                 "<b>\"What might you conclude?\"</b> = P(p̂ this extreme or more): p̂ above p → 1 − left (\"MORE likely\"); below p → left area (\"LESS likely\"). Below 0.05 → unusual → the group differs; otherwise no evidence of a difference."]))
A.append(part("(a)", "P(fewer than 20% of 200 report trouble)", wd("p = 0.25, n = 200; check 200(0.25)(0.75) = 37.5 ≥ 10 ✓ (and 200 adults is under 5% of all adults) → normal") + D(r"\sigma_{\hat p}=\sqrt{\frac{0.25(0.75)}{200}}=\sqrt{%s}=%s" % (f"{p2*(1-p2)/n2:.7f}", f4(se2r))) + D(r"z=\frac{0.20-0.25}{%s}=\frac{-0.05}{%s}=%s\ \to\ \text{hint: left}=%s" % (f4(se2r), f4(se2r), f2(z2a), f4(p2a))) + last(r"P(\hat p<0.20)=%s" % f4(p2a), f4(p2a))))
A.append(part("(b)", "62 of 200 college students report trouble — conclude?", wd("turn the count into p̂, find how unlikely it is under p = 0.25") + D(r"\hat p=\frac{62}{200}=%s\qquad z=\frac{%s-0.25}{%s}=%s\ \to\ \text{left}=%s" % (f2(ph2b), f2(ph2b), f4(se2r), f2(z2b), f4(L(z2b)))) + last(r"P(\hat p\ge %s)=1-%s=%s" % (f2(ph2b), f4(L(z2b)), f4(p2b)), f4(p2b)) + say(f"{f4(p2b)} &lt; 0.05 → unusual if college students were like all adults → college students appear MORE likely to have sleep problems than the general adult population.")))
A.append(part("(c)", "Suppose instead: \"What is the probability that MORE than 30% of the 200 adults report trouble? BETWEEN 22% and 28%? Hints: area left of 1.63 is 0.9484, left of 0.98 is 0.8365.\"", wd("same σp̂ = " + f4(se2r)) + D(r"z=\frac{0.30-0.25}{%s}=%s\to 1-%s=%s" % (f4(se2r), f2(z2c), f4(L(z2c)), f4(p2c))) + D(r"z=\pm\frac{0.03}{%s}=\pm%s\to \text{left of }0.98=%s" % (f4(se2r), f2(z2d), f4(L(z2d)))) + D(r"\text{left of }-0.98=1-%s=%s" % (f4(L(z2d)), f4(L(-z2d)))) + last(r"P(0.22<\hat p<0.28)=%s-%s=%s" % (f4(L(z2d)), f4(L(-z2d)), f4(p2d)), f"{f4(p2c)} · {f4(p2d)}")))
A.append(part("(d)", "Suppose instead: \"Describe the sampling distribution of the sample proportion for samples of 200 adults.\"", say(f"p̂ is approximately normal because np(1 − p) = 37.5 ≥ 10 and n ≤ 0.05N, with mean μp̂ = 0.25 and standard error σp̂ = {f4(se2r)}.") + watch("σp̂ uses the POPULATION p (0.25), not the sample p̂. As n grows: center stays p, σp̂ shrinks, shape goes uneven → bell → normal (once np(1 − p) ≥ 10). If np(1 − p) &lt; 10: not normal, no z — but μp̂ = p and σp̂ still hold.")))

# ---------------- Q3
A.append('<h2>Q3 (12 pts) — CONFIDENCE INTERVAL FOR A PROPORTION p (Ch 8.1)</h2>')
A.append(quote('"512 of 1,850 adults got a flu vaccine. (a) point estimate (b) conditions (c) 95% CI, zα/2 = 1.96 (d) interpret (e) n for a 3% margin at 95%."'))
A.append('<div class="spot"><b>SPOT IT:</b> "x out of n people…" + "confidence interval for the proportion" + a zα/2 hint. (Words like test / hypotheses / α / sufficient evidence → Q5. "Does the interval support… / is it plausible that…" stays here: check whether the value is inside the interval.)</div>')
A.append(recipe(["<b>Point estimate</b> " + M(r"\hat p=\frac{x}{n}") + " (4 decimals) = one number; the <b>interval</b> = a range that likely holds the truth. <b>95% confidence</b> means 95 of every 100 such intervals (from repeated samples) contain the true p.",
                 "<b>Conditions (write all three):</b> random sample · " + M(r"n\hat p(1-\hat p)\ge 10") + " (compute it) · n ≤ 0.05N (sample is under 5% of the population).",
                 "<b>Interval:</b> " + M(r"\hat p\pm z_{\alpha/2}\sqrt{\frac{\hat p(1-\hat p)}{n}}") + " — the hint gives zα/2 (90%: 1.645 · 95%: 1.96 · 99%: 2.575). SE first, then E = z·SE, then p̂ − E and p̂ + E.",
                 "<b>Sample size:</b> " + M(r"n=\hat p(1-\hat p)\left(\frac{z_{\alpha/2}}{E}\right)^2") + "; no prior estimate → " + M(r"n=0.25\left(\frac{z_{\alpha/2}}{E}\right)^2") + "; E as a decimal (3% = 0.03); ALWAYS round UP."]))
A.append(part("(a)", "point estimate", last(r"\hat p=\frac{x}{n}=\frac{512}{1850}=%s" % f4(ph3r), f4(ph3r))))
A.append(part("(b)", "verify the conditions", say(f"(1) The 1,850 adults are a random sample. (2) np̂(1 − p̂) = 1850({f4(ph3r)})({f4(1-ph3r)}) = {1850*ph3r*(1-ph3r):.1f} ≥ 10 ✓. (3) 1,850 is less than 5% of all adults (n ≤ 0.05N) ✓, so the observations are independent and p̂ is approximately normal.") + ans("all three conditions hold")))
A.append(part("(c)", "95% confidence interval (zα/2 = 1.96)", wd("SE → margin of error → subtract and add") + D(r"SE=\sqrt{\frac{\hat p(1-\hat p)}{n}}=\sqrt{\frac{%s(%s)}{1850}}=\sqrt{%s}=%s" % (f4(ph3r), f4(1-ph3r), f"{ph3r*(1-ph3r)/n3:.8f}", f4(se3r))) + D(r"E=z_{\alpha/2}\cdot SE=1.96(%s)=%s" % (f4(se3r), f4(E3))) + last(r"\hat p\pm E=%s\pm %s\ \Rightarrow\ (%s,\ %s)" % (f4(ph3r), f4(E3), f4(lo3), f4(hi3)), f"({f4(lo3)}, {f4(hi3)})")))
A.append(part("(d)", "interpret", say(f"We are 95% confident that the true proportion of all adults who received a flu vaccination in the past year is between {f4(lo3)} and {f4(hi3)} (about {100*lo3:.1f}% to {100*hi3:.1f}%).") + watch("do NOT say \"95% probability that p is in the interval\" or \"95% of adults\". The confidence is in the method.")))
A.append(part("(e)", "sample size for E = 3% at 95%, using p̂ from (a)", D(r"n=\hat p(1-\hat p)\left(\frac{z_{\alpha/2}}{E}\right)^2=%s(%s)\left(\frac{1.96}{0.03}\right)^2" % (f4(ph3r), f4(1-ph3r))) + D(r"=%s(%s)=%s" % (f4(ph3r*(1-ph3r)), f"{(1.96/0.03)**2:.2f}", f"{nq3:.1f}")) + last(r"\text{round UP}\ \Rightarrow\ n=%d" % n3need, f"{n3need} adults") + watch("849.4 rounds UP to 850, never down. No prior estimate → use 0.25: n = 0.25(1.96/0.03)² = %.1f → %d. Prior estimate from an OLD survey (notes Ex. 4: 10%%, within 2 points, 90%%): n = 0.10(0.90)(1.645/0.02)² = 608.9 → 609; none → 0.25(1.645/0.02)² = 1691.3 → 1692." % (n3none, n3none_c))))
A.append(part("(f)", "Suppose instead: \"Construct a 90% confidence interval (zα/2 = 1.645)\" / \"a 99% interval (zα/2 = 2.575)\" / \"Does the interval support the claim that 30% of adults were vaccinated?\"", D(r"90\%%:\ E=1.645(%s)=%s\Rightarrow(%s,\ %s)" % (f4(se3r), f4(E3_90), f4(round(ph3r-E3_90,4)), f4(round(ph3r+E3_90,4)))) + last(r"99\%%:\ E=2.575(%s)=%s\Rightarrow(%s,\ %s)" % (f4(se3r), f4(E3_99), f4(round(ph3r-E3_99,4)), f4(round(ph3r+E3_99,4))), "wider as confidence rises") + wd("Higher confidence → bigger z → wider; bigger n → narrower. From a printed interval: E = (upper − lower)/2, p̂ = the middle. Percent given instead of a count: 27.7% of 1,850 → x = 0.277(1850) ≈ 512 for the np̂(1 − p̂) check. \"Does the interval support that 30% were vaccinated?\" → check the interval the question had you build: 95% (0.2564, 0.2972) → 0.30 is outside → not supported; 99% (0.2500, 0.3036) → 0.30 is inside → supported at 99%.")))

# ---------------- Q4
A.append('<h2>Q4 (8 pts) — CONFIDENCE INTERVAL FOR A MEAN μ, σ unknown → t (Ch 8.2)</h2>')
A.append(quote('"n = 48 employees: x̄ = 2.85 cups, s = 1.40. (a) conditions (b) 95% CI, df = 47, tα/2 ≈ 2.01 (c) interpret."'))
A.append('<div class="spot"><b>SPOT IT:</b> x̄, s and n are given + "confidence interval for the mean" + a tα/2 hint. (Words like test / hypotheses / α / sufficient evidence → Q6. "Is it reasonable that μ = …" stays here: is the value inside the interval?)</div>')
A.append(recipe(["<b>Point estimate of μ = x̄</b> (here 2.85 cups). <b>Conditions (write them):</b> random sample · population normal OR n ≥ 30 (CLT) · no outliers · n ≤ 0.05N.",
                 "<b>Interval:</b> " + M(r"\bar x\pm t_{\alpha/2}\cdot\frac{s}{\sqrt n}") + ", df = n − 1; the hint gives tα/2 (tα = the t-value with area α to its RIGHT). s/√n first, then E, then x̄ ± E. <b>t facts:</b> symmetric bell about 0, area 1, one curve per df, fatter tails than z (s estimates σ), approaches z as n grows.",
                 "<b>Sample size for a mean:</b> " + M(r"n=\left(\frac{z_{\alpha/2}\,s}{E}\right)^2") + " rounded UP (uses z, not t). <b>σ KNOWN</b> (rare): " + M(r"\bar x\pm z_{\alpha/2}\frac{\sigma}{\sqrt n}") + " with the printed z instead of t."]))
A.append(part("(a)", "assumptions / conditions", say("(1) The 48 employees are a simple random sample. (2) n = 48 ≥ 30, so by the Central Limit Theorem x̄ is approximately normal even if coffee consumption is not (no outliers assumed). (3) 48 is less than 5% of all office employees, so the observations are independent. σ is unknown, so we use the t-distribution with df = n − 1 = 47.")))
A.append(part("(b)", "95% CI (tα/2 = 2.01)", D(r"\frac{s}{\sqrt n}=\frac{1.40}{\sqrt{48}}=\frac{1.40}{6.9282}=%s" % f4(sem4r)) + D(r"E=t_{\alpha/2}\cdot\frac{s}{\sqrt n}=2.01(%s)=%s" % (f4(sem4r), f4(E4))) + last(r"\bar x\pm E=2.85\pm %s=(%s,\ %s)\ \Rightarrow\ (%s,\ %s)" % (f4(E4), f4(xb4-E4), f4(xb4+E4), f2(lo4), f2(hi4)), f"({f2(lo4)}, {f2(hi4)}) cups")))
A.append(part("(c)", "interpret", say(f"We are 95% confident that the mean number of cups of coffee per day for all office employees is between {f2(lo4)} and {f2(hi4)} cups.")))
A.append(part("(d)", "Suppose instead: \"Construct a 90% confidence interval (tα/2 ≈ 1.68)\" / \"a 99% interval (tα/2 ≈ 2.68).\"", D(r"E_{90}=1.68(%s)=%s\Rightarrow(%s,\ %s)" % (f4(sem4r), f2(E4_90), f2(round(xb4-E4_90,2)), f2(round(xb4+E4_90,2)))) + last(r"E_{99}=2.68(%s)=%s\Rightarrow(%s,\ %s)" % (f4(sem4r), f2(E4_99), f2(round(xb4-E4_99,2)), f2(round(xb4+E4_99,2))), "use the printed t")))
A.append(part("(e)", "Suppose instead: \"Based on your interval, is it reasonable to claim that office employees average 3 cups per day? 2 cups?\"", wd(f"inside the 95% interval ({f2(lo4)} to {f2(hi4)}) → plausible; outside → not plausible at 95%") + ans("3 → plausible · 2 → not plausible")))
A.append(part("(f)", "Suppose instead: \"A random sample of only 15 employees is taken. What must be true for the interval to be valid?\"", say("n &lt; 30 → the CLT does not apply: we must assume the population is approximately normal with no outliers (normal probability plot roughly linear, boxplot without outliers); then the same formula with df = 14 and the printed t. Small AND clearly skewed → the t-interval is not appropriate.")))
A.append(part("(g)", "Suppose instead: \"The population standard deviation is KNOWN to be σ = 1.40 cups. Construct the 95% interval (zα/2 = 1.96).\"", wd("known σ → z instead of t (hint zα/2 = 1.96), same steps") + last(r"E=z_{\alpha/2}\frac{\sigma}{\sqrt n}=1.96(%s)=%s\Rightarrow 2.85\pm %s=(%s,\ %s)" % (f4(sem4r), f4(E4z), f4(E4z), f2(lo4z), f2(hi4z)), f"({f2(lo4z)}, {f2(hi4z)})") + say("conditions and the interpretation sentence are the same as (a) and (c).")))
A.append(part("(h)", "Suppose instead RAW DATA are given: \"Six employees drank 3, 2, 4, 2, 3, 4 cups. Construct a 95% confidence interval for the mean (df = 5, tα/2 = 2.571).\"", wd("get x̄ and s first: TI-84 STAT → EDIT (type the list in L1) → STAT → CALC → 1-Var Stats → read x̄ and Sx (not σx); TI-89: Stats/List Editor → F4 → 1-Var Stats. By hand:") + D(r"\bar x=\frac{3+2+4+2+3+4}{6}=\frac{18}{6}=%s" % f2(xr)) + D(r"s=\sqrt{\frac{\sum(x-\bar x)^2}{n-1}}=\sqrt{\frac{0+1+1+1+0+1}{5}}=\sqrt{0.8}=%s" % f4(sr_r)) + D(r"n=6,\ df=5,\ t_{\alpha/2}=2.571:\ \frac{s}{\sqrt n}=\frac{%s}{\sqrt6}=%s" % (f4(sr_r), f4(semr))) + last(r"E=2.571(%s)=%s\Rightarrow 3.00\pm %s=(%s,\ %s)" % (f4(semr), f4(Er), f4(Er), f2(lor), f2(hir)), f"({f2(lor)}, {f2(hir)}) cups") + say("n = 6 &lt; 30 → state that the population is approximately normal with no outliers.")))
A.append(part("(i)", "Suppose instead: \"How many employees must be sampled to estimate the mean within 0.25 cup with 95% confidence? Use s = 1.40 and zα/2 = 1.96.\"", last(r"n=\left(\frac{z_{\alpha/2}\,s}{E}\right)^2=\left(\frac{1.96(1.40)}{0.25}\right)^2=(%s)^2=%s\to %d" % (f"{1.96*s4/0.25:.3f}", f"{(1.96*s4/0.25)**2:.1f}", n4need), f"{n4need} employees")))

# ---------------- matched pairs + concepts
A.append('<h2>IF THEY ASK MATCHED PAIRS (dependent samples, Ch 10.2)</h2>')
A.append('<div class="spot"><b>SPOT IT:</b> the SAME people measured twice (before/after, dominant/non-dominant hand) or natural pairs → NOT Q8/Q9; work with the differences. Definition: independent = the individuals in sample 1 do not determine who is in sample 2; dependent (matched pairs) = each subject in sample 1 is paired with one in sample 2 (often the same person twice).</div>')
A.append(wd("Work with the DIFFERENCES d = first − second; then it is a one-sample t on the d's: " + M(r"\bar d,\ s_d,\quad t_0=\frac{\bar d}{s_d/\sqrt n},\ df=n-1;\quad CI:\ \bar d\pm t_{\alpha/2}\frac{s_d}{\sqrt n}") + ". <b>Classify (notes Ex. 3):</b> lecture vs lab students, pass or not → independent, qualitative → two proportions (Q7) · 20 products priced at Amazon AND Walmart → dependent, quantitative → matched pairs · alcohol vs placebo groups, reaction time → independent, quantitative → two-sample t (Q8/Q9)."))
A.append(part("(ex)", "Fake question: \"A weight-loss drug is tested on 5 people; weights before − after are 10, 5, 5, 15, 25 lb. Does the drug reduce weight? α = 0.05, hint tα = 2.132 (df 4). Also give a 95% CI for the mean loss (tα/2 = 2.776).\"", D(r"\bar d=\frac{10+5+5+15+25}{5}=\frac{60}{5}=12") + D(r"s_d=\sqrt{\frac{\sum(d-\bar d)^2}{n-1}}=\sqrt{\frac{(-2)^2+(-7)^2+(-7)^2+3^2+13^2}{4}}") + D(r"=\sqrt{\frac{4+49+49+9+169}{4}}=\sqrt{\frac{280}{4}}=\sqrt{70}=%s" % f4(sdd_r)) + D(r"H_0:\ \mu_d=0\qquad H_1:\ \mu_d>0\ (\text{weight went down})") + D(r"t_0=\frac{\bar d}{s_d/\sqrt n}=\frac{12}{%s/\sqrt5}=\frac{12}{%s}=%s>2.132" % (f4(sdd_r), f4(semd_r), f2(tmp))) + last(r"95\%%\ CI:\ 12\pm 2.776(%s)=12\pm %s\Rightarrow(%s,\ %s)" % (f4(semd_r), f2(Emp), f2(12-Emp), f2(12+Emp)), "reject H₀ — the drug reduces weight") + say("H₀: μd = 0 vs H₁: μd &gt; 0 (right-tailed; d = before − after, so \"reduces\" means d &gt; 0). Conditions (4): random sample or matched-pairs experiment; the data are paired; the DIFFERENCES are approximately normal with no outliers (n = 5 &lt; 30) or n ≥ 30; n ≤ 0.05N. Reject H₀: there is sufficient evidence at α = 0.05 that the drug reduces weight. CI: we are 95% confident the mean weight loss is between 1.61 and 22.39 lb (0 is not inside — agrees).") + watch("if d = after − before, every sign flips: H₁: μd &lt; 0, t₀ = −3.21 &lt; −2.132, same decision. \"differs\" → μd ≠ 0, reject if |t₀| &gt; 2.776. Two separate groups (treatment vs placebo) = independent; the same people twice, or matched twins = dependent.")))
A.append('<h2>WORDS THEY CAN ASK YOU TO EXPLAIN</h2><ul class="small">'
 '<li><b>Margin of error</b> = critical value × standard error (SE = the SD of the statistic: σ/√n for x̄, √(p(1−p)/n) for p̂); it shrinks when n grows and grows when the confidence level rises. Why an interval and not just x̄ or p̂? The statistic changes from sample to sample; the interval shows that uncertainty.</li>'
 '<li><b>H₀</b> = "nothing changed / equals the claimed value" (always =). <b>H₁</b> = what the researcher wants to show (&lt;, &gt;, ≠). <b>P-value</b> = the chance of a result at least this extreme if H₀ were true; P &lt; α → reject. <b>Statistically significant</b> = detectable, not necessarily important (practical significance). Type I / II errors and the CI ↔ test link: box on side B.</li>'
 '<li><b>t vs z:</b> z for proportions or when σ is known; t when σ is unknown and s is used (df = n − 1); t is wider and gets closer to z as n grows.</li></ul>')


# ============================================================ SIDE B
B = []
B.append('<div class="box">HYPOTHESIS TEST — the same 5 steps every time: ① H₀ (=) and H₁ (&lt;, &gt;, ≠) + name the tail ② α and the conditions (write and check them) ③ test statistic (formula → plug in → number) ④ decision: classical = compare with the printed critical value (rejection region) · P-value = compare the printed probability with α (P &lt; α → reject) ⑤ conclusion in context. "Reject H₀" = "there IS sufficient evidence for H₁". "Do not reject H₀" = "there is NOT sufficient evidence for H₁" — never "accept H₀", never "H₀ is true". P-value sentence: "If H₀ were true (p = 0.42), the probability of a sample proportion of 0.36 or lower is 0.0174." <b>Words → H₁:</b> longer / more / higher / increased / exceeds / above → &gt; · less / lower / shorter / decreased / reduced / below → &lt; · different / changed / not equal → ≠. Percent / proportion / fraction → p (z-test); mean / average / amount → μ (t-test); the claimed number is p₀ or μ₀. <b>Statistically significant</b> = the sample result would be unlikely (P &lt; α) if H₀ were true, so we reject H₀. <b>Type I error</b> = rejecting a true H₀ (convicting an innocent defendant), probability α; <b>Type II</b> = not rejecting a false H₀ (letting a guilty one go), probability β. <b>CI ↔ test:</b> a two-tailed test at α rejects H₀ exactly when the value in H₀ is outside the (1 − α) interval — notes: 95% CI for teens texting (0.268, 0.320), H₀: p = 0.34 → 0.34 is outside → reject at α = 0.05, the proportion changed.</div>')
B.append('<div class="rrs">' + rr_fig("left", 1.645, "LEFT-tailed H₁: &lt; · reject if z₀ &lt; −zα") + rr_fig("right", 1.645, "RIGHT-tailed H₁: &gt; · reject if z₀ &gt; zα") + rr_fig("two", 1.96, "TWO-tailed H₁: ≠ · reject if |z₀| &gt; zα/2") + '</div>')
B.append('<p class="small"><b>Critical values</b> (printed; you pick the tail): one-tailed α = 0.05 → 1.645 · two-tailed → ±1.96 · α = 0.01 → 2.33 / ±2.575 · α = 0.10 → 1.28 / ±1.645 (t: the printed tα or tα/2, df = n − 1). H₁ with &lt; uses the NEGATIVE value. <b>P-value from a hint</b> (left area of z₀): left-tailed = it · right-tailed = 1 − it · two-tailed = 2 × smaller tail.</p>')

# ---------------- Q5
B.append('<h2>Q5 (10 pts) — ONE-SAMPLE z-TEST FOR A PROPORTION (Ch 9.2)</h2>')
B.append(quote('"Nationally p₀ = 0.42. Is the county rate LOWER? n = 300, x = 108, α = 0.05. (a) hypotheses + type (b) assumptions (c) z (d) decision, zα = 1.645 (e) conclusion."'))
B.append('<div class="spot"><b>SPOT IT:</b> a claimed or national PERCENT p₀, a sample count x of n, α, a zα hint, and words like "believes it is lower / higher / different", "test", "evidence".</div>')
B.append(recipe(["<b>H₀: p = p₀</b> (the claimed/national value). <b>H₁</b> copies the researcher's words: lower → p &lt; p₀ (left) · higher → p &gt; p₀ (right) · different → p ≠ p₀ (two).",
                 "<b>Conditions:</b> random sample · " + M(r"np_0(1-p_0)\ge 10") + " (use p₀, NOT p̂) · n ≤ 0.05N.",
                 M(r"\hat p=\frac{x}{n},\qquad z_0=\frac{\hat p-p_0}{\sqrt{\frac{p_0(1-p_0)}{n}}}") + " — the SE uses p₀.",
                 "<b>Decision:</b> left: reject if z₀ &lt; −zα · right: reject if z₀ &gt; zα · two: reject if |z₀| &gt; zα/2 · or P-value &lt; α → reject. Then the conclusion sentence."]))
B.append(part("(a)", "hypotheses and type of test", last(r"H_0:\ p=0.42\qquad H_1:\ p<0.42", "left-tailed") + say("H₀: p = 0.42 vs H₁: p &lt; 0.42; \"lower than\" → a left-tailed one-sample z-test for a population proportion.")))
B.append(part("(b)", "assumptions", say(f"(1) The 300 adults are a random sample from the county. (2) np₀(1 − p₀) = 300(0.42)(0.58) = {300*0.42*0.58:.2f} ≥ 10 ✓. (3) 300 is less than 5% of the county's adults (n ≤ 0.05N) ✓ → the z-test is valid.")))
B.append(part("(c)", "test statistic", D(r"\hat p=\frac{x}{n}=\frac{108}{300}=%s" % f2(ph5)) + D(r"SE=\sqrt{\frac{p_0(1-p_0)}{n}}=\sqrt{\frac{0.42(0.58)}{300}}=\sqrt{%s}=%s" % (f"{0.42*0.58/300:.6f}", f4(se5r))) + last(r"z_0=\frac{\hat p-p_0}{SE}=\frac{%s-0.42}{%s}=\frac{-0.06}{%s}=%s" % (f2(ph5), f4(se5r), f4(se5r), f2(z5)), f"z₀ = {f2(z5)}")))
B.append(part("(d)", "critical value approach (zα = 1.645)", wd("left-tailed → the critical value is NEGATIVE: −1.645; rejection region z &lt; −1.645") + last(r"z_0=%s<-1.645\ \Rightarrow\ \text{in the rejection region}" % f2(z5), "reject H₀")))
B.append(part("(e)", "conclusion", say("Reject H₀. There is sufficient evidence at the α = 0.05 level of significance to conclude that the flu vaccination rate in this county is lower than the national rate of 42%.")))
B.append(part("(f)", "Suppose instead: \"Use the P-value approach to make your decision. Hint: the area to the left of z = −2.11 is 0.0174.\"", wd("left-tailed → P-value = left area") + last(r"P=%s<\alpha=0.05" % f4(pv5), "reject H₀ (same decision)") + wd(f"right-tailed: P = 1 − {f4(pv5)} = {f4(1-pv5)} &gt; 0.05 → do not reject; two-tailed: P = 2({f4(pv5)}) = {f4(2*pv5)} &lt; 0.05 → reject.")))
B.append(part("(g)", "Suppose instead: \"A county official believes the vaccination rate is HIGHER than the national 42%. Test at α = 0.05 (zα = 1.645).\" / \"…believes the rate DIFFERS from 42% (zα/2 = 1.96).\"", wd("same z₀ = −2.11; only H₁ and the rejection region change: HIGHER → right-tailed, DIFFERS → two-tailed") + D(r"H_1:\ p>0.42:\ \text{reject if } z_0>1.645;\ -2.11\text{ is not} \Rightarrow \text{do not reject}") + last(r"H_1:\ p\ne 0.42:\ \text{reject if } |z_0|>1.96;\ |-2.11|=2.11>1.96 \Rightarrow \text{reject}", "right: do not reject · two: reject") + say("Do-not-reject wording: \"There is not sufficient evidence at α = 0.05 to conclude that the county rate is higher than 42%.\"")))
B.append(part("(h)", "Suppose instead: \"Describe a Type I error and a Type II error in the context of this study.\"", say("Type I (probability α = 0.05): concluding the county's rate is lower than 42% when it is not. Type II: failing to detect that it really is lower. After REJECTING only a Type I error is possible; after NOT rejecting only a Type II.")))

# ---------------- Q6
B.append('<h2>Q6 (10 pts) — ONE-SAMPLE t-TEST FOR A MEAN (Ch 9.3)</h2>')
B.append(quote('"Guideline 2.0 L of water/day. Do adults drink LESS? n = 64, x̄ = 1.85, s = 0.55, α = 0.05. (a) hypotheses (b) assumptions (c) t (d) decision, tα ≈ −1.67 (e) conclusion."'))
B.append('<div class="spot"><b>SPOT IT:</b> a claimed MEAN μ₀, then x̄, s, n, α and a tα hint, with "less / more / different than".</div>')
B.append(recipe(["<b>H₀: μ = μ₀</b> (the claimed value) · <b>H₁</b> from the words: less → μ &lt; μ₀ · more → μ &gt; μ₀ · differs → μ ≠ μ₀.",
                 "<b>Conditions:</b> random sample · normal population OR n ≥ 30 · no outliers · n ≤ 0.05N. σ unknown → t with df = n − 1.",
                 M(r"t_0=\frac{\bar x-\mu_0}{s/\sqrt n}") + " — compute s/√n first.",
                 "<b>Decision:</b> compare t₀ with the printed tα (one tail) or ±tα/2 (two tails), or P-value &lt; α; then the conclusion in context."]))
B.append(part("(a)", "hypotheses", last(r"H_0:\ \mu=2.0\qquad H_1:\ \mu<2.0", "left-tailed") + say("\"less than the recommended 2.0 liters\" → H₁: μ &lt; 2.0.")))
B.append(part("(b)", "assumptions", say("(1) The 64 adults are a random sample. (2) n = 64 ≥ 30, so x̄ is approximately normal by the CLT (no outliers assumed). (3) 64 adults is under 5% of all adults → independent. σ unknown → one-sample t-test with df = 63.")))
B.append(part("(c)", "test statistic", D(r"\frac{s}{\sqrt n}=\frac{0.55}{\sqrt{64}}=\frac{0.55}{8}=%s" % f"{sem6:.5f}") + last(r"t_0=\frac{\bar x-\mu_0}{s/\sqrt n}=\frac{1.85-2.0}{%s}=\frac{-0.15}{%s}=%s" % (f"{sem6:.5f}", f"{sem6:.5f}", f2(t6)), f"t₀ = {f2(t6)}")))
B.append(part("(d)", "critical value decision (tα ≈ −1.67, df = 63)", wd("left-tailed → rejection region t &lt; −1.67") + last(r"t_0=%s<-1.67" % f2(t6), "reject H₀")))
B.append(part("(e)", "conclusion", say("Reject H₀. There is sufficient evidence at α = 0.05 to conclude that adults drink less than 2.0 liters of water per day on average.")))
B.append(part("(f)", "Suppose instead: \"A researcher claims adults drink MORE than 2.0 L per day. Test at α = 0.05 (tα ≈ 1.67).\" / \"…claims the mean DIFFERS from 2.0 L (tα/2 ≈ 2.00).\"", D(r"H_1:\ \mu>2.0:\ \text{reject if } t_0>1.67;\ -2.18 \text{ is not} \Rightarrow \text{do not reject}") + last(r"H_1:\ \mu\ne 2.0:\ \text{reject if } |t_0|>2.00;\ 2.18>2.00 \Rightarrow \text{reject}", "right: do not reject · two: reject")))
B.append(part("(g)", "Suppose instead: \"Use the P-value approach. Hint: P(T &lt; −2.18) = 0.0165 with df = 63.\"", last(r"P=0.0165<0.05", "reject H₀") + wd("two-tailed P = 2(0.0165) = 0.0330. Fail-to-reject example: P = 0.12 &gt; 0.05 → do not reject → \"not sufficient evidence\".")))
B.append(part("(h)", "Suppose instead a small-sample TWO-tailed test at α = 0.01 (notes Ex. 7): \"Fun-size Snickers bars should average 20.1 g. A sample of 11 bars gives x̄ = 20.301 g and s = 0.64 g. Should the machine be recalibrated? Use α = 0.01, hint tα/2 = 3.169 (df 10).\"", D(r"H_0:\ \mu=20.1\qquad H_1:\ \mu\ne 20.1\ (\text{two-tailed})") + wd("conditions: random sample; n = 11 &lt; 30 so the weights must be approximately normal with no outliers (boxplot) ✓; under 5% of all bars ✓") + D(r"\frac{s}{\sqrt n}=\frac{0.64}{\sqrt{11}}=\frac{0.64}{3.3166}=%s\qquad t_0=\frac{20.301-20.1}{%s}=\frac{0.201}{%s}=%s" % (f4(sems), f4(sems), f4(sems), f2(ts))) + last(r"|t_0|=%s<3.169\ (\text{not in } t<-3.169 \text{ or } t>3.169)" % f2(ts), "do not reject H₀") + say("There is not sufficient evidence at α = 0.01 that the mean weight differs from 20.1 g, so the machine does not need to be recalibrated. (P-value version: hint P(T &gt; 1.04) = 0.1614 → two-tailed P = 0.3228 &gt; 0.01 → do not reject.)")))
B.append(part("(i)", "Suppose instead: \"Only 12 adults were sampled. What extra condition is needed?\" / \"The population standard deviation is KNOWN to be σ = 0.55 L. Test at α = 0.05 (zα = 1.645).\"", say("n = 12 &lt; 30: the population must be approximately normal with no outliers; same t formula with df = 11 (small-sample method worked in (h), which has df = 10).") + wd("σ KNOWN → z instead of t, same steps:") + last(r"z_0=\frac{\bar x-\mu_0}{\sigma/\sqrt n}=\frac{1.85-2.0}{0.55/\sqrt{64}}=\frac{-0.15}{0.06875}=-2.18<-1.645", "reject H₀ (same conclusion as (e))") + watch("statistically significant ≠ practically important (notes Ex. 8): μ₀ = 29.3 min, n = 2500, x̄ = 29.0, s = 8.5 → s/√n = 8.5/50 = 0.17, t₀ = −0.3/0.17 = −1.76 &lt; −1.645 → reject, yet 0.3 minute is meaningless in practice — the huge n made it significant.")))

# ---------------- Q7
B.append('<h2>Q7 (8 pts) — TWO PROPORTIONS: CI for p₁ − p₂ (Ch 10.1)</h2>')
B.append(quote('"2021: 420 of 600 support remote work; 2025: 495 of 700. (a) conditions (b) 90% CI for p₂₀₂₅ − p₂₀₂₁, zα/2 = 1.645 (c) interpret."'))
B.append('<div class="spot"><b>SPOT IT:</b> TWO groups, each "x of n" (percents) → two proportions. "confidence interval" → (a)–(c); "test / is it greater / changed" → (d)–(e).</div>')
B.append(recipe(["<b>Conditions:</b> two independent random samples · " + M(r"n_1\hat p_1(1-\hat p_1)\ge 10\ \text{and}\ n_2\hat p_2(1-\hat p_2)\ge 10") + " · each n ≤ 0.05N.",
                 "<b>p̂₁ − p̂₂</b> is approximately normal with mean p₁ − p₂ and SE " + M(r"\sqrt{\tfrac{p_1(1-p_1)}{n_1}+\tfrac{p_2(1-p_2)}{n_2}}") + " when both np̂(1 − p̂) ≥ 10. <b>Order matters:</b> group 1 = the group named FIRST in the subtraction the question writes (p₂₀₂₅ − p₂₀₂₁ → 2025 is group 1 even though 2021 is listed first); swapping only flips the signs. Compute both p̂'s before anything else: " + M(r"\hat p_1=\frac{x_1}{n_1},\ \hat p_2=\frac{x_2}{n_2}") + ".",
                 "<b>CI:</b> " + M(r"(\hat p_1-\hat p_2)\pm z_{\alpha/2}\sqrt{\frac{\hat p_1(1-\hat p_1)}{n_1}+\frac{\hat p_2(1-\hat p_2)}{n_2}}") + " (each sample's own p̂ in the SE).",
                 "<b>Interpret:</b> contains 0 → no significant difference · all positive → p₁ &gt; p₂ · all negative → p₁ &lt; p₂. Template when 0 is NOT inside: \"We are 90% confident the proportion of [group 1] who [trait] is between __ and __ higher (all +) / lower (all −) than [group 2]; the proportions differ significantly.\""]))
B.append(part("(a)", "conditions", say(f"First p̂₂₀₂₅ = 495/700 = {f4(ph7a)} and p̂₂₀₂₁ = 420/600 = 0.7000. (1) The two surveys are independent random samples. (2) n₁p̂₁(1 − p̂₁) = 700({f4(ph7a)})({f4(1-ph7a)}) = {n7a*ph7a*(1-ph7a):.1f} ≥ 10 and n₂p̂₂(1 − p̂₂) = 600(0.70)(0.30) = {n7b*ph7b*(1-ph7b):.0f} ≥ 10 ✓. (3) Each sample is under 5% of all adults ✓.")))
B.append(part("(b)", "90% CI for p₂₀₂₅ − p₂₀₂₁ (zα/2 = 1.645)", D(r"\hat p_{2025}=\frac{495}{700}=%s\qquad \hat p_{2021}=\frac{420}{600}=%s\qquad \hat p_1-\hat p_2=%s" % (f4(ph7a), f4(ph7b), f4(d7))) + D(r"SE=\sqrt{\frac{\hat p_1(1-\hat p_1)}{n_1}+\frac{\hat p_2(1-\hat p_2)}{n_2}}=\sqrt{\frac{%s(%s)}{700}+\frac{0.70(0.30)}{600}}" % (f4(ph7a), f4(1-ph7a))) + D(r"=\sqrt{%s+%s}=\sqrt{%s}=%s" % (f"{ph7a*(1-ph7a)/n7a:.7f}", f"{ph7b*(1-ph7b)/n7b:.7f}", f"{ph7a*(1-ph7a)/n7a + ph7b*(1-ph7b)/n7b:.7f}", f4(se7r))) + D(r"E=1.645(%s)=%s" % (f4(se7r), f4(E7))) + last(r"%s\pm %s\ \Rightarrow\ (%s,\ %s)" % (f4(d7), f4(E7), f4(lo7), f4(hi7)), f"({f4(lo7)}, {f4(hi7)})")))
B.append(part("(c)", "interpret", say(f"We are 90% confident that the difference in the proportion of adults supporting remote work (2025 minus 2021) is between {f4(lo7)} and {f4(hi7)}. Because the interval contains 0, there is no significant difference between the two years.")))
B.append(part("(d)", "Suppose instead: \"At α = 0.10, test whether support for remote work CHANGED between 2021 and 2025. Hint zα/2 = 1.645.\"", wd("the test POOLS the two samples for the SE (the CI does not)") + D(r"H_0:\ p_1=p_2\qquad H_1:\ p_1\ne p_2") + D(r"\text{pooled }\hat p=\frac{x_1+x_2}{n_1+n_2}=\frac{495+420}{700+600}=\frac{915}{1300}=%s" % f4(pp7)) + D(r"SE=\sqrt{\hat p(1-\hat p)\left(\frac{1}{n_1}+\frac{1}{n_2}\right)}") + D(r"=\sqrt{%s(%s)\left(\frac{1}{700}+\frac{1}{600}\right)}=\sqrt{%s(%s)}" % (f4(pp7), f4(1-pp7), f4(pp7*(1-pp7)), f"{1/n7a+1/n7b:.7f}")) + D(r"=\sqrt{%s}=%s" % (f"{pp7*(1-pp7)*(1/n7a+1/n7b):.7f}", f4(sep7r))) + last(r"z_0=\frac{\hat p_1-\hat p_2}{SE}=\frac{%s}{%s}=%s;\ |%s|<1.645" % (f4(d7), f4(sep7r), f2(z7), f2(z7)), "do not reject H₀") + say("There is not sufficient evidence at α = 0.10 that support for remote work changed between 2021 and 2025. P-value: hint left of 0.28 = 0.6103 → two-tailed P = 2(1 − 0.6103) = 0.7794 &gt; 0.10 → do not reject. One-tailed \"increased\": reject if z₀ &gt; 1.28 — 0.28 is not.")))

B.append(part("(e)", "Suppose instead a two-proportion TEST, right-tailed (notes Ex. 1): \"In a trial, 547 of 2103 Nasonex patients and 368 of 1671 placebo patients reported headaches. Is the proportion with headaches GREATER for Nasonex? α = 0.05, hint zα = 1.645.\"", D(r"\hat p_1=\frac{547}{2103}=%s\quad \hat p_2=\frac{368}{1671}=%s\quad H_0:\ p_1=p_2\quad H_1:\ p_1>p_2" % (f4(pN1), f4(pN2))) + wd(f"conditions: two independent random groups ✓; n₁p̂₁(1 − p̂₁) = 2103({f4(pN1)})({f4(1-pN1)}) = {nN1*pN1*(1-pN1):.1f} ≥ 10, n₂p̂₂(1 − p̂₂) = 1671({f4(pN2)})({f4(1-pN2)}) = {nN2*pN2*(1-pN2):.1f} ≥ 10 ✓; each under 5% of 10 million allergy sufferers ✓") + D(r"\text{pooled }\hat p=\frac{547+368}{2103+1671}=\frac{915}{3774}=%s" % f4(ppN)) + D(r"SE=\sqrt{%s(%s)\left(\frac{1}{2103}+\frac{1}{1671}\right)}=\sqrt{%s}=%s" % (f4(ppN), f4(1-ppN), f"{ppN*(1-ppN)*(1/nN1+1/nN2):.7f}", f4(seN_r))) + last(r"z_0=\frac{%s-%s}{%s}=\frac{%s}{%s}=%s>1.645" % (f4(pN1), f4(pN2), f4(seN_r), f4(dN), f4(seN_r), f2(zN)), "reject H₀") + say(f"There is sufficient evidence at α = 0.05 that a higher proportion of Nasonex users experience headaches than placebo users (P-value = 1 − {f4(L(zN))} = {f4(pvN)}). Practical significance: the difference is only about {100*dN:.0f} percentage points — statistically significant, modest in practice. (Unrounded intermediates give z₀ = 2.84, left area 0.9977, P = 0.0023 — same decision; match whichever the hint prints.)")))

# ---------------- Q8
B.append('<h2>Q8 (10 pts) — TWO INDEPENDENT MEANS: t-TEST (Ch 10.3)</h2>')
B.append(quote('"Program A: n = 16, x̄ = 28.4, s = 5.6; Program B: n = 14, x̄ = 33.1, s = 6.2. DIFFERENT mean recovery times? α = 0.05. (a) hypotheses (b) t (c) decision, df ≈ 26, tα/2 = 2.06 (d) conclusion."'))
B.append('<div class="spot"><b>SPOT IT:</b> TWO independent groups, each with n, x̄, s, and the words "test" / "claim" / "differ".</div>')
B.append(recipe(["<b>H₀: μ₁ = μ₂</b> (or μ₁ − μ₂ = 0); H₁: ≠ (different), &lt; or &gt; (one group lower/higher). Group 1 = the first one named.",
                 "<b>Conditions:</b> independent random samples · each population normal OR each n ≥ 30 · no outliers · n ≤ 0.05N.",
                 M(r"t_0=\frac{\bar x_1-\bar x_2}{\sqrt{\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}}}") + " — square each s, divide by its own n, add, √.",
                 "<b>df:</b> the printed df (none printed → the smaller of n₁ − 1, n₂ − 1). <b>Decision:</b> two-tailed: reject if |t₀| &gt; tα/2 · one-tailed: compare with ±tα; then the conclusion."]))
B.append(part("(a)", "hypotheses", last(r"H_0:\ \mu_A=\mu_B\qquad H_1:\ \mu_A\ne\mu_B", "two-tailed")))
B.append(part("(b)", "test statistic", D(r"\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}=\frac{5.6^2}{16}+\frac{6.2^2}{14}=\frac{31.36}{16}+\frac{38.44}{14}=%s+%s=%s" % (f4(sA**2/nA), f4(sB**2/nB), f4(v8))) + last(r"t_0=\frac{\bar x_A-\bar x_B}{\sqrt{%s}}=\frac{28.4-33.1}{%s}=\frac{-4.7}{%s}=%s" % (f4(v8), f4(se8r), f4(se8r), f2(t8)), f"t₀ = {f2(t8)}")))
B.append(part("(c)", "classical decision (df ≈ 26, tα/2 = 2.06)", wd("two-tailed → rejection region t &lt; −2.06 or t &gt; 2.06") + last(r"|t_0|=%s>2.06" % f2(abs(t8)), "reject H₀")))
B.append(part("(d)", "conclusion", say("Reject H₀. There is sufficient evidence at α = 0.05 that the two physical therapy programs have different mean recovery times (Program A's sample mean is lower).")))
B.append(part("(e)", "Suppose instead the claim is one-sided: \"Test whether Program A has a SHORTER mean recovery time than Program B (α = 0.05, hint tα = 1.71, df 26).\"", last(r"H_0:\ \mu_A=\mu_B,\ H_1:\ \mu_A<\mu_B;\ \text{reject if } t_0<-1.71;\ %s<-1.71" % f2(t8), "reject H₀") + say("Reject H₀: there is sufficient evidence at α = 0.05 that Program A has a shorter mean recovery time than Program B.") + wd("\"A slower than B\": H₁: μA &gt; μB, reject if t₀ &gt; 1.71 → −2.17 is not → do not reject. P-value version: hint P(T &lt; −2.17) = 0.0197 → two-tailed P = 2(0.0197) = 0.0394 &lt; 0.05 → reject.")))
B.append(part("(f)", "Suppose instead: \"Construct and interpret a 95% confidence interval for μA − μB (hint tα/2 = 2.06).\"", D(r"(\bar x_A-\bar x_B)\pm t_{\alpha/2}\sqrt{\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}}") + last(r"=-4.7\pm 2.06(%s)=-4.7\pm %s\Rightarrow(%s,\ %s)" % (f4(se8r), f2(E8), f2(lo8), f2(hi8)), f"({f2(lo8)}, {f2(hi8)}) days") + say("We are 95% confident that the mean recovery time for Program A is between 0.23 and 9.17 days shorter than for Program B; the interval does not contain 0, consistent with rejecting H₀.")))

# ---------------- Q9
B.append('<h2>Q9 (8 pts) — TWO INDEPENDENT MEANS: CI for μ₁ − μ₂ (Ch 10.3)</h2>')
B.append(quote('"Diet A: n = 35, x̄ = 18.6, s = 7.4; Diet B: n = 30, x̄ = 13.2, s = 6.8. 95% CI for μ₁ − μ₂, df ≈ 63, tα/2 = 2.00. (a) point estimate (b) interval (c) interpret."'))
B.append('<div class="spot"><b>SPOT IT:</b> TWO independent groups with n, x̄, s and "confidence interval for the difference of means".</div>')
B.append(recipe(["<b>Point estimate</b> x̄₁ − x̄₂ (keep the order of the question).",
                 "<b>CI:</b> " + M(r"(\bar x_1-\bar x_2)\pm t_{\alpha/2}\sqrt{\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}}") + " — same SE as the test, printed tα/2.",
                 "<b>Interpret:</b> all positive → μ₁ &gt; μ₂ · all negative → μ₁ &lt; μ₂ · contains 0 → no significant difference."]))
B.append(part("(a)", "point estimate", last(r"\bar x_1-\bar x_2=18.6-13.2=%s" % f"{d9:g}", f"{d9:g}")))
B.append(part("(b)", "95% CI (tα/2 = 2.00)", D(r"SE=\sqrt{\frac{s_1^2}{n_1}+\frac{s_2^2}{n_2}}=\sqrt{\frac{7.4^2}{35}+\frac{6.8^2}{30}}=\sqrt{\frac{54.76}{35}+\frac{46.24}{30}}") + D(r"=\sqrt{%s+%s}=\sqrt{%s}=%s" % (f4(s9a**2/n9a), f4(s9b**2/n9b), f4(v9), f4(se9r))) + D(r"E=2.00(%s)=%s" % (f4(se9r), f2(E9))) + last(r"%s\pm %s\ \Rightarrow\ (%s,\ %s)" % (f"{d9:g}", f2(E9), f2(lo9), f2(hi9)), f"({f2(lo9)}, {f2(hi9)})")))
B.append(part("(c)", "interpret", say(f"We are 95% confident that the mean cholesterol reduction with Diet A exceeds that with Diet B by between {f2(lo9)} and {f2(hi9)} points. The interval is entirely positive, so Diet A produces a larger mean reduction.")))
B.append(part("(d)", "Suppose instead: \"Test at α = 0.05 whether Diet A produces a GREATER mean reduction than Diet B (hint tα = 1.67)\" / \"whether the two diets DIFFER (tα/2 = 2.00).\"", D(r"H_0:\ \mu_1=\mu_2\qquad H_1:\ \mu_1>\mu_2\ (\text{right-tailed})\ \text{or}\ \mu_1\ne\mu_2\ (\text{two-tailed})") + last(r"t_0=\frac{\bar x_1-\bar x_2}{SE}=\frac{5.4}{%s}=%s;\ %s>1.67\ \text{and}\ >2.00" % (f4(se9r), f2(t9), f2(t9)), "reject H₀ either way") + say("Right-tailed: reject H₀ — there is sufficient evidence at α = 0.05 that Diet A produces a greater mean cholesterol reduction than Diet B. Two-tailed: |3.06| &gt; 2.00 → reject H₀ — the mean reductions of the two diets differ.")))

HTML = ("<!DOCTYPE html><html lang='en'><head><meta charset='utf-8'><title>STA2023 Final Exam Cheat Sheet — Chapters 7–10, every question solved</title>"
 f"<link rel='stylesheet' href='{KATEX}/katex.min.css'><script src='{KATEX}/katex.min.js'></script><script src='{KATEX}/contrib/auto-render.min.js'></script>"
 "<style>" + CSS.replace("__FS1__", str(FS1)).replace("__FS2__", str(FS2)) + "</style></head><body>"
 '<div class="side pb"><h1>STA2023 FINAL — SIDE A — Q1 x̄ · Q2 p̂ · Q3 CI for p · Q4 CI for μ · matched pairs · concepts — the practice final solved, with the switched-up versions ' + LEG + '</h1>' + "\n".join(A) + '</div>'
 '<div class="side s2"><h1>STA2023 FINAL — SIDE B — HYPOTHESIS TESTS: Q5 z-test for p · Q6 t-test for μ · Q7 two proportions · Q8–Q9 two means ' + LEG + '</h1>' + "\n".join(B) + '</div>'
 "<script>renderMathInElement(document.body,{delimiters:[{left:'\\\\[',right:'\\\\]',display:true},{left:'\\\\(',right:'\\\\)',display:false}],throwOnError:false});</script>"
 + ("<script>var out=[];var cw=((8.5-0.34)*96-2*8)/3;document.querySelectorAll('.katex').forEach(function(e){var w=e.getBoundingClientRect().width;if(w>cw){out.push(Math.round(w)+'px > '+Math.round(cw)+' : '+e.textContent.slice(0,70));}});var pageH=(11-0.34)*96;document.querySelectorAll('.side').forEach(function(sd,i){var h1=sd.querySelector('h1');var hh=h1?h1.getBoundingClientRect().height:0;var cwpx=(8.5-0.34)*96;var colw=(cwpx-2*(6*96/72))/3;var cl=sd.cloneNode(true);cl.style.columnCount='1';cl.style.width=colw+'px';cl.style.position='absolute';cl.style.left='-99999px';cl.querySelector('h1').remove();document.body.appendChild(cl);var ch=(pageH-hh-4);var need=cl.getBoundingClientRect().height/ch;out.push('SIDE'+(i+1)+' needs '+need.toFixed(2)+' columns');var secs=cl.querySelectorAll('h2');secs.forEach(function(h,k){var hh2=h.getBoundingClientRect().top;var nxt=secs[k+1];var bot=nxt?nxt.getBoundingClientRect().top:cl.getBoundingClientRect().bottom;out.push('  '+h.textContent.slice(0,40)+' : '+((bot-hh2)/ch).toFixed(2));});cl.remove();});var p=document.createElement('pre');p.id='dbg';p.textContent=out.length?out.join('\\n'):'NO-OVERFLOW';document.body.appendChild(p);</script>" if os.environ.get('DEBUG') else "")
 + "</body></html>")
open(OUT, "w").write(HTML)
print("written", OUT, len(HTML), "FS", FS1, FS2)
