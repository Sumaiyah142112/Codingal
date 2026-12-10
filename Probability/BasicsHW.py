import random
dice = [1,2,3,4,5,6]
rolls = random.choice(dice)
prob = dice.count(6) / len(dice)
print('Probability of rolling a 6 is: ',prob)
if rolls == 6:
    print('You can start playing!!')
else:
    print('OOps!! Roll Again!')