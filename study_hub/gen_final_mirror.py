"""Mirror of the STA2023 practice final: 9 questions, same structure and points, new scenarios and numbers.
Numeric parts get number/numbers/choice checks; written parts get an 'ai' check (rubric + model answer)."""
import json, math
from math import erf, sqrt
Phi = lambda z: 0.5 * (1 + erf(z / sqrt(2)))
L = lambda z: round(Phi(z), 4)
f4 = lambda v: f"{v:.4f}"
f2 = lambda v: f"{v:.2f}"
def num(v, tol, label=None):
    d = {"type": "number", "value": round(v, 4), "tol": tol}
    if label: d["label"] = label
    return d
def nums(fields): return {"type": "numbers", "fields": [{"label": l, "value": round(v, 4), "tol": t} for l, v, t in fields]}
def choice(options, correct): return {"type": "choice", "options": options, "correct": correct}
def ai(rubric, model, tol_note=""): return {"type": "ai", "rubric": rubric, "model": model, "tol": tol_note}
Q = []

# ---------------- Q1 sampling distribution of x-bar
mu, sd, n = 48, 12, 16
za = round((55 - mu) / sd, 2); pa = round(1 - L(za), 4)
se = sd / sqrt(n); zc = round((55 - mu) / se, 2); pc = round(1 - L(zc), 4)
Q.append({"points": 6, "prompt": f"Question 1 (6 points): Bookshelf Assembly Study\nThe time to assemble a certain bookshelf is approximately normally distributed with mean μ = {mu} minutes and standard deviation σ = {sd} minutes.\nHints: the area to the left of z = {za:.2f} is {L(za):.4f}; the area to the left of z = {zc:.2f} is {L(zc):.4f}.",
  "parts": [
   {"label": "(a) 2 pt", "question": "What is the probability that a randomly selected customer takes more than 55 minutes? Is this result unusual? (Type the probability.)", "answer": f4(pa), "check": num(pa, 0.0006),
    "solution": f"one value → use σ = {sd}\nz = (55 − {mu})/{sd} = {za:.2f} → hint: left area {L(za):.4f}\nP(X > 55) = 1 − {L(za):.4f} = {f4(pa)}\n{f4(pa)} is not below 0.05 → not unusual"},
   {"label": "(b) 2 pt", "question": f"Describe the sampling distribution of the sample mean x̄ for random samples of n = {n} customers (shape, mean, standard error). Write your description in the box.", "answer": f"approximately normal (population is normal), μx̄ = {mu}, σx̄ = {sd}/√{n} = {se:g}",
    "check": ai(f"Must state THREE things: (1) the shape is normal / approximately normal, with the reason that the population is normal (or n is irrelevant because the population is normal); (2) the mean of x̄ equals the population mean {mu} minutes; (3) the standard error (standard deviation of x̄) = σ/√n = {sd}/√{n} = {se:g} minutes. Full credit needs all three with the correct numbers; a missing shape or wrong SE (e.g. {sd}) is not full credit.",
                f"x̄ is approximately normally distributed because the population is normal, with mean μx̄ = μ = {mu} minutes and standard error σx̄ = σ/√n = {sd}/√{n} = {se:g} minutes."),
    "solution": f"μx̄ = μ = {mu}\nσx̄ = σ/√n = {sd}/√{n} = {se:g}\nShape: normal, because the population is normal (any n works)."},
   {"label": "(c) 2 pt", "question": f"What is the probability that a random sample of {n} customers has a sample mean assembly time greater than 55 minutes? Is this unusual? (Type the probability.)", "answer": f4(pc), "check": num(pc, 0.0006),
    "solution": f"sample mean → use σx̄ = {se:g}\nz = (55 − {mu})/{se:g} = {zc:.2f} → hint: left area {L(zc):.4f}\nP(x̄ > 55) = 1 − {L(zc):.4f} = {f4(pc)}\n{f4(pc)} < 0.05 → unusual (averages vary less than single values)"}]})

