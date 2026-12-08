def sub1(s, old, new, tag):
    assert s.count(old) == 1, (tag, s.count(old)); return s.replace(old, new)
for fn in ["content_v2.py", "build_final_sheet.py"]:
    s = open(fn).read()
    s = sub1(s, "B.append('<h2>Q8 — WHICH H₁? (H₀ is ALWAYS μA = μB; the key word in the claim picks H₁)</h2>')\nB.append('<table class=\"num hy2\"><tr><th class=\"l\">the claim says…</th>",
               "B.append('<table class=\"num hy2\" style=\"margin-top:2pt\"><tr><th class=\"l\" colspan=\"4\">Q8 — WHICH H₁? H₀ is ALWAYS μA = μB (same as μA − μB = 0); the key word in the claim picks H₁</th></tr><tr><th class=\"l\">the claim says…</th>", "h2->caption")
    s = sub1(s, '''B.append(wd('H₀ never changes (μA − μB = 0 is the same H₀); only H₁ changes. The direction word describes the group named FIRST: "B is shorter than A" = μB &lt; μA = μA &gt; μB. Use the question\\'s subscripts (A/B or 1/2); group 1 = the row listed first.'))''',
               '''B.append(wd('The direction word describes the group named FIRST: "B is shorter than A" = μB &lt; μA = μA &gt; μB. Use the question\\'s subscripts (A/B or 1/2).'))''', "wd")
    # drop the not-unusual one-liner at the end of WHICH TAIL (c); the RULE line covers it
    i = s.index('wd("Not unusual example:'); j = s.index('")', i) + 2
    assert s[j:j+1] == ')' or True
    before = s[:i]; after = s[j:]
    # remove the preceding ' + ' joiner
    assert before.endswith(' + '), (fn, before[-20:])
    s = before[:-3] + after
    open(fn, "w").write(s); print("patched", fn)
