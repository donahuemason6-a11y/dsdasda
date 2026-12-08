def sub1(s, old, new, tag):
    assert s.count(old) == 1, (tag, s.count(old)); return s.replace(old, new)
NEW = '''B.append('<h2>Q8 — WHICH H₁? (H₀ is ALWAYS μA = μB; the key word in the claim picks H₁)</h2>')
B.append('<table class="num hy2"><tr><th class="l">the claim says…</th><th>H₁</th><th>tail</th><th>reject H₀ if</th></tr>'
 '<tr><td class="l">"DIFFERENT / differ / not the same" (practice final)</td><td>μA ≠ μB</td><td>two</td><td>|t₀| &gt; tα/2</td></tr>'
 '<tr><td class="l">"A is SHORTER / less / lower / smaller than B"</td><td>μA &lt; μB</td><td>left</td><td>t₀ &lt; −tα</td></tr>'
 '<tr><td class="l">"A is LONGER / greater / higher / more than B"</td><td>μA &gt; μB</td><td>right</td><td>t₀ &gt; tα</td></tr></table>')
B.append(wd('H₀ never changes (μA − μB = 0 is the same H₀); only H₁ changes. The direction word describes the group named FIRST: "B is shorter than A" = μB &lt; μA = μA &gt; μB. Use the question\\'s subscripts (A/B or 1/2); group 1 = the row listed first.'))
'''
for fn in ["content_v2.py", "build_final_sheet.py"]:
    s = open(fn).read()
    i = s.index("B.append(part(\"(c)\", \"ABOVE but hint given as a RIGHT area")
    j = s.index('\n', i) + 1
    s = s[:i] + s[i:j] + NEW + s[j:]
    s = sub1(s, 'Group 1 = the row listed first (A) unless the question writes μB − μA.</div>', 'Group 1 = the row listed first (A) unless the question writes μB − μA. Which H₁? → table at the end of side B.</div>', "q8spot")
    open(fn, "w").write(s); print("patched", fn)
fn = "finalize.sh"; s = open(fn).read()
s = sub1(s, "grep -c 'no evidence the group differs'", "grep -c 'direction word describes'", "endB")
open(fn, "w").write(s); print("finalize patched")