# ---------------- Q2 sampling distribution of p-hat
p, n2 = 0.38, 150
sep = sqrt(p * (1 - p) / n2); sepr = round(sep, 4)
z2a = round((0.45 - p) / sepr, 2); p2a = round(1 - L(z2a), 4)
ph = round(42 / 150, 4); z2b = round((ph - p) / sepr, 2); p2b = L(z2b)
Q.append({"points": 4, "prompt": f"Question 2 (4 points): Dog Ownership Study\nAccording to a national survey, {int(p*100)}% of adults own a dog.\nHints: the area to the left of z = {z2a:.2f} is {L(z2a):.4f}; the area to the left of z = {z2b:.2f} is {L(z2b):.4f}. Use the sampling distribution of p̂: μp̂ = p and σp̂ = √(p(1 − p)/n).",
  "parts": [
   {"label": "(a) 2 pt", "question": f"In a random sample of {n2} adults, what is the probability that more than 45% own a dog?", "answer": f4(p2a), "check": num(p2a, 0.0006),
    "solution": f"check: np(1 − p) = {n2}({p})({1-p:.2f}) = {n2*p*(1-p):.1f} ≥ 10 → normal\nσp̂ = √({p}({1-p:.2f})/{n2}) = √{p*(1-p)/n2:.7f} = {sepr:.4f}\nz = (0.45 − {p})/{sepr:.4f} = {z2a:.2f} → left {L(z2a):.4f}\nP(p̂ > 0.45) = 1 − {L(z2a):.4f} = {f4(p2a)}"},
   {"label": "(b) 2 pt", "question": f"A random sample of {n2} residents of one city finds 42 dog owners. What might you conclude about this city compared with all adults? Show the probability you used and state your conclusion in the box.", "answer": f"p̂ = 42/150 = {ph:.2f}; z = {z2b:.2f}; P(p̂ ≤ {ph:.2f}) = {f4(p2b)} < 0.05 → unusual → this city's residents are LESS likely to own a dog than adults nationally",
    "check": ai(f"Must (1) compute p̂ = 42/150 = 0.28; (2) get z = (0.28 − 0.38)/0.0396 ≈ −2.53 and the probability P(p̂ ≤ 0.28) ≈ 0.0057 (accept 0.0055–0.0060); (3) say this is unusual because it is below 0.05; (4) conclude that residents of this city appear LESS likely to own a dog than adults nationally (the city differs from the population). A conclusion of 'more likely' or 'no difference' is wrong.",
                f"p̂ = 42/150 = 0.28. z = (0.28 − 0.38)/0.0396 = −2.53, so P(p̂ ≤ 0.28) = 0.0057 < 0.05. Getting a sample proportion this low would be unusual if the city were like the nation, so the city's residents appear less likely to own a dog than adults nationally."),
    "solution": f"p̂ = 42/150 = {ph:.2f}\nz = ({ph:.2f} − {p})/{sepr:.4f} = {z2b:.2f} → left area {f4(p2b)}\n{f4(p2b)} < 0.05 → unusual → the city's residents appear LESS likely to own a dog than adults nationally"}]})

