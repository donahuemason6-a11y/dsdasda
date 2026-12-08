def sub1(s, old, new, tag):
    assert s.count(old) == 1, (tag, s.count(old)); return s.replace(old, new)
for fn in ["content_v2.py", "build_final_sheet.py"]:
    s = open(fn).read()
    # remove Q6(i) Snickers, re-letter j,k,l -> i,j,k
    i = s.index('B.append(part("(i)", "Suppose instead a small-sample TWO-tailed test'); j = s.index('\n', i) + 1
    s = s[:i] + s[j:]
    a = s.index('Q6 (10 pts)'); b = s.index('Q7 (8 pts)')
    seg = s[a:b]
    for old, new in [('part("(j)",', 'part("(i)",'), ('part("(k)",', 'part("(j)",'), ('part("(l)",', 'part("(k)",')]:
        assert seg.count(old) == 1, (fn, old); seg = seg.replace(old, new)
    # compress huge-sample part
    i = seg.index('B.append(part("(k)", "Suppose instead a HUGE sample'); j = seg.index('\n', i) + 1
    seg = seg[:i] + '''B.append(part("(k)", "Suppose instead a HUGE sample: \\"μ₀ = 29.3 minutes; n = 2500, x̄ = 29.0, s = 8.5. Is the mean LESS? α = 0.05 (tα = −1.645). Is the result practically important?\\"", last(r"H_1:\\ \\mu<29.3;\\quad t_0=\\frac{29.0-29.3}{8.5/\\sqrt{2500}}=\\frac{-0.3}{0.17}=-1.76<-1.645", "reject H₀") + say("Statistically significant, yet 0.3 minutes is meaningless in practice: the huge n made a tiny difference significant. Significant ≠ practically important.")))
''' + seg[j:]
    s = s[:a] + seg + s[b:]
    # HT box: drop the notes example at the end of CI<->test
    s = sub1(s, ' — notes: 95% CI for teens texting (0.268, 0.320), H₀: p = 0.34 → outside → reject at α = 0.05.</div>', '.</div>', "ht-tail")
    # H0/H1 box: shorten 4 and 5
    s = sub1(s, ' ④ Two groups: group 1 = the group written first in the subtraction (else the row listed first); the key word describes group 1 ("A shorter than B" → μA &lt; μB). ⑤ The tail then fixes the rest: one tail → zα / tα and P = one tail area; two tails → zα/2 / tα/2 and P = 2 × tail area.</div>',
               ' ④ Two groups: group 1 = the group written first in the subtraction (else listed first); the key word describes group 1 ("A shorter than B" → μA &lt; μB). ⑤ The tail fixes the rest: one tail → zα / tα, P = one tail area; two tails → zα/2 / tα/2, P = 2 × tail area.</div>', "hy45")
    open(fn, "w").write(s); print("patched", fn)
fn = "build_final_sheet.py"; s = open(fn).read()
s = sub1(s, ".katex { font-size: 0.93em; white-space: nowrap; }", ".katex { font-size: 0.91em; white-space: nowrap; }", "katex")
open(fn, "w").write(s); print("css patched")
