def a_and_b(a,b):
    if a ==1:
        prob_student = 0.3
        if b == 1:
            prob_dining = 0.75
        else:
            prob_dining = 0.25
        print('Probability of b given a: ',prob_dining)

    if a == 2:
        prob_student = 0.7
        if b == 1:
            prob_dining = 0.6
        else:
            prob_dining = 0.4
        print('Probability of b given a: ',prob_dining)

    prob_a_and_b = prob_student * prob_dining
    return round(prob_a_and_b,3)

print('Check the probability of an event occuring. First enter your choices: ')

print('IS the Student a freshman?? \n 1.Yes \n 2.No')
a = int(input('Enter your choice(1/2): '))

print('Is the Student eating at the dining hall? \n 1.Yes \n 2.No')
b = int(input('Enter your choice(1/2): '))

print('Here is the probability of both events occuring: ',a_and_b(a,b))

##
def prob_a_and_b(a,b,total):
    prob_a = orange/total
    prob_bga= blue/(total-1)

    probA_and_B = prob_a * prob_bga
    return round(probA_and_B,3)

orange = int(input('Enter number of orange balls: '))
blue = int(input('Enter number of blue balls: '))
total = orange + blue
print('Probability of 1st getting an orange ball and then a blue ball: ')
print(prob_a_and_b(orange,blue,total))

##
##
Rs = int(input('Enter the number of red shirts: '))
Bs = int(input('Enter the number of red shirts: '))
Ws = int(input('Enter the number of red shirts: '))

total = Rs + Bs + Ws

prob_a = Bs/total
prob_b = Rs/total

prob_bga = prob_b
prob_aand_b = prob_a*prob_b
print('Probability that the second shirt is red given that the first shirt is blue: ')
print(round(prob_bga,3))

print('Probability that the second shirt is red and the first shirt is blue:')
print(round(prob_aand_b,3))

prob_a_without = Bs/total
prob_b_given_a_without = Rs / (total-1)
prob_a_and_b_without = prob_a_without *prob_b_given_a_without

print('Probability that the second shirt is red given that the first shirt is blue(without replacement): ')
print(round(prob_b_given_a_without,3))


print('Probability that the second shirt is red and the first shirt is blue(without replacement): ')
print(round(prob_a_and_b_without,3))


##
A = int(input('Enter number of Apples: '))
O = int(input('Enter number of Orange: '))
M = int(input('Enter number of Mango: '))
total =A+O+M

prob_apple = A/total
prob_orange = O/total
prob_of_not_mango = (A+O)/total

print('Probability of picking an Apple: ')
print(round(prob_apple,3))

print('Probability of not picking a Mango: ')
print(round(prob_of_not_mango,3))

prob_O_without = O/total
prob_A_After_O = A /(total-1)
prob_both = prob_O_without *prob_A_After_O

print('Probability of picking an Apple after an Orange(without replacement): ')
print(round(prob_A_After_O,3))

print('Probability of first picking an Orange than an apple(without replacement): ')
print(round(prob_both,3))