# ---------------- Q3 CI for p
x3, n3 = 403, 1240; p3 = round(x3 / n3, 4)
se3 = round(sqrt(p3 * (1 - p3) / n3), 4); E3 = round(1.96 * se3, 4); lo3, hi3 = round(p3 - E3, 4), round(p3 + E3, 4)
n3need = math.ceil(p3 * (1 - p3) * (1.96 / 0.025) ** 2)
Q.append({"points": 12, "prompt": f"Question 3 (12 points): Sleep Study\nA survey of {n3:,} college students found that {x3} of them sleep fewer than 6 hours on weeknights. Use zα/2 = 1.96 for 95% confidence.",
  "parts": [
   {"label": "(a) 1 pt", "question": "Find the point estimate of the population proportion of college students who sleep fewer than 6 hours.", "answer": f4(p3), "check": num(p3, 0.0006), "solution": f"p̂ = x/n = {x3}/{n3} = {f4(p3)}"},
   {"label": "(b) 2 pt", "question": "Verify that the conditions for constructing a confidence interval for a population proportion are satisfied. Write them in the box.", "answer": f"random sample ✓; np̂(1 − p̂) = {n3}({p3})({1-p3:.4f}) = {n3*p3*(1-p3):.1f} ≥ 10 ✓; n ≤ 0.05N ✓",
    "check": ai(f"Must list and check all three: (1) the data come from a random sample; (2) np̂(1 − p̂) ≥ 10, with the computation {n3}({p3})({1-p3:.4f}) ≈ {n3*p3*(1-p3):.0f} (accept 270–274) ≥ 10; (3) the sample is less than 5% of the population (n ≤ 0.05N) so observations are independent. Missing the numeric check or one of the three conditions is not full credit.",
                f"(1) The {n3:,} students are a random sample. (2) np̂(1 − p̂) = {n3}({p3})({1-p3:.4f}) = {n3*p3*(1-p3):.1f} ≥ 10, so p̂ is approximately normal. (3) {n3:,} students is less than 5% of all college students (n ≤ 0.05N), so the observations are independent."),
    "solution": f"(1) random sample ✓\n(2) np̂(1 − p̂) = {n3}({p3})({1-p3:.4f}) = {n3*p3*(1-p3):.1f} ≥ 10 ✓\n(3) n ≤ 0.05N: {n3:,} is under 5% of all college students ✓"},
   {"label": "(c) 4 pt", "question": "Construct a 95% confidence interval for this proportion. Enter the lower and upper bounds.", "answer": f"({f4(lo3)}, {f4(hi3)})", "check": nums([("lower", lo3, 0.0015), ("upper", hi3, 0.0015)]),
    "solution": f"SE = √(p̂(1 − p̂)/n) = √({p3}({1-p3:.4f})/{n3}) = √{p3*(1-p3)/n3:.8f} = {se3:.4f}\nE = 1.96({se3:.4f}) = {E3:.4f}\np̂ ± E = {p3} ± {E3:.4f} → ({f4(lo3)}, {f4(hi3)})"},
   {"label": "(d) 2 pt", "question": "Interpret the confidence interval in context. Write your sentence in the box.", "answer": f"We are 95% confident that the true proportion of all college students who sleep fewer than 6 hours on weeknights is between {f4(lo3)} and {f4(hi3)}.",
    "check": ai(f"Must say: 95% confident (or 95% confidence) + 'the true/population proportion of ALL college students who sleep fewer than 6 hours' + is between {lo3} and {hi3} (accept bounds within ±0.002, or as percents {100*lo3:.1f}% to {100*hi3:.1f}%). Wrong: '95% probability that p is in the interval', '95% of students', or interpreting about the sample.",
                f"We are 95% confident that the true proportion of all college students who sleep fewer than 6 hours on weeknights is between {f4(lo3)} and {f4(hi3)}."),
    "solution": f"We are 95% confident that the true proportion of all college students who sleep fewer than 6 hours on weeknights is between {f4(lo3)} and {f4(hi3)} (about {100*lo3:.1f}% to {100*hi3:.1f}%)."},
   {"label": "(e) 3 pt", "question": "Determine the sample size needed to estimate the proportion with a margin of error of 2.5% at the 95% confidence level, using the point estimate from part (a).", "answer": str(n3need), "check": num(n3need, 0.5),
    "solution": f"n = p̂(1 − p̂)(zα/2 / E)² = {p3}({1-p3:.4f})(1.96/0.025)² = {p3*(1-p3):.4f}({(1.96/0.025)**2:.2f}) = {p3*(1-p3)*(1.96/0.025)**2:.1f} → round UP → {n3need}"}]})

# ---------------- Q4 CI for mu
n4, xb4, s4, t4 = 36, 27.4, 9.6, 2.03
sem4 = s4 / sqrt(n4); E4 = round(t4 * sem4, 2); lo4, hi4 = round(xb4 - E4, 2), round(xb4 + E4, 2)
Q.append({"points": 8, "prompt": f"Question 4 (8 points): Commute Time Study\nA random sample of n = {n4} commuters was asked how long their commute takes. The sample mean and sample standard deviation were x̄ = {xb4} minutes and s = {s4} minutes.\nHint: for 95% confidence with df = {n4-1}, use tα/2 ≈ {t4}.",
  "parts": [
   {"label": "(a) 2 pt", "question": "State the assumptions/conditions required to construct a confidence interval for the population mean in this setting. Write them in the box.", "answer": "random sample; n = 36 ≥ 30 so x̄ is approximately normal by the CLT (no outliers); n ≤ 0.05N (independent); σ unknown → t with df = 35",
    "check": ai("Must include: (1) simple random sample; (2) the population is normal OR the sample size is large (n = 36 ≥ 30, Central Limit Theorem) with no outliers; (3) the sample is less than 5% of the population / observations independent. Mentioning that σ is unknown so the t-distribution with df = 35 is used is a plus but not required. Missing the n ≥ 30 / normality condition is not full credit.",
                "(1) The 36 commuters are a simple random sample. (2) n = 36 ≥ 30, so by the Central Limit Theorem the sampling distribution of x̄ is approximately normal (no outliers). (3) 36 is less than 5% of all commuters, so the observations are independent. Because σ is unknown we use t with df = 35."),
    "solution": "(1) random sample ✓\n(2) n = 36 ≥ 30 → CLT → x̄ approximately normal (no outliers) ✓\n(3) n ≤ 0.05N → independent ✓\nσ unknown → t-distribution, df = n − 1 = 35"},
   {"label": "(b) 4 pt", "question": "Construct a 95% confidence interval for the mean commute time of all commuters. Enter the lower and upper bounds (2 decimals).", "answer": f"({f2(lo4)}, {f2(hi4)}) minutes", "check": nums([("lower", lo4, 0.03), ("upper", hi4, 0.03)]),
    "solution": f"s/√n = {s4}/√{n4} = {s4}/{sqrt(n4):g} = {sem4:.4f}\nE = tα/2 · s/√n = {t4}({sem4:.4f}) = {E4:.2f}\nx̄ ± E = {xb4} ± {E4:.2f} → ({f2(lo4)}, {f2(hi4)})"},
   {"label": "(c) 2 pt", "question": "Interpret your confidence interval in context. Write your sentence in the box.", "answer": f"We are 95% confident that the mean commute time of all commuters is between {f2(lo4)} and {f2(hi4)} minutes.",
    "check": ai(f"Must say: 95% confident + 'the (population) mean commute time of ALL commuters' + between {lo4} and {hi4} minutes (accept ±0.05). Wrong: '95% of commuters', '95% probability', or a statement about the sample mean.",
                f"We are 95% confident that the mean commute time of all commuters is between {f2(lo4)} and {f2(hi4)} minutes."),
    "solution": f"We are 95% confident that the mean commute time of all commuters is between {f2(lo4)} and {f2(hi4)} minutes."}]})

