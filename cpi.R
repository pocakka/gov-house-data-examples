# In R, set your working directory to the folder containing cpi.csv.
x <- read.csv("cpi.csv", na.strings = c("", "NA"))
x$period <- as.Date(x$period)
stopifnot(all(diff(x$period) >= 28), all(is.na(x$all_minus_core_pp[x$status == "missing"])))
png("cpi-gap.png", width=1400, height=800, res=135)
par(mar=c(6,5,4,2))
plot(x$period, x$all_minus_core_pp, type="l", col="#006b61", lwd=2,
     main="US inflation, all items minus core", xlab="", ylab="Percentage points")
abline(h=0, col="grey50", lty=2)
mtext("12-month changes. Gaps indicate missing observations in this extract.", side=1, line=3, cex=.8)
mtext("U.S. Bureau of Labor Statistics via GOV.HOUSE   /   https://gov.house/data/inflation/", side=1, line=4, cex=.7)
dev.off()
