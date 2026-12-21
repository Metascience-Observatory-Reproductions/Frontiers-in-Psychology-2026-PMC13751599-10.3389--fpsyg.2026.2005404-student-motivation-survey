"""Consistency checks that need no generator.

Recomputes the article's Shanghai, Kazakhstan and full-sample statistics from the two
supplementary files and prints them next to the published values (Tables 1, 2, 4-9).
"""
import csv
import math

import numpy as np
from scipy import stats

PUBLISHED_SH = "Dataset_1_Shanghai.csv"
PUBLISHED_KZ = "Dataset_2_Kazakhstan.csv"


def load(path):
    with open(path, newline="") as f:
        rows = list(csv.reader(f))
    h = rows[0]
    return {c: np.array([float(r[i]) for r in rows[1:]]) for i, c in enumerate(h)}


PET_ITEMS = [f"Q14_{j}" for j in range(1, 9)]
IM_ITEMS = [f"Q15_{j}" for j in range(1, 9)]
LE_ITEMS = [f"Q16_{j}" for j in range(1, 10)]


def item(d, c):
    # Q14_5 and Q14_6 are reverse-scored (Measurement tools, 3.2.1)
    return 6 - d[c] if c in ("Q14_5", "Q14_6") else d[c]


def scores(d):
    return {"PET": np.mean([item(d, c) for c in PET_ITEMS], axis=0),
            "IM": np.mean([d[c] for c in IM_ITEMS], axis=0),
            "LE": np.mean([d[c] for c in LE_ITEMS], axis=0)}


def alpha(d, cols):
    X = np.array([item(d, c) for c in cols])
    k = len(cols)
    return k / (k - 1) * (1 - X.var(axis=1, ddof=1).sum() / X.sum(axis=0).var(ddof=1))


def ols(y, xs):
    A = np.column_stack([np.ones(len(y))] + xs)
    b, *_ = np.linalg.lstsq(A, y, rcond=None)
    resid = y - A @ b
    s2 = resid @ resid / (len(y) - A.shape[1])
    se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))
    return b, se


def msd(x):
    return f"{x.mean():.3f} ({x.std(ddof=1):.3f})"


def ttest(a, b):
    t = stats.ttest_ind(a, b)
    sp = math.sqrt(((len(a) - 1) * a.var(ddof=1) + (len(b) - 1) * b.var(ddof=1)) / (len(a) + len(b) - 2))
    return t.statistic, t.pvalue, (a.mean() - b.mean()) / sp


sh, kz = load(PUBLISHED_SH), load(PUBLISHED_KZ)
full = {c: np.concatenate([sh[c], kz[c]]) for c in sh}
S = {"Shanghai": scores(sh), "Kazakhstan": scores(kz), "Full": scores(full)}
D = {"Shanghai": sh, "Kazakhstan": kz, "Full": full}
obs = 0


def head(text):
    global obs
    obs += 1
    print(f"\n{obs}. {text}")


head("Table 1 counts, Shanghai file vs published 'Shanghai n' (and Kazakhstan file vs 'Kazakhstan n')")
table1 = [("Gender (Q6)", "Q6", [(1, 1, "Male", 302, 286), (2, 2, "Female", 380, 316),
                                  (3, 4, "Other/Undisclosed", 16, 9)]),
          ("Study status (Q5)", "Q5", [(1, 1, "Undergraduate", 522, 471), (2, 2, "Master's", 137, 97),
                                       (3, 3, "Doctoral", 39, 43)]),
          ("Major (Q9)", "Q9", [(1, 1, "Humanities", 216, 189), (2, 2, "Science/Eng.", 271, 237),
                                (3, 3, "Medicine", 81, 56), (4, 4, "Education", 64, 61),
                                (5, 5, "Arts/Sports", 26, 34), (6, 6, "Other", 40, 34)]),
          ("Family economic status (Q10)", "Q10", [(k, k, f"level {k}", a, b) for k, a, b in
                                                   [(1, 34, 29), (2, 106, 87), (3, 357, 299),
                                                    (4, 137, 129), (5, 64, 67)]]),
          ("Self-rated performance (Q13)", "Q13", [(1, 2, "1-2", 65, 59), (3, 3, "3", 285, 245),
                                                   (4, 5, "4-5", 348, 307)])]
n_ok = n_all = 0
for label, col, cats in table1:
    for lo, hi, name, pub_sh, pub_kz in cats:
        f_sh = int(((sh[col] >= lo) & (sh[col] <= hi)).sum())
        f_kz = int(((kz[col] >= lo) & (kz[col] <= hi)).sum())
        n_ok += (f_sh == pub_sh) + (f_kz == pub_kz)
        n_all += 2
        print(f"   {label:30s} {name:18s} Shanghai file {f_sh:4d} published {pub_sh:4d} | "
              f"Kazakhstan file {f_kz:4d} published {pub_kz:4d}")