# ---------------- Q5 z-test for p (right-tailed)
p0, n5, x5 = 0.30, 250, 92; ph5 = round(x5 / n5, 4)
se5 = round(sqrt(p0 * (1 - p0) / n5), 4); z5 = round((ph5 - p0) / se5, 2)
Q.append({"points": 10, "prompt": f"Question 5 (10 points): Exercise Study\nNationally, the proportion of adults who exercise regularly is p₀ = {p0}. A health official believes the proportion in her city is HIGHER than the national proportion. A random sample of n = {n5} adults from the city found that x = {x5} exercise regularly. Use α = 0.05.\nHint: you may use zα = 1.645.",
  "parts": [
   {"label": "(a) 2 pt", "question": "State the null and alternative hypotheses and identify the type of test. Write them in the box.", "answer": "H₀: p = 0.30 vs H₁: p > 0.30; right-tailed one-sample z-test for a population proportion",
    "check": ai("Must have H0: p = 0.30 (equality) and H1: p > 0.30 (greater than), AND identify the test as right-tailed (upper-tailed) and as a test about a population proportion (z-test). H1 with < or ≠, or H0 written with an inequality, is wrong. Using p̂ or 0.368 in the hypotheses is wrong.",
                "H₀: p = 0.30 versus H₁: p > 0.30. Because the official believes the proportion is higher, this is a right-tailed one-sample z-test for a population proportion."),
    "solution": "H₀: p = 0.30\nH₁: p > 0.30  (\"higher\" → right-tailed)\nOne-sample z-test for a population proportion"},
   {"label": "(b) 2 pt", "question": "Check the assumptions for a one-sample z-test for a population proportion. Write them in the box.", "answer": f"random sample ✓; np₀(1 − p₀) = {n5}({p0})({1-p0:.2f}) = {n5*p0*(1-p0):.1f} ≥ 10 ✓; n ≤ 0.05N ✓",
    "check": ai(f"Must check: (1) random sample; (2) np0(1 − p0) ≥ 10 using p0 = 0.30 (NOT p̂): {n5}(0.30)(0.70) = {n5*p0*(1-p0):.1f} ≥ 10; (3) n ≤ 0.05N (the 250 adults are under 5% of the city's adults, independence). Using p̂ = 0.368 in the check is a minor error (note it) but accept if the three conditions are present.",
                f"(1) The {n5} adults are a random sample. (2) np₀(1 − p₀) = {n5}(0.30)(0.70) = {n5*p0*(1-p0):.1f} ≥ 10. (3) {n5} is less than 5% of the city's adults (n ≤ 0.05N), so the observations are independent."),
    "solution": f"(1) random sample ✓\n(2) np₀(1 − p₀) = {n5}({p0})({1-p0:.2f}) = {n5*p0*(1-p0):.1f} ≥ 10 ✓ (use p₀, not p̂)\n(3) n ≤ 0.05N ✓"},
   {"label": "(c) 3 pt", "question": "Compute the test statistic z.", "answer": f"z₀ = {z5:.2f}", "check": num(z5, 0.02, "z"),
    "solution": f"p̂ = {x5}/{n5} = {ph5:.3f}\nSE = √(p₀(1 − p₀)/n) = √({p0}({1-p0:.2f})/{n5}) = √{p0*(1-p0)/n5:.6f} = {se5:.4f}\nz₀ = (p̂ − p₀)/SE = ({ph5:.3f} − {p0})/{se5:.4f} = {ph5-p0:.3f}/{se5:.4f} = {z5:.2f}"},
   {"label": "(d) 2 pt", "question": "Using the critical value approach (zα = 1.645), determine the rejection region and whether to reject H₀.", "answer": "rejection region z > 1.645; z₀ = 2.34 is inside → reject H₀", "check": choice(["Reject H₀", "Do not reject H₀"], "Reject H₀"),
    "solution": f"right-tailed → rejection region z > 1.645\nz₀ = {z5:.2f} > 1.645 → in the rejection region → reject H₀"},
   {"label": "(e) 1 pt", "question": "State your conclusion in context. Write it in the box.", "answer": "There is sufficient evidence at α = 0.05 to conclude that the proportion of adults in this city who exercise regularly is higher than the national proportion of 0.30.",
    "check": ai("Must say: reject H0 / there IS sufficient evidence, at the 0.05 level, that the proportion of adults in the city who exercise regularly is HIGHER (greater) than 0.30 / the national proportion. Saying 'accept H1' without 'sufficient evidence' is acceptable if the direction and context are right; 'not enough evidence' or 'equal' is wrong; a conclusion with no context (no mention of exercise/city) is incomplete.",
                "Reject H₀. There is sufficient evidence at the α = 0.05 level of significance to conclude that the proportion of adults in this city who exercise regularly is higher than the national proportion of 0.30."),
    "solution": "Reject H₀. There is sufficient evidence at α = 0.05 to conclude that the proportion of adults in this city who exercise regularly is higher than 30%."}]})

