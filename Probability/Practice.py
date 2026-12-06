import random

roll = [1,2,3,4,5,6]
for num in roll:
    if num %2 == 0:
        print('Even')
    else:
        print('odd')

tosses = 10
events = ['Heads','Tails']
rand = random.choice(events)
total_head = 0
for head in events:
    if rand == 'Heads':
        total_head += 1
print(total_head)

rand = random.randint(1,10)
Guess = int(input("Enter a number: "))
if Guess == rand:
    print('You guessed it right!')
else:
    print('Oops!! Try Again')