print(f"   {n_ok} of {n_all} Table 1 counts equal the files")
for name in ("Shanghai", "Kazakhstan"):
    a = D[name]["Q7"]
    print(f"   Age {name}: M (SD) = {a.mean():.1f} ({a.std(ddof=1):.1f}), range {a.min():.0f}-{a.max():.0f} "
          f"(published 21.4 ({'3.2' if name == 'Shanghai' else '3.4'}), 18-34)")

head("Table 2 Cronbach's alpha (published: full 0.793/0.814/0.827, Shanghai 0.783/0.829/0.832, "
     "Kazakhstan 0.800/0.794/0.820)")
for name in ("Full", "Shanghai", "Kazakhstan"):
    vals = [alpha(D[name], cols) for cols in (PET_ITEMS, IM_ITEMS, LE_ITEMS)]
    print(f"   {name:10s} PET {vals[0]:.3f}  IM {vals[1]:.3f}  LE {vals[2]:.3f}")

head("Table 5 and Section 4.2: composite means (SD)")
pub5 = {"Shanghai": ["3.514 (0.617)", "3.564 (0.660)", "3.632 (0.617)"],
        "Kazakhstan": ["3.378 (0.655)", "3.519 (0.602)", "3.614 (0.598)"],
        "Full": ["3.451 (0.639)", "3.543 (0.634)", "3.624 (0.608)"]}
for name in ("Shanghai", "Kazakhstan", "Full"):
    for k, p in zip(("PET", "IM", "LE"), pub5[name]):
        f = msd(S[name][k])
        print(f"   {name:10s} {k:3s} file {f}  published {p}  {'equal' if f == p else 'differs'}")
print("   Table 5 t, p, d (Shanghai vs Kazakhstan; published PET 3.855 / <0.001 / 0.214, "
      "IM 1.289 / 0.197 / 0.071, LE 0.539 / 0.590 / 0.030):")
for k in ("PET", "IM", "LE"):
    t, p, dd = ttest(S["Shanghai"][k], S["Kazakhstan"][k])
    print(f"   {k:3s} t = {t:.3f}, p = {p:.3f}, d = {dd:.3f}")

head("Table 4 correlations, full sample (published PET-IM 0.371, PET-LE 0.425, IM-LE 0.398)")
for name in ("Full", "Shanghai", "Kazakhstan"):
    s = S[name]
    print(f"   {name:10s} PET-IM {np.corrcoef(s['PET'], s['IM'])[0, 1]:.3f}  "
          f"PET-LE {np.corrcoef(s['PET'], s['LE'])[0, 1]:.3f}  IM-LE {np.corrcoef(s['IM'], s['LE'])[0, 1]:.3f}")

head("Tables 6 and 7: paths from OLS on composite scores")
pub7 = {"Shanghai": "a 0.398(0.038) b 0.268(0.033) c' 0.320(0.035) c 0.427(0.034) ab 0.107; "
                    "R2 IM 0.138, LE 0.254; beta a 0.372 b 0.287 c' 0.321 c 0.427",
        "Kazakhstan": "a 0.340(0.035) b 0.263(0.038) c' 0.299(0.035) c 0.389(0.033) ab 0.089; "
                      "R2 IM 0.137, LE 0.242; beta a 0.370 b 0.265 c' 0.328 c 0.426",
        "Full": "a 0.369 b 0.267 c' 0.307 c 0.405 ab 0.098; R2 IM 0.138, LE 0.248 (Table 6)"}
for name in ("Shanghai", "Kazakhstan", "Full"):
    P, I, L = S[name]["PET"], S[name]["IM"], S[name]["LE"]
    ba, sa = ols(I, [P])
    bb, sb = ols(L, [P, I])
    bc, sc = ols(L, [P])
    r2_im = np.corrcoef(P, I)[0, 1] ** 2
    fit = np.column_stack([np.ones(len(L)), P, I]) @ bb
    r2_le = 1 - ((L - fit) ** 2).sum() / ((L - L.mean()) ** 2).sum()
    beta_a = ba[1] * P.std() / I.std()
    beta_b, beta_cp, beta_c = bb[2] * I.std() / L.std(), bb[1] * P.std() / L.std(), bc[1] * P.std() / L.std()
    print(f"   {name:10s} file: a {ba[1]:.3f}({sa[1]:.3f}) b {bb[2]:.3f}({sb[2]:.3f}) "
          f"c' {bb[1]:.3f}({sb[1]:.3f}) c {bc[1]:.3f}({sc[1]:.3f}) ab {ba[1] * bb[2]:.3f}; "
          f"R2 IM {r2_im:.3f}, LE {r2_le:.3f}")
    print(f"   {'':10s} file beta (Figure 5): a {beta_a:.3f} b {beta_b:.3f} c' {beta_cp:.3f} c {beta_c:.3f}")
    print(f"   {'':10s} published: {pub7[name]}")

