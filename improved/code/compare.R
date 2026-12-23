# Compares out/table5.csv with the table the authors ship (Tables/5.tex), cell by cell at the printed digits.
#   Rscript code/compare.R <package folder> <output folder>
a <- commandArgs(trailingOnly = TRUE)
mine <- read.csv(file.path(a[2], "table5.csv"))
tex <- readLines(file.path(a[1], "Tables", "5.tex"), warn = FALSE)
cells <- function(start, after = 0) {
  i <- which(grepl(start, sub("&.*", "", tex), fixed = TRUE))[1] + after   # the row whose first cell holds this word
  gsub("[()*, ]|\\\\\\\\", "", strsplit(tex[i], "&")[[1]][-1])
}
printed <- list(b = cells("ChatGPT"), se = cells("ChatGPT", 1),
                r2 = cells("R^"), mean = cells("Mean"), n = cells("Observations"))
stopifnot(all(lengths(printed) == 8))
res <- do.call(rbind, lapply(names(printed), function(k) data.frame(cell = k, column = 1:8, printed = printed[[k]], ours = mine[[k]])))
# the table prints two significant digits; counts are compared whole
res$rounded <- ifelse(res$cell == "n", res$ours, signif(res$ours, 2))
res$same <- abs(res$rounded - as.numeric(res$printed)) < 1e-9
res$gap_percent <- 100 * (res$ours / as.numeric(res$printed) - 1)
con <- file(file.path(a[2], "checks.txt"), "w")
say <- function(...) { s <- paste0(...); cat(s, "\n", sep = ""); writeLines(s, con) }
say("Table 5, cells equal at the printed digits: ", sum(res$same), " of ", nrow(res))
for (k in names(printed)) say("  ", k, ": ", sum(res$same[res$cell == k]), " of 8")
for (i in which(!res$same)) say("  differs: ", res$cell[i], " column ", res$column[i], ", printed ", res$printed[i], ", ours ", signif(res$ours[i], 5))
say("Main output, the four log columns (printed, ours, gap in percent, rounds to the printed digits, within 4 percent):")
for (j in c(3, 4, 7, 8)) { r <- res[res$cell == "b" & res$column == j, ]
  say("  column ", j, ": ", r$printed, ", ", sprintf("%.5f", r$ours), ", ", sprintf("%.1f", r$gap_percent), ", ", r$same, ", ", abs(r$gap_percent) <= 4) }
say("As percent changes, 100(exp(b) - 1): ", paste(sprintf("%.1f", mine$percent[c(3, 4, 7, 8)]), collapse = ", "), " (paper: 4 to 9)")
close(con); write.csv(res, file.path(a[2], "cells.csv"), row.names = FALSE)
