#Find the calculate the probability of observing between 2 and 4 heads from 10 coin flips using Probability Mass Function

import scipy.stats as stats
n = 10 #no.of flips
prob_bw_2_and_4 = stats.binom.pmf(2,n,0.5) + stats.binom.pmf(3,n,0.5)+ stats.binom.pmf(4,n,0.5)
print('Probability of heads between 2 and 4: ',prob_bw_2_and_4)


