def sub1(s, old, new, tag):
    assert s.count(old) == 1, (tag, s.count(old)); return s.replace(old, new)
for fn in ["content_v2.py", "build_final_sheet.py"]:
    s = open(fn).read()
    i = s.index("A.append('<h2>WHICH TAIL?")
    blk = []
    for ln in s[i:].split('\n'):
        if ln.startswith("A.append('<h2>Q3"): break
        if ln.startswith("A.append("): blk.append(ln)
        else: break
    assert len(blk) == 5, (fn, len(blk))
    block = '\n'.join(blk) + '\n'
    s = s.replace(block, '', 1)
    bblock = block.replace("A.append(", "B.append(")
    # append at the very end of the B content: right after the Q9(e) line
    anchor = 'say("There is sufficient evidence at α = 0.05 that the mean cholesterol reductions of the two diets differ.")))\n'
    s = sub1(s, anchor, anchor + bblock, "q9e")
    s = sub1(s, '(rule + more examples: WHICH TAIL box below)', '(rule + more examples: WHICH TAIL box, end of side B)', "q2b-ptr")
    open(fn, "w").write(s); print("patched", fn)
fn = "build_final_sheet.py"; s = open(fn).read()
s = sub1(s, "SIDE A — Q1 x̄ · Q2 p̂ · which tail · Q3 CI for p · Q4 CI for μ · matched pairs '", "SIDE A — Q1 x̄ · Q2 p̂ · Q3 CI for p · Q4 CI for μ · matched pairs '", "h1a")
s = sub1(s, "SIDE B — HYPOTHESIS TESTS: H₀/H₁ · Q5 z-test for p · Q6 t-test for μ · Q7 two proportions · Q8–Q9 two means '", "SIDE B — HYPOTHESIS TESTS: H₀/H₁ · Q5 z-test for p · Q6 t-test for μ · Q7 two proportions · Q8–Q9 two means · WHICH TAIL (Q1/Q2) '", "h1b")
s = sub1(s, "table.hy2 { margin: 0 0 2pt 0; font-size: 0.95em; }", "table.hy2 { margin: 0 0 2pt 0; font-size: 1em; }", "hy2")
open(fn, "w").write(s)
fn = "finalize.sh"; s = open(fn).read()
s = sub1(s, "grep -c 'reductions of the two diets differ'", "grep -c 'no evidence the group differs'", "endB")
open(fn, "w").write(s); print("finalize patched")
