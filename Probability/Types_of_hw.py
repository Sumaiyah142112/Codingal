#Calculate the probability of observing 12 or more days of rain in the next 30 days when we expected 10 Also,calculate the probability of observing between 12 and 18 days of rain.

import scipy.stats as stats

days = int(input('How many days in the month?: '))
expected = float(input('How many rainy days do we expect?: '))

p = expected/days

print('Chance of rain on one day: ',p)

#part2
prob = 1-  stats.binom.cdf(12,days,p)

print('P(12 or more rainy days): ',round(prob,4))

prob1 = stats.binom.cdf(18,days,p)- stats.binom.cdf(11,days,p)
print('P(Between 12 & 18 days): ',round(prob1,4))

