def sub1(s, old, new, tag):
    assert s.count(old) == 1, (tag, s.count(old)); return s.replace(old, new)
R = [
# 1 Q1(g)
('''A.append(part("(g)", "Suppose instead: \\"…what if only 10 patients were sampled?\\"", say("n = 10 &lt; 30 and the population is skewed, so the shape of the sampling distribution of x̄ is unknown and the probability cannot be computed. (The CLT needs n ≥ 30 unless the population itself is normal.)")))''',
 '''A.append(part("(g)", "Suppose instead the population is SKEWED and the sample is SMALL: \\"Weight gain in pregnancy averages 30 lb with SD 12.9 lb and is skewed right. Only 10 underweight patients are sampled; they average 36.2 lb. Can you find the probability of this?\\"", say("n = 10 &lt; 30 and the population is skewed right, so the shape of the sampling distribution of x̄ is unknown → the normal table cannot be used and the probability cannot be computed. (The CLT needs n ≥ 30 unless the population itself is normal; the batteries in the main question ARE normal, which is why n = 10 was fine in (c) and (d).)")))''', "q1g"),
# 2 Q2(c)
('wd("p = 0.25, n = 200 → σp̂ first. \\"more than\\" → 1 − left area")', 'wd("p = 0.25, n = 200; check 200(0.25)(0.75) = 37.5 ≥ 10 → normal → σp̂ first. \\"more than\\" → 1 − left area")', "q2c"),
# 3 Q2(d)
('wd("p = 0.25, n = 200 → σp̂ first. \\"between\\" → two z-scores → bigger left area − smaller left area")', 'wd("p = 0.25, n = 200; check 200(0.25)(0.75) = 37.5 ≥ 10 → normal → σp̂ first. \\"between\\" → two z-scores → bigger left area − smaller left area")', "q2d"),
# 4/5 Q3(j)
('''A.append(part("(j)", "Suppose instead: \\"Does your 95% interval support the claim that 30% of adults were vaccinated?\\"", wd(f"build the interval the question names, then ask: is 0.30 inside it? 95%: {f4(ph3r)} ± 1.96({f4(se3r)}) = ({f4(lo3)}, {f4(hi3)})") + ans(f"0.30 is outside → the claim is NOT supported at 95% (with the 99% interval ({f4(round(ph3r-E3_99,4))}, {f4(round(ph3r+E3_99,4))}) it would be supported)")))''',
 '''A.append(part("(j)", "Suppose instead: \\"Does a 95% confidence interval (zα/2 = 1.96) support the claim that 30% of adults were vaccinated?\\"", wd("build the interval from scratch, then ask: is 0.30 inside it?") + D(r"\\hat p=\\frac{512}{1850}=%s\\qquad SE=\\sqrt{\\frac{%s(%s)}{1850}}=%s" % (f4(ph3r), f4(ph3r), f4(1-ph3r), f4(se3r))) + last(r"E=1.96(%s)=%s\\Rightarrow %s\\pm %s=(%s,\\ %s)" % (f4(se3r), f4(E3), f4(ph3r), f4(E3), f4(lo3), f4(hi3)), "0.30 is outside → NOT supported at 95%") + say(f"0.30 is not inside ({f4(lo3)}, {f4(hi3)}) (it is above {f4(hi3)}), so the data do not support the claim that 30% of adults were vaccinated.")))''', "q3j"),
# 6/7 Q3(l)
('''A.append(part("(l)", "Suppose instead a PERCENT is given instead of a count: \\"27.7% of 1,850 adults were vaccinated.\\"", wd("p̂ = 0.277 directly; for the np̂(1 − p̂) check use x = 0.277(1850) ≈ 512; then the same steps as (b)–(e)")))''',
 '''A.append(part("(l)", "Suppose instead a PERCENT is given instead of a count: \\"27.7% of 1,850 adults were vaccinated. Construct a 95% confidence interval for p (zα/2 = 1.96).\\"", wd("p̂ = 0.277 directly (no division); the condition check uses p̂: np̂(1 − p̂) = 1850(0.277)(0.723) = 370.5 ≥ 10 ✓") + D(r"SE=\\sqrt{\\frac{0.277(0.723)}{1850}}=\\sqrt{0.0001083}=0.0104\\qquad E=1.96(0.0104)=0.0204") + last(r"0.277\\pm 0.0204\\Rightarrow(0.2566,\\ 0.2974)", "(0.2566, 0.2974)") + say("We are 95% confident that the true proportion of all adults who were vaccinated is between 0.2566 and 0.2974.")))''', "q3l"),
# 9 Q4(i)
('say("conditions and the interpretation sentence are written the same way as (a) and (c).")',
 'say(f"Conditions: (1) the 48 employees are a simple random sample, (2) n = 48 ≥ 30 so x̄ is approximately normal by the CLT, (3) 48 is under 5% of all employees; σ is KNOWN, so use z (no df). We are 95% confident that the mean number of cups per day for all office employees is between {f2(lo4z)} and {f2(hi4z)}.")', "q4i"),
# 10 Q5(g)
('n = 300, x = 108. Test at α = 0.05 (zα = 1.645).\\"", wd("\\"higher\\" → right-tailed', 'n = 300, x = 108. Test at α = 0.05 (zα = 1.645; the area left of z = −2.11 is 0.0174).\\"", wd("\\"higher\\" → right-tailed', "q5g-q"),
('(P-value version: P = 1 − {f4(pv5)} = {f4(1-pv5)} &gt; 0.05 → same.)', '(P-value: right tail = 1 − {f4(pv5)} = {f4(1-pv5)} &gt; 0.05 → same.)', "q5g-p"),
# 11 Q5(i)
('''B.append(part("(i)", "Suppose instead: \\"Describe a Type I error and a Type II error in the context of this study.\\"", say("Type I (probability α = 0.05): concluding the county's rate is lower than 42% when it is not. Type II: failing to detect that it really is lower. After REJECTING only a Type I error is possible; after NOT rejecting only a Type II.")))''',
 '''B.append(part("(i)", "Also asked, for the original left-tailed test (H₁: p &lt; 0.42): \\"Describe a Type I error and a Type II error in the context of this study.\\"", say("Type I (probability α = 0.05): concluding the county's rate is lower than 42% when it is not. Type II: not rejecting H₀ (finding no evidence the rate is below 42%) when the county rate really is lower. After REJECTING only a Type I error is possible; after NOT rejecting only a Type II.")))''', "q5i"),
# 12 Q6(h)
('''B.append(part("(h)", "Suppose instead: \\"Use the P-value approach. Hint: P(T &lt; −2.18) = 0.0165 with df = 63.\\"", wd("H₁: μ &lt; 2.0 (left-tailed) → P-value = area to the LEFT of t₀ = the hint")''',
 '''B.append(part("(h)", "Suppose instead: \\"Use the P-value approach for the original test (do adults drink LESS than 2.0 L? n = 64, x̄ = 1.85, s = 0.55, α = 0.05). Hint: P(T &lt; −2.18) = 0.0165 with df = 63.\\"", wd("H₀: μ = 2.0, H₁: μ &lt; 2.0 (left-tailed) → P-value = area to the LEFT of t₀ = the hint")''', "q6h-q"),
('''last(r"P\\text{-value}=P(T<%s)=0.0165<0.05" % f2(t6), "reject H₀ (same conclusion as (e))")))''',
 '''last(r"P\\text{-value}=P(T<%s)=0.0165<0.05" % f2(t6), "reject H₀") + say("Reject H₀. There is sufficient evidence at α = 0.05 that adults drink less than 2.0 L of water per day (same conclusion as (e)).")))''', "q6h-say"),
# 13 Q6(k)
('say("Statistically significant, yet 0.3 minutes is meaningless in practice: the huge n made a tiny difference significant. Significant ≠ practically important.")',
 'say("Reject H₀: there is sufficient evidence at α = 0.05 that the mean is less than 29.3 minutes. Yet 0.3 minutes is meaningless in practice: the huge n made a tiny difference significant. Significant ≠ practically important.")', "q6k"),
# 14 Q7(f)
('INCREASED from 2021 to 2025. Hint zα = 1.28.\\""', 'INCREASED from 2021 to 2025. Hint zα = 1.28; the area left of z = 0.28 is 0.6103.\\""', "q7f-q"),
('(P-value: 1 − 0.6103 = 0.3897 &gt; 0.10 → same.)', '(P-value: area right of 0.28 = 1 − 0.6103 = 0.3897 &gt; 0.10 → same.)', "q7f-p"),
# 15 Q8(g)
('wd("two-tailed → P-value = 2 × the tail area of t₀")', 'wd("H₀: μA = μB, H₁: μA ≠ μB; two-tailed → P-value = 2 × the tail area of t₀")', "q8g"),
]
for fn in ["content_v2.py", "build_final_sheet.py"]:
    s = open(fn).read()
    for old, new, tag in R: s = sub1(s, old, new, tag)
    open(fn, "w").write(s); print("patched", fn)