head("Table 8: by gender (Q6 = 1 male, Q6 = 2 female); M (SD), t, p")
for name in ("Shanghai", "Kazakhstan", "Full"):
    g = D[name]["Q6"]
    for k in ("PET", "IM", "LE"):
        m, f = S[name][k][g == 1], S[name][k][g == 2]
        t, p, dd = ttest(m, f)
        print(f"   {name:10s} {k:3s} male {msd(m)}  female {msd(f)}  t = {t:.3f}, p = {p:.3f}, d = {dd:.3f}")
print("   published Shanghai: PET 3.482 (0.638) / 3.523 (0.590), t -0.872; IM 3.569 (0.642) / 3.561 (0.677), "
      "t 0.160; LE 3.642 (0.613) / 3.615 (0.624), t 0.570")
print("   published Kazakhstan: PET 3.348 (0.662) / 3.405 (0.645), t -1.064, p 0.288; IM 3.543 (0.582) / "
      "3.490 (0.605), t 1.096, p 0.274; LE 3.629 (0.606) / 3.597 (0.594), t 0.668, p 0.505")
kz_im = S["Kazakhstan"]["IM"]
print(f"   Kazakhstan IM p unrounded: {stats.ttest_ind(kz_im[kz['Q6'] == 1], kz_im[kz['Q6'] == 2]).pvalue:.5f}")

head("Table 9: undergraduates (Q8 = 1-4) vs graduates (Q8 = 5-7); n, M (SD), t, p")
for name in ("Shanghai", "Kazakhstan", "Full"):
    ug = D[name]["Q8"] <= 4
    for k in ("PET", "IM", "LE"):
        a, b = S[name][k][ug], S[name][k][~ug]
        t, p, dd = ttest(a, b)
        print(f"   {name:10s} {k:3s} n {ug.sum()}/{(~ug).sum()}  {msd(a)}  {msd(b)}  "
              f"t = {t:.3f}, p = {p:.3f}, d = {dd:.3f}")
print("   published Shanghai: n 524/174; PET 3.490 (0.622) / 3.586 (0.601), t -1.780, p 0.076; "
      "IM 3.542 (0.649) / 3.632 (0.691), t -1.567, p 0.118; LE 3.609 (0.613) / 3.704 (0.625), t -1.762, p 0.079")
print("   published Kazakhstan: n 454/157; IM 3.552 (0.602) / 3.424 (0.592), t 2.314, p 0.021")
ug = sh["Q8"] <= 4
p_le = stats.ttest_ind(S["Shanghai"]["LE"][ug], S["Shanghai"]["LE"][~ug]).pvalue
print(f"   Shanghai LE p unrounded: {p_le:.5f}")
q5 = sh["Q5"]
print(f"   Shanghai Q5 (study status, Table 1): undergraduate {int((q5 == 1).sum())}, graduate "
      f"{int((q5 >= 2).sum())}; Q8 = 1-4: {int((sh['Q8'] <= 4).sum())}, Q8 = 5-7: {int((sh['Q8'] >= 5).sum())}")

head("Section 4.1.1: skewness of the composite scores (published: absolute value < 0.25)")
for name in ("Shanghai", "Kazakhstan", "Full"):
    print(f"   {name:10s} " + "  ".join(f"{k} skew {stats.skew(S[name][k]):.3f} kurt {stats.kurtosis(S[name][k]):.3f}"
                                         for k in ("PET", "IM", "LE")))

head("Age by study status, Shanghai file: three separate integer ranges")
for s, lab in ((1, "undergraduate"), (2, "Master's"), (3, "doctoral")):
    a = sh["Q7"][sh["Q5"] == s]
    vals = sorted(set(a.astype(int)))
    print(f"   Q5 = {s} ({lab}): n {len(a)}, ages {vals[0]}-{vals[-1]}, "
          f"each age {min(np.bincount(a.astype(int))[vals])}-{max(np.bincount(a.astype(int))[vals])} times")

head("Constant columns")
for name, d in (("Shanghai", sh), ("Kazakhstan", kz)):
    const = [c for c in d if len(set(d[c])) == 1]
    print(f"   {name}: " + ", ".join(f"{c} = {d[c][0]:g}" for c in const))

head("Study status (Q5) against year of study (Q8): Q8 = 1-4 are undergraduate years, 5-6 Master's, "
     "7 doctoral (questionnaire, Supplementary_Material.docx)")
for name, d in (("Shanghai", sh), ("Kazakhstan", kz)):
    print(f"   {name}: rows Q5 x Q8 (columns Q8 = 1..7)")
    for s in (1, 2, 3):
        counts = [int(((d['Q5'] == s) & (d['Q8'] == y)).sum()) for y in range(1, 8)]
        print(f"     Q5 = {s}: {counts}")
    mismatch = ((d["Q5"] == 1) & (d["Q8"] >= 5)) | ((d["Q5"] >= 2) & (d["Q8"] <= 4))
    print(f"     rows whose Q5 and Q8 disagree on undergraduate vs graduate: {int(mismatch.sum())} of {len(d['Q5'])}")