# ---------------- Q6 t-test for mu (left-tailed)
mu0, n6, xb6, s6 = 18.0, 49, 17.82, 0.63
sem6 = s6 / sqrt(n6); t6 = round((xb6 - mu0) / sem6, 2)
Q.append({"points": 10, "prompt": f"Question 6 (10 points): Cereal Box Study\nA cereal box label says the box contains 18.0 ounces. A consumer group suspects the boxes are UNDERFILLED (contain less than 18.0 ounces on average). A random sample of n = {n6} boxes produced x̄ = {xb6} ounces and s = {s6} ounces. Use α = 0.05 and a one-sample t-test.\nHint: you may use tα ≈ −1.68 (df = {n6-1}).",
  "parts": [
   {"label": "(a) 2 pt", "question": "State the null and alternative hypotheses. Write them in the box.", "answer": "H₀: μ = 18.0 vs H₁: μ < 18.0 (left-tailed)",
    "check": ai("Must have H0: μ = 18 (or 18.0) and H1: μ < 18. Identifying it as left-tailed is a plus. H1 with > or ≠ is wrong; hypotheses written with x̄ or 17.82 are wrong.",
                "H₀: μ = 18.0 ounces versus H₁: μ < 18.0 ounces (left-tailed, because the group suspects underfilling)."),
    "solution": "H₀: μ = 18.0\nH₁: μ < 18.0  (\"less than\" → left-tailed)"},
   {"label": "(b) 2 pt", "question": "Verify the assumptions for a one-sample t-test. Write them in the box.", "answer": f"random sample ✓; n = {n6} ≥ 30 → x̄ approximately normal by the CLT (no outliers) ✓; n ≤ 0.05N ✓; σ unknown → t with df = {n6-1}",
    "check": ai(f"Must include: (1) random sample; (2) n = {n6} ≥ 30 so the CLT makes x̄ approximately normal (or population normal), no outliers; (3) sample under 5% of population / independent. Noting σ unknown → t, df = {n6-1} is a plus.",
                f"(1) The {n6} boxes are a random sample. (2) n = {n6} ≥ 30, so x̄ is approximately normal by the Central Limit Theorem (no outliers). (3) {n6} boxes is under 5% of all boxes, so the observations are independent. σ is unknown, so we use t with df = {n6-1}."),
    "solution": f"(1) random sample ✓\n(2) n = {n6} ≥ 30 → CLT (no outliers) ✓\n(3) n ≤ 0.05N ✓\nσ unknown → t, df = {n6-1}"},
   {"label": "(c) 3 pt", "question": "Compute the test statistic t.", "answer": f"t₀ = {t6:.2f}", "check": num(t6, 0.02, "t"),
    "solution": f"s/√n = {s6}/√{n6} = {s6}/{sqrt(n6):g} = {sem6:.4f}\nt₀ = (x̄ − μ₀)/(s/√n) = ({xb6} − {mu0})/{sem6:.4f} = {xb6-mu0:.2f}/{sem6:.4f} = {t6:.2f}"},
   {"label": "(d) 2 pt", "question": "Using the critical value approach (tα ≈ −1.68), determine whether to reject H₀.", "answer": "rejection region t < −1.68; t₀ = −2.00 is inside → reject H₀", "check": choice(["Reject H₀", "Do not reject H₀"], "Reject H₀"),
    "solution": f"left-tailed → rejection region t < −1.68\nt₀ = {t6:.2f} < −1.68 → reject H₀"},
   {"label": "(e) 1 pt", "question": "State your conclusion in context. Write it in the box.", "answer": "There is sufficient evidence at α = 0.05 to conclude that the boxes contain less than 18.0 ounces on average (they are underfilled).",
    "check": ai("Must say: reject H0 / sufficient evidence at α = 0.05 that the mean amount of cereal is LESS than 18 ounces (the boxes are underfilled). Direction must be 'less/underfilled'; 'not enough evidence' is wrong; must mention cereal/boxes/18 oz for context.",
                "Reject H₀. There is sufficient evidence at the α = 0.05 level to conclude that the mean amount of cereal in the boxes is less than 18.0 ounces, so the boxes appear to be underfilled."),
    "solution": "Reject H₀. There is sufficient evidence at α = 0.05 that the mean fill is less than 18.0 ounces (underfilled)."}]})

