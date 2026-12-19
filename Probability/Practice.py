def prob_a_and_b(a,b,total):
    prob_a = orange/total
    prob_bga = blue/(total-1)

    prb_A_and_B = prob_a * prob_bga
    return round(prb_A_and_B,3)

orange = int(input('Enter the number of orange balls: '))
blue = int(input('Enter the number of blue balls: '))
total = orange + blue
print('Probability of of orange then blue is : ')
print(prob_a_and_b(orange,blue,total))

Rs = int(input('Enter the number of red shirts: '))
Bs = int(input('Enter the number of red shirts: '))
Ws = int(input('Enter the number of red shirts: '))
total = Rs+Bs+Ws

prob_a = Bs / total
prob_b = Rs/total

prob_bga = prob_b
prob_aand_b = prob_a*prob_b

print('Probability that the second shirt is red given that the first shirt is blue: ')
print(round(prob_bga,3))

print('Probability that the second shirt is red and the first shirt is blue:')
print(round(prob_aand_b,3))

prob_a_without = Bs/total
prob_b_without = Rs/(total-1)
prob_a_an_b = prob_a_without*prob_b_without

A = int(input('Enter number of Apples: '))
O = int(input('Enter number of Orange: '))
M = int(input('Enter number of Mango: '))
total =A+O+M

prob_A = A/total
prob_O = O/total
prob_of_not_mango = (A+O)/total

print('Probability of picking an Apple: ')
print(round(prob_A,3))

print('Probability of not picking a Mango: ')
print(round(prob_of_not_mango,3))


prob_O_withut = O/total
prob_a_without = A/(total-1)
prob_both = prob_O_withut*prob_a_without

print('Probability of picking an Apple after an Orange(without replacement): ')
print(round(prob_a_without,3))

print('Probability of first picking an Orange than an apple(without replacement): ')
print(round(prob_both,3))




