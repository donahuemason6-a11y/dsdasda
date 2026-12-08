import re
p = '/tmp/claude-0/s/622945319682/scratchpad/final/build_final_sheet.py'
s = open(p).read()

def repl_line(prefix, new):
    """Replace the single source line that starts with `prefix` by `new` (may be several lines)."""
    global s
    lines = s.split('\n')
    hits = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(hits) == 1, ('PREFIX', prefix[:80], len(hits))
    lines[hits[0]] = new.rstrip('\n')
    s = '\n'.join(lines)

def relabel(prefix_old, prefix_new):
    global s
    assert s.count(prefix_old) == 1, ('RELABEL', prefix_old[:80], s.count(prefix_old))
    s = s.replace(prefix_old, prefix_new)

# ============================ Q1: (d) less / (e) between ; (f) skewed n=35 / (g) n=10 ; (h) two tails ; (i)(j)(k) backwards
repl_line('A.append(part("(d)", "Suppose instead: \\"What is the probability that the sample mean of 10 batteries is LESS than 80', r'''A.append(part("(d)", "Suppose instead: \"What is the probability that the sample mean of 10 batteries is LESS than 80 minutes? Hint: area left of 0.90 is 0.8159.\"", wd("\"less than\" → the left area. The hint gives +0.90 but you have −0.90 → symmetry: left of −0.90 = 1 − left of 0.90") + D(r"z=\frac{80-90}{%s}=%s\to P(\bar X<80)=\text{left of }-0.90" % (f2(se1r), f2(z1d))) + last(r"=1-0.8159=%s" % f4(p1d), f4(p1d))))
A.append(part("(e)", "Suppose instead: \"What is the probability that the sample mean of 10 batteries is BETWEEN 85 and 95 minutes? Hint: area left of 0.45 is 0.6736.\"", wd("\"between\" → two z-scores → bigger left area − smaller left area") + D(r"z=\frac{85-90}{%s}=-%s\qquad z=\frac{95-90}{%s}=%s" % (f2(se1r), f2(z1e), f2(se1r), f2(z1e))) + D(r"\text{left of }%s=%s\qquad\text{left of }-%s=1-%s=%s" % (f2(z1e), f4(L(z1e)), f2(z1e), f4(L(z1e)), f4(L(-z1e)))) + last(r"P(85<\bar X<95)=%s-%s=%s" % (f4(L(z1e)), f4(L(-z1e)), f4(p1e)), f4(p1e))))''')

repl_line('A.append(part("(e)", "Suppose instead the population is SKEWED', r'''A.append(part("(f)", "Suppose instead the population is SKEWED (notes Ex. 5): \"Weight gain in pregnancy averages 30 lb with SD 12.9 lb and is skewed right. A sample of 35 underweight patients averages 36.2 lb. Does this suggest anything unusual?\"", wd("n = 35 ≥ 30 → the CLT makes x̄ approximately normal even though the population is skewed:") + D(r"\sigma_{\bar x}=\frac{12.9}{\sqrt{35}}=\frac{12.9}{5.9161}=2.1805") + D(r"z=\frac{36.2-30}{2.1805}=2.84\to\text{hint: left}=0.9977") + last(r"P(\bar X\ge 36.2)=1-0.9977=0.0023<0.05", "unusual") + say("Only 0.23% of samples of 35 would average 36.2 lb if underweight women gained like everyone else → unusual → they appear to gain more.")))
A.append(part("(g)", "Suppose instead: \"…what if only 10 patients were sampled?\"", say("n = 10 &lt; 30 and the population is skewed, so the shape of the sampling distribution of x̄ is unknown and the probability cannot be computed. (The CLT needs n ≥ 30 unless the population itself is normal.)")))''')

repl_line('A.append(part("(f)", "Suppose instead: \\"What is the probability that the sample mean of 10 batteries is more than 5 minutes away', r'''A.append(part("(h)", "Suppose instead: \"What is the probability that the sample mean of 10 batteries is more than 5 minutes away from 90?\"", wd("two tails → 1 − P(between 85 and 95) from (e)") + last(r"1-%s=%s" % (f4(p1e), f4(round(1-p1e,4))), f4(round(1-p1e,4)))))''')

