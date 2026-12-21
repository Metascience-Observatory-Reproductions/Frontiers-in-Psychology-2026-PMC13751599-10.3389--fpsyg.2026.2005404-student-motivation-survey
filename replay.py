"""Regenerate Dataset_1_Shanghai.csv from NumPy's legacy generator seeded with 42.

Compares every cell of the published file with the generated value and writes compare.csv.
Exits non-zero if any cell differs.
"""
import csv
import sys

import numpy as np

PUBLISHED = "Dataset_1_Shanghai.csv"
SEED = 42

PET = [f"Q14_{j}" for j in range(1, 9)]
IM = [f"Q15_{j}" for j in range(1, 9)]
LE = [f"Q16_{j}" for j in range(1, 10)]
CHOICE = {  # column: (codes, probabilities), in the order the program draws them
    "Q6": ([1, 2, 3, 4], [0.45, 0.53, 0.01, 0.01]),
    "Q8": ([1, 2, 3, 4, 5, 6, 7], [0.2, 0.2, 0.2, 0.15, 0.1, 0.1, 0.05]),
    "Q9": ([1, 2, 3, 4, 5, 6], [0.3, 0.4, 0.1, 0.1, 0.05, 0.05]),
    "Q10": ([1, 2, 3, 4, 5], [0.05, 0.15, 0.5, 0.2, 0.1]),
    "Q11": ([1, 2, 3, 4, 5, 6], [0.1, 0.2, 0.2, 0.3, 0.1, 0.1]),
    "Q12": ([1, 2, 3, 4, 5, 6], [0.15, 0.25, 0.2, 0.25, 0.05, 0.1]),
    "Q13": ([1, 2, 3, 4, 5], [0.02, 0.08, 0.4, 0.4, 0.1]),
}
AGE_RANGE = {1: (18, 23), 2: (22, 28), 3: (26, 35)}  # randint(low, high), high exclusive


def read_published():
    with open(PUBLISHED, newline="") as f:
        rows = list(csv.reader(f))
    header, body = rows[0], rows[1:]
    return header, {c: [r[i] for r in body] for i, c in enumerate(header)}, len(body)


def generate(n):
    """Return {column: (generated value before rounding, value as written)}; draws in program order."""
    rs = np.random.RandomState(SEED)
    out = {}
    for c in ["Q1", "Q2", "Q3", "Q4"]:
        out[c] = ("const", [1] * n)
    q5 = rs.choice([1, 2, 3], n, p=[0.75, 0.2, 0.05])
    out["Q5"] = ("code", list(q5))
    out["Q7"] = ("code", [rs.randint(*AGE_RANGE[s]) for s in q5])
    for c, (codes, p) in CHOICE.items():
        out[c] = ("code", list(rs.choice(codes, n, p=p)))
    f_pet = rs.normal(0, 1, n)
    f_im = rs.normal(0, 1, n)
    f_le = rs.normal(0, 1, n)
    for j, c in enumerate(PET, start=1):
        x = 3.6 + 0.6 * f_pet + 0.8 * rs.normal(0, 1, n)
        out[c] = ("likert_rev" if j in (5, 6) else "likert", list(x))
    for c in IM:
        out[c] = ("likert", list(3.6 + 0.3 * f_pet + 0.5 * f_im + 0.75 * rs.normal(0, 1, n)))
    for c in LE:
        out[c] = ("likert", list(3.72 + 0.3 * f_pet + 0.2 * f_im + 0.5 * f_le + 0.75 * rs.normal(0, 1, n)))
    out["Q17"] = ("const", [4] * n)
    out["Q18"] = ("code", list(rs.choice([1, 2, 3], n, p=[0.2, 0.5, 0.3])))
    for j in range(1, 9):
        out[f"Q19_{j}"] = ("code", list(rs.choice([0, 1], n, p=[0.6, 0.4])))
    return out


def written(kind, g):
    """The value the program writes to the file for a generated value g."""
    if kind == "likert":
        return float(min(max(np.round(g), 1), 5))
    if kind == "likert_rev":
        return 6.0 - float(min(max(np.round(g), 1), 5))
    return int(g)


def main():
    header, pub, n = read_published()
    gen = generate(n)
    groups = [("constant columns Q1-Q4, Q17 (no draw)", ["Q1", "Q2", "Q3", "Q4", "Q17"]),
              ("Q5 study status (choice)", ["Q5"]),
              ("Q7 age (randint by Q5)", ["Q7"]),
              ("Q6, Q8-Q13 background codes (choice)", list(CHOICE)),
              ("Q14_1-Q14_8 PET items", PET),
              ("Q15_1-Q15_8 IM items", IM),
              ("Q16_1-Q16_9 LE items", LE),
              ("Q18, Q19_1-Q19_8 (choice)", ["Q18"] + [f"Q19_{j}" for j in range(1, 9)])]
    ok_cells = {}
    rows = [{"sheet_row": i + 2} for i in range(n)]
    for c in header:
        kind, vals = gen[c]
        ok_cells[c] = 0
        for i in range(n):
            p = float(pub[c][i])
            g = vals[i]
            w = written(kind, g)
            if w == p:
                ok_cells[c] += 1
            if kind == "likert_rev":
                g = 6.0 - float(g)  # the reversed item: 6 minus the drawn value
            if kind.startswith("likert"):
                d = p - float(g)
                rows[i][f"{c}_generated"] = repr(float(g))
                rows[i][f"{c}_diff"] = "0" if d == 0 else f"{d:.2e}"
            else:
                rows[i][f"{c}_generated"] = str(int(g))
                rows[i][f"{c}_diff"] = ""
            rows[i][f"{c}_published"] = pub[c][i]
    fields = ["sheet_row"] + [f"{c}_{k}" for c in header for k in ("published", "generated", "diff")]
    with open("compare.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(rows)

    print(f"{PUBLISHED}: {n} rows x {len(header)} columns; NumPy RandomState({SEED})")
    for label, cols in groups:
        k = sum(ok_cells[c] for c in cols)
        print(f"  {label:42s} {k:6d} of {n * len(cols)}")
    total = sum(ok_cells.values())
    n_cells = n * len(header)
    n_const = 5 * n
    print()
    print(f"{total} of {n_cells} cells reproduced ({total - n_const} from the seed-{SEED} stream, "
          f"{n_const} in constant columns).")
    sys.exit(0 if total == n_cells else 1)


if __name__ == "__main__":
    main()
