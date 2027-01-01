#Calculate the probability of observing more than 6 heads from 10 fair coin flips using CDF.
import scipy.stats as stats
n = 10 #No. of coin tosses
p = 0.5 #Prob of heads
prob = 1 - stats.binom.cdf(6,n,p) #Prob of more than 6
print('The prob of getting more than 3 heads is 10 coin tosses is: ',prob)

#Suppose that we expect it to rain 10 times in the next 30 days. The number of times it rains in the next 30 days is “Poisson distributed” with lambda = 10. Calculate the probability of exactly 6 days of rain. Also, calculate the probability of 12-14 days of rain.

lambda_value = 10 #avg
k = 6 #exact value
#Prob of exactly 6 rainy days
prob1 = stats.poisson.pmf(k,lambda_value)
print('Probability of raining for exaclty 6 days: ',round(prob1,3))


prob2 = stats.poisson.pmf(12,lambda_value) + stats.poisson.pmf(13,lambda_value)+ stats.poisson.pmf(14,lambda_value)
print('Prob of raining for 12 - 14 days: ',prob2)

#Working at a call center where the average number of calls between 9am and 10am is 15 calls, what is the probability of observing more than 20 calls? Also, find the probability of observing between 17 to 21 calls when the expected number of calls is 15.

lambda_value = 15 #avg_value
prob3 = 1 - stats.poisson.cdf(20,lambda_value)
print('Prob of recieving more than 20 calls: ',round(prob3,3))

prob4 = stats.poisson.cdf(21,lambda_value)-stats.poisson.cdf(16,lambda_value)
print('Prob of recieving bw 17 to 21 calls: ',round(prob4,4))

#A bank receives on average 9 customers per hour. Find:
# Probability of exactly 7 customers.Probability of at most 12 customers.Probability of more than 15 customers.

lambda_value = 9
prob1 = stats.poisson.pmf(7,lambda_value)
print(round(prob1,4))

prob2= stats.poisson.cdf(12,lambda_value)
print(round(prob2,4))

prob3= stats.poisson.cdf(15,lambda_value)
print(round(prob3,4))

#** Binomial Distribution** A player shoots 10 free throws. Probability of scoring each shot is 0.6. Find:
# Probability of exactly 6 successful shots.
# Probability of at most 8 successful shots.

n = 10
p = 0.6

prob4 = stats.binom.pmf(6,n,p)
print(round(prob4,3))

prob5 = stats.binom.cdf(8,n,p)
print(round(prob5,4))

#A web recieves an avg of 4 complaints per day.Find: 1.Prob of atleast 2 complaints. 2.Prob of bw 1&5 complaints(inclusive)
lambda_value = 4
prob1 = 1 - stats.poisson.cdf(1,lambda_value)
print(round(prob1,4))

prob2 = stats.poisson.cdf(5,lambda_value)-stats.poisson.cdf(0,lambda_value)
print(round(prob2,4))

# : https://colab.research.google.com/drive/1nkpe23HHoKUeqXpy35l_MF9yM-RzgoFV#scrollTo=02fvS0jRQDlS 
# : https://colab.research.google.com/drive/1of-bYMdidB8SxSMKqkl44uaiTSisQk2C?usp=sharing