# ---------------- Q7 CI for p1 - p2
xA, nA, xB, nB = 414, 600, 312, 520   # 2025 (group 1), 2022 (group 2)
pA = round(xA / nA, 4); pB = round(xB / nB, 4); d7 = round(pA - pB, 4)
se7 = round(sqrt(pA * (1 - pA) / nA + pB * (1 - pB) / nB), 4); E7 = round(1.645 * se7, 4); lo7, hi7 = round(d7 - E7, 4), round(d7 + E7, 4)
Q.append({"points": 8, "prompt": f"Question 7 (8 points): Four-Day Work Week Survey\nA polling organization conducted two independent surveys about support for a four-day work week.\n• In 2022, {xB} out of {nB} adults surveyed supported it.\n• In 2025, {xA} out of {nA} adults surveyed supported it.\nHint: for a 90% confidence interval, use zα/2 = 1.645.",
  "parts": [
   {"label": "(a) 2 pt", "question": "State the assumptions/conditions required to construct a confidence interval for the difference between two population proportions. Write them in the box.", "answer": f"two independent random samples ✓; n₁p̂₁(1 − p̂₁) = {nA}({pA})({1-pA:.2f}) = {nA*pA*(1-pA):.1f} ≥ 10 and n₂p̂₂(1 − p̂₂) = {nB}({pB})({1-pB:.2f}) = {nB*pB*(1-pB):.1f} ≥ 10 ✓; each n ≤ 0.05N ✓",
    "check": ai(f"Must include: (1) the two samples are independent random samples; (2) n1·p̂1(1 − p̂1) ≥ 10 AND n2·p̂2(1 − p̂2) ≥ 10 (numeric checks ≈ {nA*pA*(1-pA):.0f} and {nB*pB*(1-pB):.0f} are ideal; accept the condition stated without numbers for partial credit only); (3) each sample is less than 5% of its population. ",
                f"(1) The two surveys are independent random samples. (2) n₁p̂₁(1 − p̂₁) = {nA}({pA})({1-pA:.2f}) = {nA*pA*(1-pA):.1f} ≥ 10 and n₂p̂₂(1 − p̂₂) = {nB}({pB})({1-pB:.2f}) = {nB*pB*(1-pB):.1f} ≥ 10. (3) Each sample is less than 5% of all adults (n ≤ 0.05N)."),
    "solution": f"p̂₂₀₂₅ = {xA}/{nA} = {pA}, p̂₂₀₂₂ = {xB}/{nB} = {pB}\n(1) independent random samples ✓\n(2) {nA}({pA})({1-pA:.2f}) = {nA*pA*(1-pA):.1f} ≥ 10 and {nB}({pB})({1-pB:.2f}) = {nB*pB*(1-pB):.1f} ≥ 10 ✓\n(3) each n ≤ 0.05N ✓"},
   {"label": "(b) 4 pt", "question": "Construct a 90% confidence interval for the difference in the population proportions, p₂₀₂₅ − p₂₀₂₂. Enter the lower and upper bounds.", "answer": f"({f4(lo7)}, {f4(hi7)})", "check": nums([("lower", lo7, 0.002), ("upper", hi7, 0.002)]),
    "solution": f"p̂₁ − p̂₂ = {pA} − {pB} = {d7}\nSE = √({pA}({1-pA:.2f})/{nA} + {pB}({1-pB:.2f})/{nB}) = √({pA*(1-pA)/nA:.7f} + {pB*(1-pB)/nB:.7f}) = √{pA*(1-pA)/nA + pB*(1-pB)/nB:.7f} = {se7:.4f}\nE = 1.645({se7:.4f}) = {E7:.4f}\n{d7} ± {E7:.4f} → ({f4(lo7)}, {f4(hi7)})"},
   {"label": "(c) 2 pt", "question": "Interpret your confidence interval in the context of the study. Write your sentence in the box.", "answer": f"We are 90% confident that the proportion supporting a four-day work week in 2025 is between {f4(lo7)} and {f4(hi7)} higher than in 2022; since 0 is not in the interval, support increased significantly.",
    "check": ai(f"Must say: 90% confident + the difference in population proportions (2025 minus 2022) is between {lo7} and {hi7} (accept ±0.003) + because the whole interval is positive / 0 is not in it, the 2025 proportion is significantly HIGHER than 2022 (support increased). Saying 'no significant difference' is wrong (0 is not in the interval).",
                f"We are 90% confident that the difference in the proportion of adults supporting a four-day work week (2025 minus 2022) is between {f4(lo7)} and {f4(hi7)}. Because the interval is entirely positive, support was significantly higher in 2025 than in 2022."),
    "solution": f"We are 90% confident that p₂₀₂₅ − p₂₀₂₂ is between {f4(lo7)} and {f4(hi7)}. The interval is entirely positive (0 is not inside) → support was significantly higher in 2025."}]})