repl_line('A.append(part("(g)", "Suppose instead (backwards):', r'''A.append(part("(i)", "Suppose instead (backwards): \"What sample mean separates the top 5% of all samples of 10 batteries? Hint: z = 1.645 has area 0.95 to its left.\"", wd("top 5% → left area 0.95 → hint z = 1.645 → x̄ = μ + z·σx̄ (sample mean → σx̄ = 11.07)") + last(r"\bar x=90+1.645(%s)=%s" % (f2(se1r), x1g), f"{x1g} minutes")))
A.append(part("(j)", "Suppose instead: \"What charge life separates the top 5% of INDIVIDUAL batteries?\"", wd("one battery → use σ = 35 with the same z = 1.645") + last(r"x=90+1.645(35)=147.6", "147.6 minutes")))
A.append(part("(k)", "Suppose instead: \"What sample mean separates the BOTTOM 5% of samples of 10?\"", wd("bottom 5% → left area 0.05 → z = −1.645 (minus sign)") + last(r"\bar x=90-1.645(%s)=71.8" % f2(se1r), "71.8 minutes")))''')

# ============================ Q2: (c) more / (d) between ; old (d) → (e)
repl_line('A.append(part("(c)", "Suppose instead: \\"What is the probability that MORE than 30%', r'''A.append(part("(c)", "Suppose instead: \"What is the probability that MORE than 30% of the 200 adults report trouble? Hint: area left of 1.63 is 0.9484.\"", wd("same σp̂ = " + f4(se2r) + " · \"more than\" → 1 − left area") + last(r"z=\frac{0.30-0.25}{%s}=%s\to 1-%s=%s" % (f4(se2r), f2(z2c), f4(L(z2c)), f4(p2c)), f4(p2c))))
A.append(part("(d)", "Suppose instead: \"What is the probability that BETWEEN 22% and 28% of the 200 adults report trouble? Hint: area left of 0.98 is 0.8365.\"", wd("\"between\" → two z-scores → bigger left area − smaller left area") + D(r"z=\frac{0.22-0.25}{%s}=-%s\qquad z=\frac{0.28-0.25}{%s}=%s" % (f4(se2r), f2(z2d), f4(se2r), f2(z2d))) + D(r"\text{left of }%s=%s\qquad\text{left of }-%s=1-%s=%s" % (f2(z2d), f4(L(z2d)), f2(z2d), f4(L(z2d)), f4(L(-z2d)))) + last(r"P(0.22<\hat p<0.28)=%s-%s=%s" % (f4(L(z2d)), f4(L(-z2d)), f4(p2d)), f4(p2d))))''')
relabel('A.append(part("(d)", "Suppose instead: \\"Describe the sampling distribution of the sample proportion', 'A.append(part("(e)", "Suppose instead: \\"Describe the sampling distribution of the sample proportion')

# ============================ Q3: (f) 90% / (g) 99% / (h) claim / (i) interval given / (j) percent given
repl_line('A.append(part("(f)", "Suppose instead: \\"Construct a 90% confidence interval (zα/2 = 1.645)\\"', r'''A.append(part("(f)", "Suppose instead: \"Construct a 90% confidence interval (zα/2 = 1.645).\"", wd("same p̂ and SE — only the z changes") + last(r"E=1.645(%s)=%s\Rightarrow(%s,\ %s)" % (f4(se3r), f4(E3_90), f4(round(ph3r-E3_90,4)), f4(round(ph3r+E3_90,4))), "narrower than the 95% interval")))
A.append(part("(g)", "Suppose instead: \"Construct a 99% confidence interval (zα/2 = 2.575).\"", last(r"E=2.575(%s)=%s\Rightarrow(%s,\ %s)" % (f4(se3r), f4(E3_99), f4(round(ph3r-E3_99,4)), f4(round(ph3r+E3_99,4))), "wider than the 95% interval") + wd("Higher confidence → bigger z → WIDER interval. Bigger n → smaller SE → NARROWER interval.")))
A.append(part("(h)", "Suppose instead: \"Does your interval support the claim that 30% of adults were vaccinated?\"", wd("use the interval the question had you build and ask: is 0.30 inside it?") + ans(f"95% ({f4(lo3)}, {f4(hi3)}) → 0.30 is outside → NOT supported · 99% ({f4(round(ph3r-E3_99,4))}, {f4(round(ph3r+E3_99,4))}) → 0.30 is inside → supported at 99%")))
A.append(part("(i)", f"Suppose instead a finished interval is GIVEN: \"A 95% confidence interval for p is ({f4(lo3)}, {f4(hi3)}). Find the point estimate and the margin of error.\"", wd("p̂ = the middle of the interval, E = half the width") + last(r"\hat p=\frac{%s+%s}{2}=%s\qquad E=\frac{%s-%s}{2}=%s" % (f4(lo3), f4(hi3), f4(round((lo3+hi3)/2,4)), f4(hi3), f4(lo3), f4(round((hi3-lo3)/2,4))), f"p̂ = {f4(round((lo3+hi3)/2,4))} · E = {f4(round((hi3-lo3)/2,4))}")))
A.append(part("(j)", "Suppose instead a PERCENT is given instead of a count: \"27.7% of 1,850 adults were vaccinated.\"", wd("p̂ = 0.277 directly; for the np̂(1 − p̂) check use x = 0.277(1850) ≈ 512; then the same steps as (b)–(e)")))''')

