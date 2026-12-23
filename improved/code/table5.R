# Table 5 of "Does AI Cheapen Talk?" in R: a translation of the authors' Stata script accuracy-table.do.
#   Rscript code/table5.R <package folder> <output folder>
# <package folder> holds data/regressiondata_replication.dta, as the journal distributes it.
suppressPackageStartupMessages({library(haven); library(fixest)})
a <- commandArgs(trailingOnly = TRUE)
if (length(a) != 2) stop("usage: Rscript code/table5.R <package folder> <output folder>")
setFixest_nthreads(1)
d <- as.data.frame(zap_labels(read_dta(file.path(a[1], "data", "regressiondata_replication.dta"))))

# the three outcomes the script builds; exp_var = p(1 - p) is in the file
d$sqe         <- (d$expert - d$p_expert)^2
d$log_sqe     <- log(d$sqe)
d$log_var_exp <- log(d$exp_var)

# Small-sample correction of Stata's reg and reghdfe: G/(G-1) times (N-1)/(N-K).
# Effects nested in the clusters (the receivers) are left out of K. For the others, K drops one level per extra effect.
rule <- ssc(K.adj = TRUE, K.fixef = "nonnested", K.exact = FALSE, G.adj = TRUE)

out <- NULL; col <- 0
for (y in c("exp_var", "log_var_exp", "sqe", "log_sqe")) for (fe in c(FALSE, TRUE)) {
  col <- col + 1
  f <- as.formula(paste(y, "~ chatgpt", if (fe) "| ResponseId + evaluator_id2 + setting + eval" else ""))
  # fixef.rm = "singletons": reghdfe drops groups with one row
  m <- feols(f, d, cluster = ~evaluator_id2, ssc = rule, fixef.rm = "singletons", fixef.tol = 1e-10, notes = FALSE)
  ct <- coeftable(m)["chatgpt", ]
  out <- rbind(out, data.frame(column = col, outcome = y, fixed_effects = if (fe) "all" else "none",
    b = ct[[1]], se = ct[[2]], p = ct[[4]], r2 = r2(m, "r2")[[1]], mean = mean(fitted(m) + resid(m)), n = nobs(m)))
}
out$percent <- ifelse(grepl("^log", out$outcome), 100 * (exp(out$b) - 1), NA)
dir.create(a[2], showWarnings = FALSE, recursive = TRUE)
write.csv(out, file.path(a[2], "table5.csv"), row.names = FALSE)
print(out, digits = 5)