# ---------------- Q8 two-sample t-test (two-tailed, do not reject)
n8a, x8a, s8a, n8b, x8b, s8b = 18, 78.2, 8.4, 15, 72.5, 9.1
v8 = s8a ** 2 / n8a + s8b ** 2 / n8b; se8 = round(sqrt(v8), 4); t8 = round((x8a - x8b) / se8, 2)
Q.append({"points": 10, "prompt": f"Question 8 (10 points): Teaching Method Study\nA researcher compared final exam scores for students taught with two different methods. The sample statistics are:\nGroup | n | x̄ | s\nMethod A | {n8a} | {x8a} | {s8a}\nMethod B | {n8b} | {x8b} | {s8b}\nAssume the two samples are independent and the normality condition is satisfied for both groups. At the α = 0.05 level, test the claim that the two methods have DIFFERENT mean scores. Use df ≈ 28 and tα/2 = 2.05, so the critical values are t = −2.05 and t = 2.05.",
  "parts": [
   {"label": "(a) 2 pt", "question": "State the null and alternative hypotheses. Write them in the box.", "answer": "H₀: μA = μB vs H₁: μA ≠ μB (two-tailed)",
    "check": ai("Must have H0: μA = μB (or μ1 − μ2 = 0) and H1: μA ≠ μB (not equal). A one-sided H1 (< or >) is wrong because the claim is 'different'. Hypotheses about x̄ are wrong.",
                "H₀: μA = μB versus H₁: μA ≠ μB (two-tailed, because the claim is that the means are different)."),
    "solution": "H₀: μA = μB\nH₁: μA ≠ μB  (\"different\" → two-tailed)"},
   {"label": "(b) 3 pt", "question": "Calculate the test statistic using the independent two-sample t-test.", "answer": f"t₀ = {t8:.2f}", "check": num(t8, 0.02, "t"),
    "solution": f"s₁²/n₁ + s₂²/n₂ = {s8a}²/{n8a} + {s8b}²/{n8b} = {s8a**2:.2f}/{n8a} + {s8b**2:.2f}/{n8b} = {s8a**2/n8a:.4f} + {s8b**2/n8b:.4f} = {v8:.4f}\n√{v8:.4f} = {se8:.4f}\nt₀ = ({x8a} − {x8b})/{se8:.4f} = {x8a-x8b:.1f}/{se8:.4f} = {t8:.2f}"},
   {"label": "(c) 3 pt", "question": "Use the classical critical-value approach (critical values ±2.05) to make your decision.", "answer": "rejection region t < −2.05 or t > 2.05; t₀ = 1.86 is NOT inside → do not reject H₀", "check": choice(["Reject H₀", "Do not reject H₀"], "Do not reject H₀"),
    "solution": f"two-tailed → rejection region t < −2.05 or t > 2.05\n|t₀| = {abs(t8):.2f} < 2.05 → not in the rejection region → do not reject H₀"},
   {"label": "(d) 2 pt", "question": "State your conclusion in the context of the study. Write it in the box.", "answer": "There is not sufficient evidence at α = 0.05 to conclude that the two teaching methods have different mean exam scores.",
    "check": ai("Must say: do not reject H0 / there is NOT sufficient evidence at α = 0.05 that the two methods have different mean scores. Saying there IS a difference, or 'accept H0 / the means are equal', is wrong. Must mention teaching methods / exam scores for context.",
                "Do not reject H₀. There is not sufficient evidence at the α = 0.05 level to conclude that the two teaching methods have different mean final exam scores."),
    "solution": "Do not reject H₀. There is not sufficient evidence at α = 0.05 that the mean scores differ between the two methods (never say 'accept H₀')."}]})