# ============================ Q4: (d) 90% / (e) 99% / (f) 3 cups / (g) 2 cups ; old f,g,h,i → h,i,j,k
repl_line('A.append(part("(d)", "Suppose instead: \\"Construct a 90% confidence interval (tα/2 ≈ 1.68)\\"', r'''A.append(part("(d)", "Suppose instead: \"Construct a 90% confidence interval (tα/2 ≈ 1.68).\"", wd("same s/√n — only the printed t changes") + last(r"E_{90}=1.68(%s)=%s\Rightarrow(%s,\ %s)" % (f4(sem4r), f2(E4_90), f2(round(xb4-E4_90,2)), f2(round(xb4+E4_90,2))), "narrower than the 95% interval")))
A.append(part("(e)", "Suppose instead: \"Construct a 99% confidence interval (tα/2 ≈ 2.68).\"", last(r"E_{99}=2.68(%s)=%s\Rightarrow(%s,\ %s)" % (f4(sem4r), f2(E4_99), f2(round(xb4-E4_99,2)), f2(round(xb4+E4_99,2))), "wider than the 95% interval")))''')
repl_line('A.append(part("(e)", "Suppose instead: \\"Based on your interval', r'''A.append(part("(f)", "Suppose instead: \"Based on your interval, is it reasonable to claim that office employees average 3 cups per day?\"", wd(f"is 3 inside the 95% interval ({f2(lo4)} to {f2(hi4)})? yes") + ans("→ plausible / reasonable")))
A.append(part("(g)", "Suppose instead: \"…is it reasonable to claim they average 2 cups per day?\"", wd(f"is 2 inside ({f2(lo4)} to {f2(hi4)})? no") + ans("→ not plausible at 95%")))''')
relabel('A.append(part("(f)", "Suppose instead: \\"A random sample of only 15 employees', 'A.append(part("(h)", "Suppose instead: \\"A random sample of only 15 employees')
relabel('A.append(part("(g)", "Suppose instead: \\"The population standard deviation is KNOWN to be σ = 1.40', 'A.append(part("(i)", "Suppose instead: \\"The population standard deviation is KNOWN to be σ = 1.40')
relabel('A.append(part("(h)", "Suppose instead RAW DATA are given', 'A.append(part("(j)", "Suppose instead RAW DATA are given')
relabel('A.append(part("(i)", "Suppose instead: \\"How many employees must be sampled', 'A.append(part("(k)", "Suppose instead: \\"How many employees must be sampled')

