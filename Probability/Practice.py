import scipy.stats as stats

n =10
p = 0.5

prob = 1-stats.binom.cdf(6,n,p)



lambdaa = 10
k= 6

probb = stats.poisson.pmf(k,lambdaa)

prob2 = stats.poisson.pmf(12,lambdaa)+stats.poisson.pmf(13,lambdaa)+stats.poisson.pmf(14,lambdaa)


lambdaaa = 15
prob3 = 1-stats.poisson.cdf(20,lambdaaa)

prob4 = stats.poisson.cdf(21,lambdaaa)-stats.poisson.cdf(16,lambdaaa)



lambda_v = 9

p1= stats.poisson.pmf(7,lambda_v)
p1= stats.poisson.cdf(12,lambda_v)
p1= 1-stats.poisson.pmf(15,lambda_v)

p = 0.6
n= 10

bi = stats.binom.pmf(6,n,p)
bi = stats.binom.cdf(8,n,p)

lamb = 4
pp = 1-stats.poisson.cdf(2,lamb)
pp2 = stats.poisson.cdf(5,lamb)-stats.poisson.cdf(0,lamb)