# ---------------- Q9 CI for mu1 - mu2
n9a, x9a, s9a, n9b, x9b, s9b = 40, 22.6, 4.8, 36, 20.1, 5.2
d9 = round(x9a - x9b, 2); v9 = s9a ** 2 / n9a + s9b ** 2 / n9b; se9 = round(sqrt(v9), 4); E9 = round(1.99 * se9, 2); lo9, hi9 = round(d9 - E9, 2), round(d9 + E9, 2)
Q.append({"points": 8, "prompt": f"Question 9 (8 points): Fertilizer Study\nAn agricultural researcher compared tomato yields (pounds per plant) for two fertilizers. Plants were randomly assigned to one of the two fertilizers.\nGroup | n | x̄ | s\nFertilizer A | {n9a} | {x9a} | {s9a}\nFertilizer B | {n9b} | {x9b} | {s9b}\nAssume the samples are independent and the populations are approximately normal with no outliers. Construct and interpret a 95% confidence interval for μA − μB. Use df ≈ 71 and tα/2 = 1.99.",
  "parts": [
   {"label": "(a) 2 pt", "question": "Calculate the point estimate x̄A − x̄B.", "answer": f"{d9:g}", "check": num(d9, 0.011), "solution": f"x̄A − x̄B = {x9a} − {x9b} = {d9:g}"},
   {"label": "(b) 4 pt", "question": "Construct the 95% confidence interval for μA − μB. Enter the lower and upper bounds (2 decimals).", "answer": f"({f2(lo9)}, {f2(hi9)})", "check": nums([("lower", lo9, 0.03), ("upper", hi9, 0.03)]),
    "solution": f"SE = √({s9a}²/{n9a} + {s9b}²/{n9b}) = √({s9a**2:.2f}/{n9a} + {s9b**2:.2f}/{n9b}) = √({s9a**2/n9a:.4f} + {s9b**2/n9b:.4f}) = √{v9:.4f} = {se9:.4f}\nE = 1.99({se9:.4f}) = {E9:.2f}\n{d9:g} ± {E9:.2f} → ({f2(lo9)}, {f2(hi9)})"},
   {"label": "(c) 2 pt", "question": "Interpret the confidence interval in the context of the study. Write your sentence in the box.", "answer": f"We are 95% confident that the mean yield with Fertilizer A exceeds that with Fertilizer B by between {f2(lo9)} and {f2(hi9)} pounds per plant; the interval is entirely positive, so A gives a higher mean yield.",
    "check": ai(f"Must say: 95% confident + the difference in mean yields (A minus B) is between {lo9} and {hi9} pounds (accept ±0.05) + because the interval is entirely positive (0 not inside), Fertilizer A has a significantly higher mean yield. 'No significant difference' is wrong.",
                f"We are 95% confident that the mean tomato yield with Fertilizer A is between {f2(lo9)} and {f2(hi9)} pounds per plant higher than with Fertilizer B. Because the interval does not contain 0, Fertilizer A produces a significantly higher mean yield."),
    "solution": f"We are 95% confident that μA − μB is between {f2(lo9)} and {f2(hi9)} pounds. Entirely positive → Fertilizer A yields more on average."}]})

test = {"key": "finalmirror", "title": "Practice Final — mirror version (Chapters 7–10)", "minutes": 170,
        "intro": "Same nine question types, point values and order as the posted practice final, with new scenarios and numbers. Hints are printed in each question like the real exam. Work each part on paper with only your cheat sheet and calculator. Numbers: type and press Check answer. Sentences (hypotheses, conditions, interpretations, conclusions): type what you would write on the exam and press Check with AI — Claude grades it against the rubric and tells you what is missing. A wrong answer opens the worked solution.",
        "questions": Q}
json.dump({"key": "finalmirror", "test": test}, open("/tmp/claude-0/s/622945319682/scratchpad/final/final_mirror.json", "w"), ensure_ascii=False, indent=1)
from collections import Counter
print("written; parts:", sum(len(q["parts"]) for q in Q), Counter(p["check"]["type"] for q in Q for p in q["parts"]))
for q in Q:
    for p in q["parts"]: print(" ", p["label"], "→", p["answer"][:70])
