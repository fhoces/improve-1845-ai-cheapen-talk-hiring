"""Second calculation of Table 5, with no regression package: dummy variables, least squares, the cluster formula written out.
Also counts the paper's Tables 3 and 4 from the same file.
  python3 -I code/second_check.py <package folder> <output folder>"""
import sys, os, csv
import numpy as np, pandas as pd

pkg, out = sys.argv[1:3]
d = pd.read_stata(os.path.join(pkg, "data", "regressiondata_replication.dta"), convert_categoricals=False)
allrows = d.copy()
d = d[d.p_expert.notna()].reset_index(drop=True)
p, e = d.p_expert.astype(float).to_numpy(), d.expert.astype(float).to_numpy()
Y = {"exp_var": d.exp_var.astype(float).to_numpy(), "sqe": (e - p) ** 2}
Y["log_var_exp"], Y["log_sqe"] = np.log(Y["exp_var"]), np.log(Y["sqe"])
t = d.chatgpt.astype(float).to_numpy()
rec = pd.factorize(d.evaluator_id2)[0]
G, N = rec.max() + 1, len(d)


def dummies(c):
    k = pd.factorize(d[c])[0]
    return np.eye(k.max() + 1)[k]


def fit(y, fe):
    others = np.hstack([dummies("ResponseId"), dummies("setting"), dummies("eval")]) if fe else np.ones((N, 1))
    Z = np.hstack([others, np.eye(G)[rec]]) if fe else others
    # the effect of ChatGPT after taking out every dummy (Frisch, Waugh and Lovell)
    B = np.linalg.lstsq(Z, np.column_stack([t, y]), rcond=1e-10)[0]
    r = np.column_stack([t, y]) - Z @ B
    b = r[:, 0] @ r[:, 1] / (r[:, 0] @ r[:, 0])
    u = r[:, 1] - b * r[:, 0]
    s = np.bincount(rec, r[:, 0] * u, G)
    # K: ChatGPT plus the effects that are not nested in the receivers, by the rank of their dummies
    K = 1 + np.linalg.matrix_rank(others)
    se = np.sqrt((s @ s) * G / (G - 1) * (N - 1) / (N - K)) / (r[:, 0] @ r[:, 0])
    return b, se, 1 - (u @ u) / ((y - y.mean()) ** 2).sum(), K


lines, worst = [], 0.0
for row in csv.DictReader(open(os.path.join(out, "table5.csv"))):
    b, se, r2, K = fit(Y[row["outcome"]], row["fixed_effects"] == "all")
    gb, gs = abs(b / float(row["b"]) - 1), abs(se / float(row["se"]) - 1)
    worst = max(worst, gb, gs)
    lines.append(f"column {row['column']}: b {b:.6f} (R {float(row['b']):.6f}), se {se:.6f} (R {float(row['se']):.6f}), R2 {r2:.5f}, K {K}")
lines.append(f"largest relative gap between the two calculations: {worst:.1e}")


def chi2(a):
    x = a.sum(1, keepdims=True) @ a.sum(0, keepdims=True) / a.sum()
    return ((a - x) ** 2 / x).sum()


t3 = pd.crosstab(d.expert, d.p_expert.round(1)).to_numpy()
lines.append(f"Table 3, rows non-expert and expert: {t3.tolist()}, chi2 {chi2(t3):.4f} (printed 37.3575)")
t4 = pd.crosstab(d.chatgpt, pd.Series(Y["sqe"]).round(2)).to_numpy()
lines.append(f"Table 4 on the {N} rows with a belief: {t4.tolist()}, chi2 {chi2(t4):.4f}")
s = ((allrows.expert.astype(float) - allrows.p_expert.astype(float)) ** 2).round(2).fillna(0.81)   # Stata: missing is larger than 0.80, so the script files it under .81
t4 = pd.crosstab(allrows.chatgpt, s).to_numpy()
lines.append(f"Table 4 as the authors' script counts it, the 2 rows without a belief in the last column: {t4.tolist()}, chi2 {chi2(t4):.4f} (printed 16.7709)")
open(os.path.join(out, "second_check.txt"), "w").write("\n".join(lines) + "\n")
print("\n".join(lines))
