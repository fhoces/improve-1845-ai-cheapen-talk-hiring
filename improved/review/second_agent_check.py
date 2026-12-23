"""A second agent's own calculation of the four main coefficients of Table 5, and checks of the data file.
It shares no code with the scripts in code/. All effects are entered at once and the least squares problem is solved directly (LSQR).
  python3 -I review/second_agent_check.py <package folder> > out/second_agent_check.txt"""
import os, sys
import numpy as np, pandas as pd
import scipy.sparse as sp
from scipy.sparse.linalg import lsqr

d = pd.read_stata(os.path.join(sys.argv[1], "data", "regressiondata_replication.dta"), convert_categoricals=False)
effects = ["ResponseId", "evaluator_id2", "setting", "eval"]
print("rows", len(d), "| senders, receivers, domains, positions", [d[c].nunique() for c in effects])
print("rows with no belief", int(d.p_expert.isna().sum()), "| missing values in the other columns used", int(d[effects + ["expert", "chatgpt"]].isna().sum().sum()))
print("belief takes the midpoints", sorted({round(float(v), 3) for v in d.p_expert.dropna()}))
print("exp_var equals p(1 - p) in every row:", bool(((d.exp_var - d.p_expert * (1 - d.p_expert)).abs().dropna() < 1e-6).all()))
d = d.dropna(subset=["p_expert"]).reset_index(drop=True)
print("effects with a single row", sum(int((d[c].value_counts() == 1).sum()) for c in effects))
p, x, n = d.p_expert.astype(float), d.chatgpt.astype(float), len(d)
blocks = [sp.csr_matrix(x.to_numpy()[:, None])]
for c in effects:
    k = pd.factorize(d[c])[0]
    blocks.append(sp.csr_matrix((np.ones(n), (np.arange(n), k))))
A = sp.hstack(blocks).tocsr()
for name, y, printed in (("log variance of belief", np.log(p * (1 - p)), "columns 3 and 4: .043 and .041"),
                         ("log squared error", np.log((d.expert.astype(float) - p) ** 2), "columns 7 and 8: .092 and .077")):
    raw = y[x == 1].mean() - y[x == 0].mean()
    full = lsqr(A, y.to_numpy(), atol=1e-14, btol=1e-14, iter_lim=100000)[0][0]
    print(f"{name}: difference in means {raw:.5f}, with all effects {full:.5f} (printed, {printed})")
