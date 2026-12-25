def strep_throat(a,b):
    if a == 1:
        prob_s = 0.2
        if b == 1:
            prob_p = 0.85
        elif b == 2:
            prob_p == 0.15
        else:
            print("invalid Choice")
        
        prob_a_and_b = prob_s*prob_p
        print('Probability of strep thorat given positive: ',prob_p)
        print('Probabilyt of both the events: ',prob_a_and_b)

    elif a == 2:
        prob_s == 0.8
        if b==1:
            prob_p == 0.98
        elif b == 2:
            prob_p == 0.2
        else:
            print('Invalid Choice')
        prob_a_and_b = prob_s*prob_p
        print('Probability of strep thorat given positive: ',prob_p)
        print('Probabilyt of both the events: ',prob_a_and_b)
    
    else:
        print('Invalid Choice')

print("Let's calculate probability. Plz enter a valid choice. ")
print('Person has strep throat? \n 1.Yes \n 2. No')
a = int(input('Enter your choice (1/2): '))
print('Person has test Positive? \n 1.Yes 2. No')
b = int(input('Enter your choice (1/2): '))
print("PRobabilities of a and b: ")
strep_throat(a,b)

prob_st = 0.2
prob_pos_st= 0.2*0.85
prob_notst_ps = 0.8*0.02
prob_ps = prob_notst_ps+prob_pos_st

prob_ps_st = 0.85

prob_st_ps = (prob_st * prob_ps_st)/prob_ps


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


def bayes_theorem():
    p_d = 0.05
    p_not_d = 0.95
    p_pos_given_d = 0.90
    p_pos_given_not_d = 0.10

    p_pos = (p_d*p_pos_given_d)+(p_not_d*p_pos_given_not_d)

    p_d_given_p = (p_pos_given_d*p_d)/p_pos
    print("\nUsing Bayes Thorem")
    print("Prob of having disease after testing positive: ")
    print(p_d_given_p)
    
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
bayes_theorem()






