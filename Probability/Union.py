import random

set1 = {'A','B','C','D','E'}
set2 = {'B','D','V','X','Y','Z'}

union = set1.union(set2)
total_guests = list(union)
print('Total Guests to be invited in the party are: ',len(total_guests))
print('Guests Lists: ',total_guests)

set1 = {'A','B','C','D','E'}
set2 = {'B','D','V','X','Y','Z'}

Intersection = set1.intersection(set2)
total_guests = list(Intersection)
print('Total Guests to be invited in the party are: ',len(total_guests))
print('Guests Lists: ',total_guests)

def prob_a_or_b(a,b,all_possible_outcomes):
    prob_a = len(a)/len(all_possible_outcomes)
    prob_b = len(b)/len(all_possible_outcomes)
    intersection = a.intersection(b)
    prob_inter = len(intersection)/len(all_possible_outcomes)
    return prob_a+prob_b-prob_inter

even = {2,4,6}
greater_than_two = {3,4,5,6}
all_possible_rolls = {1,2,3,4,5,6}

print('Probability of getting an even number or a number greater than 2: ')
print(prob_a_or_b(even,greater_than_two,all_possible_rolls))

def prob_a_or_b(a,b,all_letters):
    prob_a = len(a)/len(all_letters)
    prob_b = len(b)/len(all_letters)
    intersection = a.intersection(b)
    prob_inter = len(intersection)/len(all_letters)
    return (prob_a+prob_b-prob_inter)

vowels = {'A','E','I','O','U'}
first_half = {'A','B','C','D','E','F','G','H','I','J','K','L','M'}
all_letters = {'A','B','C','D','E','F','G','H','I','J','K','L','M','N','O','P','Q','R','S','T','U','V','W','X','Y','Z'}

print('Probability of selecting a vowel or a letter from A to M: ')
print(prob_a_or_b(vowels,first_half,all_letters))

def independant_prob(a,b):
    return a*b
p_heads = 1/2
p_rolls = 1/6

result = independant_prob(p_heads,p_rolls)
print('Probability of getting Heads and a 6: ',result)

def dependant_prob():
    total_cards = 52
    red_cards = 26

    p_first_red = red_cards/total_cards
    p_second_red = red_cards-1/total_cards-1

    return p_first_red*p_second_red

print('Probability of drawing Two red cards: ',dependant_prob())

def mutually_exclusive(p_a,p_b):
    return p_a+p_b

p_heads = 1/2
p_rolls = 1/2

print('Probability of getting Heads or Tails: ',mutually_exclusive(p_heads,p_rolls))

def stimulate_dice_rolls(n):
    count = 0
    for _ in range(n):
        if random.randint(1,6) > 4:
            count +=1 
    return count / n

print('Experimental Probability: ',stimulate_dice_rolls(10000))


numbers = {1,2,3,4,5,6,7,8,9,10}
multiples_of_2 = {2,4,6,8,10}
multiples_of_3 = {3,6,9}

intersection = multiples_of_2.intersection(multiples_of_3)

prob = (len(multiples_of_2) + len(multiples_of_3)-len(intersection))/len(numbers)

print('Probability: ',prob)
    

numbers = {1,2,3,4,5,6}
even = {2,4}

prob = len(even)/len(numbers)
print(prob)

def prob_of_six():
    ran = random.randint(1,6)

    if ran == 6:
        print('You Got it!')
    else:
        print('Try Again!')

prob_of_six()



    
    