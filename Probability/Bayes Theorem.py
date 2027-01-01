#Suppose that the following is true (this is shown in the first set of branches in the diagram): - 20 percent of the population has strep throat. - 80 percent of the population does not have strep throat. Now suppose that we test a bunch of people for strep throat. The possible results of these tests are shown in the next set of branches: - If a person has strep throat, there is an 85% chance their test will be positive and a 15% chance it will be negative. - If a person does not have strep throat, there is a 98% chance their test will be negative and a 2% chance it will be positive.

def find_prob(a,b):
    if a ==1:
        prob_a = 0.2
        if b == 1:
            prob_bga = 0.85
        elif b == 2:
            prob_bga = 0.15
        else:
            print("Invalid Choice")

        prob_a_and_b = prob_a * prob_bga
        print("Probability of b given a: ",prob_bga)
        print('Probability of both the events occuring: ',prob_a_and_b)

    elif a ==2:
            prob_a = 0.8
            if b == 1:
                prob_bga = 0.02
            elif b == 2:
                prob_bga = 0.98
            else:
                print("Invalid Choice")
    
            prob_a_and_b = prob_a * prob_bga
            print("Probability of b given a: ",prob_bga)
            print('Probability of both the events occuring: ',prob_a_and_b)

    else:
        print('Invalid Choice')

    print("Let's calculate probability. Plz enter a valid choice. ")
    print('Person has strep throat? \n 1.Yes \n 2. No')
    a = int(input('Enter your choice (1/2): '))
    print('Person has test Positive? \n 1.Yes 2. No')
    b = int(input('Enter your choice (1/2): '))
    print("PRobabilities of a and b: ")
    find_prob(a,b)



#Suppose that the following is true (this is shown in the first set of branches in the diagram): - 20 percent of the population has strep throat. - 80 percent of the population does not have strep throat. Now suppose that we test a bunch of people for strep throat. The possible results of these tests are shown in the next set of branches: - If a person has strep throat, there is an 85% chance their test will be positive and a 15% chance it will be negative. - If a person does not have strep throat, there is a 98% chance their test will be negative and a 2% chance it will be positive. From previous experiment, we already know that probability of a positive test result given that the person has step throat is - 0.85 Find out the probability, if someone gets a positive result, what is the probability that they have strep throat?
prob_strep_throat = 0.2
prob_st_pos = 0.2*0.85
prob_nst_pos = 0.8*0.02
prob_pos = prob_st_pos+prob_nst_pos
prob_ps_given_st= 0.85
prob_result = (prob_strep_throat*prob_ps_given_st)/prob_pos
print('Probability of person having strep throat is: ',round((prob_result),3))


def find_prob(d,t):
    if d == 1:
        prob_d = 0.05
        if t == 1:
            prob_t_given_d = 0.90
        elif t==2:
            prob_t_given_d = 0.10
        else:
            print('Invalid Test Choice')
            return
        joint_prob = prob_d*prob_t_given_d

        print('Probability of test given disease: ',prob_t_given_d)
        print('Joint Prob(Test & Disease): ',joint_prob)
    
    elif d == 2:
            prob_d = 0.95
            if t == 1:
                prob_t_given_d = 0.10
            elif t==2:
                prob_t_given_d = 0.90
            else:
                print('Invalid Test Choice')
                return
            joint_prob = prob_d*prob_t_given_d
    
            print('Probability of test given disease: ',prob_t_given_d)
            print('Joint Prob(Test & Disease): ',joint_prob)

    else:
        print('Invalid Disease Choice')
        return

print('Medical Test Probability Calculator\n')

print('Does this person Have Disease?')
print('1.Yes')
print('2.No')
d= int(input("Enter Choice(1/2): "))
print('Test Result?')
print('1.Positive')
print('2.Negative')
t= int(input("Enter Choice(1/2): "))

print('\nResult')
find_prob(d,t)

def bayes_theorem():
        p_d = 0.05
        p_not_d = 0.95
        p_pos_given_d = 0.90
        p_pos_given_not_d = 0.10

        p_positive = (p_d*p_pos_given_d)+ (p_not_d*p_pos_given_not_d)
        p_d_given_positive = (p_pos_given_d*p_d)/p_positive
        print("\nUsing Bayes Thorem")
        print("Prob of having disease after testing positive: ")
        print(p_d_given_positive)


bayes_theorem()
                                

import numpy as np


die_sides = int(input("enter number of sides for dice (6/12) : "))
die = range(1, die_sides)


num_rolls = int(input("Enter number of times you want to roll the dice : "))


results = np.random.choice(die, size = num_rolls, replace = True)
print(results)


import scipy.stats as stats

x = 3
n = 10
prob_1 = stats.binom.pmf(x, n, 0.5)
print("Probability of getting 3 heads")
print(prob_1)

prob_2 = 1-stats.binom.pmf(0, n=10, p=.5)-stats.binom.pmf(1, n=10, p=.5)-stats.binom.pmf(2, n=10, p=.5)
print("Probability of getting more than 2 heads")
print(prob_2)