# ============================ matched pairs: quote + (a) test (b) CI (c) sign flip (d) two-tailed
lines = s.split('\n'); hits = [i for i, l in enumerate(lines) if l.startswith('A.append(part("(ex)", "Fake question:')]
assert len(hits) == 1
lines[hits[0]] = r'''A.append(quote('"A weight-loss drug is tested on 5 people; weights before − after are 10, 5, 5, 15, 25 lb. (a) Does the drug reduce weight? α = 0.05, hint tα = 2.132 (df 4). (b) Give a 95% CI for the mean loss (tα/2 = 2.776)."'))
A.append(part("(a)", "Does the drug reduce weight? (α = 0.05, tα = 2.132)", D(r"\bar d=\frac{10+5+5+15+25}{5}=\frac{60}{5}=12") + D(r"s_d=\sqrt{\frac{\sum(d-\bar d)^2}{n-1}}=\sqrt{\frac{(-2)^2+(-7)^2+(-7)^2+3^2+13^2}{4}}") + D(r"=\sqrt{\frac{4+49+49+9+169}{4}}=\sqrt{\frac{280}{4}}=\sqrt{70}=%s" % f4(sdd_r)) + D(r"H_0:\ \mu_d=0\qquad H_1:\ \mu_d>0\ (\text{weight went down})") + last(r"t_0=\frac{\bar d}{s_d/\sqrt n}=\frac{12}{%s/\sqrt5}=\frac{12}{%s}=%s>2.132" % (f4(sdd_r), f4(semd_r), f2(tmp)), "reject H₀ — the drug reduces weight") + say("H₀: μd = 0 vs H₁: μd &gt; 0 (right-tailed; d = before − after, so \"reduces\" means d &gt; 0). Conditions (4): random sample or matched-pairs experiment; the data are paired; the DIFFERENCES are approximately normal with no outliers (n = 5 &lt; 30) or n ≥ 30; n ≤ 0.05N. Reject H₀: there is sufficient evidence at α = 0.05 that the drug reduces weight.")))
A.append(part("(b)", "95% confidence interval for the mean weight loss (tα/2 = 2.776)", last(r"\bar d\pm t_{\alpha/2}\frac{s_d}{\sqrt n}=12\pm 2.776(%s)=12\pm %s\Rightarrow(%s,\ %s)" % (f4(semd_r), f2(Emp), f2(12-Emp), f2(12+Emp)), f"({f2(12-Emp)}, {f2(12+Emp)})") + say(f"We are 95% confident the mean weight loss is between {f2(12-Emp)} and {f2(12+Emp)} lb (0 is not inside — agrees with the test).")))
A.append(part("(c)", "Suppose instead the differences are defined d = after − before.", wd("every sign flips: d̄ = −12, H₁: μd &lt; 0 (left-tailed), t₀ = −3.21 &lt; −2.132") + ans("same decision: reject H₀")))
A.append(part("(d)", "Suppose instead: \"Does the drug CHANGE weight?\" (two-tailed, hint tα/2 = 2.776)", wd("H₁: μd ≠ 0 → reject if |t₀| &gt; 2.776") + last(r"|t_0|=3.21>2.776", "reject H₀ — the mean weight changed")))
A.append(watch("Two separate groups (treatment vs placebo) = independent → Q8/Q9. The same people twice, or matched twins = dependent → this box."))'''
s = '\n'.join(lines)

# ============================ Q5: (g) higher / (h) differs ; old (h) → (i)
repl_line('B.append(part("(g)", "Suppose instead: \\"A county official believes', r'''B.append(part("(g)", "Suppose instead: \"A county official believes the vaccination rate is HIGHER than the national 42%. Test at α = 0.05 (zα = 1.645).\"", wd("same z₀ = −2.11; only H₁ and the rejection region change. HIGHER → right-tailed → reject only if z₀ &gt; 1.645") + last(r"H_1:\ p>0.42:\ \text{reject if } z_0>1.645;\ -2.11\text{ is not} \Rightarrow \text{do not reject}", "do not reject H₀") + say("There is not sufficient evidence at α = 0.05 to conclude that the county vaccination rate is higher than 42%.")))
B.append(part("(h)", "Suppose instead: \"…believes the county rate DIFFERS from the national 42%. Test at α = 0.05 (zα/2 = 1.96).\"", wd("DIFFERS → two-tailed → compare |z₀| with zα/2 = 1.96") + last(r"H_1:\ p\ne 0.42:\ \text{reject if } |z_0|>1.96;\ |-2.11|=2.11>1.96 \Rightarrow \text{reject}", "reject H₀") + say("There is sufficient evidence at α = 0.05 to conclude that the county vaccination rate differs from 42%.")))''')
relabel('B.append(part("(h)", "Suppose instead: \\"Describe a Type I error', 'B.append(part("(i)", "Suppose instead: \\"Describe a Type I error')

