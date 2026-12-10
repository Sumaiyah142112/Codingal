import random
total_tosses=1000
head_count = 0
for i in range(total_tosses):
    toss = random.choice(['Heads','Tails'])
    if toss == 'Heads':
        head_count +=1

probability = head_count/total_tosses
print('Probability of getting heads: ',probability)

def coint_toss_experiment(): 
    outcomes = ['Head','Tails']
    result = random.choice(outcomes)
    pro = outcomes.count('Head')/len(outcomes)
    print('Probability of getting head: ',pro)
    if result == 'Head':
        return 'You got heads!!'
    else:
        return 'You got Tails!Try Again!'
res = coint_toss_experiment()
print(res)    

def pick_ball_experiment():
    balls = ['Red','Blue','Green']
    result = random.choice(balls)
    pro = balls.count('Red')/len(balls)
    print('Probability of getting Red ball: ',pro)
    if result == 'Red':
        return 'Red ball it is!!'
    else:
        return 'Better luck next time!'
res = pick_ball_experiment()
print(res)

def dice_roll():
    numbers = [1,2,3,4,5,6]
    result = random.choice(numbers)
    even = [2,4,6]
    pro = len(even)/len(numbers)
    print('Probability of getting an Even number: ',pro)
    if result in even:
        return f'You rolled {result}. It is an even number!!'
    else:
        return f'You rolled {result}. It is not an even number!!'

res = dice_roll()
print(res)


total_count = 500
even = 0

for i in range(total_count):
    roll = random.randint(1,6)
    if roll % 2 == 0:
        even += 1
    prob_of_even = even/total_count

print('Even Numbers rolled: ',even)
print('Probability of getting an even number: ',prob_of_even)



#EXTRAS


choice = random.randint(1,6)
if choice % 2 ==0:
    print('Even')
else:
    print('Odd')

count = 0
for i in range(10):
    res= random.choice(['Head','Tail'])
    if res == "Head":
        count +=1 
print('Count: ',count)

number = random.randint(1,10)
input = int(input('Enter a number bw 1 to 10: '))

if input == number:
    print('Correct Guess!!')
else:
    print('OOPSS!! Try Again!! The number was: ',number)
