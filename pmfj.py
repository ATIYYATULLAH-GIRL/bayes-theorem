import scipy.stats as stats

prob1=stats.binom.pmf(2,10,0.5)
print("The probability of getting 2 heads out of 10 flips is",prob1)

prob2=stats.binom.pmf(4,10,0.5)
print("The probability of getting 4 heads out of 10 flips is",prob2)