# ============================ Q6: (f) more / (g) differs ; old g,h → h,i ; old (i) → (j) n=12 / (k) sigma known / (l) huge n
repl_line('B.append(part("(f)", "Suppose instead: \\"A researcher claims adults drink MORE', r'''B.append(part("(f)", "Suppose instead: \"A researcher claims adults drink MORE than 2.0 L per day. Test at α = 0.05 (tα ≈ 1.67).\"", wd("same t₀ = −2.18; MORE → right-tailed → reject only if t₀ &gt; 1.67") + last(r"H_1:\ \mu>2.0:\ \text{reject if } t_0>1.67;\ -2.18 \text{ is not} \Rightarrow \text{do not reject}", "do not reject H₀") + say("There is not sufficient evidence at α = 0.05 to conclude that adults drink more than 2.0 L per day.")))
B.append(part("(g)", "Suppose instead: \"…claims the mean amount DIFFERS from 2.0 L. Test at α = 0.05 (tα/2 ≈ 2.00).\"", wd("DIFFERS → two-tailed → compare |t₀| with tα/2 = 2.00") + last(r"H_1:\ \mu\ne 2.0:\ \text{reject if } |t_0|>2.00;\ |-2.18|=2.18>2.00 \Rightarrow \text{reject}", "reject H₀") + say("There is sufficient evidence at α = 0.05 to conclude that the mean amount adults drink differs from 2.0 L per day.")))''')
relabel('B.append(part("(g)", "Suppose instead: \\"Use the P-value approach. Hint: P(T &lt; −2.18)', 'B.append(part("(h)", "Suppose instead: \\"Use the P-value approach. Hint: P(T &lt; −2.18)')
relabel('B.append(part("(h)", "Suppose instead a small-sample TWO-tailed test at α = 0.01 (notes Ex. 7)', 'B.append(part("(i)", "Suppose instead a small-sample TWO-tailed test at α = 0.01 (notes Ex. 7)')
repl_line('B.append(part("(i)", "Suppose instead: \\"Only 12 adults were sampled', r'''B.append(part("(j)", "Suppose instead: \"Only 12 adults were sampled. What extra condition is needed?\"", say("n = 12 &lt; 30: the population must be approximately normal with no outliers; then the same t formula with df = 11 (small-sample method worked in (i), which has df = 10).")))
B.append(part("(k)", "Suppose instead: \"The population standard deviation is KNOWN to be σ = 0.55 L. Test at α = 0.05 (zα = 1.645).\"", wd("σ KNOWN → z instead of t: same steps, z critical value") + last(r"z_0=\frac{\bar x-\mu_0}{\sigma/\sqrt n}=\frac{1.85-2.0}{0.55/\sqrt{64}}=\frac{-0.15}{0.06875}=-2.18<-1.645", "reject H₀ (same conclusion as (e))")))
B.append(part("(l)", "Suppose instead a HUGE sample: \"A mean is claimed to be μ₀ = 29.3 minutes. A sample of n = 2500 gives x̄ = 29.0 and s = 8.5. Test at α = 0.05 (tα = −1.645). Is the result practically important?\"", last(r"\frac{s}{\sqrt n}=\frac{8.5}{50}=0.17\qquad t_0=\frac{29.0-29.3}{0.17}=-1.76<-1.645", "reject H₀") + say("Statistically significant, but a 0.3-minute difference is meaningless in practice — the huge n made a tiny difference significant. Statistically significant ≠ practically important.")))''')

# ============================ Q9: (d) greater / (e) differ
repl_line('B.append(part("(d)", "Suppose instead: \\"Test at α = 0.05 whether Diet A produces a GREATER', r'''B.append(part("(d)", "Suppose instead: \"Test at α = 0.05 whether Diet A produces a GREATER mean reduction than Diet B (hint tα = 1.67).\"", D(r"H_0:\ \mu_1=\mu_2\qquad H_1:\ \mu_1>\mu_2\ (\text{right-tailed})") + last(r"t_0=\frac{\bar x_1-\bar x_2}{SE}=\frac{5.4}{%s}=%s>1.67" % (f4(se9r), f2(t9)), "reject H₀") + say("There is sufficient evidence at α = 0.05 that Diet A produces a greater mean cholesterol reduction than Diet B.")))
B.append(part("(e)", "Suppose instead: \"Test at α = 0.05 whether the two diets DIFFER in mean reduction (hint tα/2 = 2.00).\"", wd("same t₀; DIFFER → two-tailed → reject if |t₀| &gt; 2.00") + last(r"|t_0|=%s>2.00" % f2(t9), "reject H₀") + say("There is sufficient evidence at α = 0.05 that the mean cholesterol reductions of the two diets differ.")))''')

open(p, 'w').write(s)
# finalize.sh: side-B end marker now lives in Q9(e)
f = '/tmp/claude-0/s/622945319682/scratchpad/final/finalize.sh'; t = open(f).read()
assert "grep -c 'lowers cholesterol more'" in t
open(f, 'w').write(t.replace("grep -c 'lowers cholesterol more'", "grep -c 'diets differ'"))
print('patch15 ok')
