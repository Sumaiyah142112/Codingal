all_students = {1,2,3,4,5,6,7,8,9,10}
chess = {1,2,3,4}
robotics ={3,4,5,6,7}
drama = {8,9,10}

print("Students in Chess or Robotics: ",chess.union(robotics))
print("Students in Chess And Robotics: ",chess.intersection(robotics))

print('\nPart:2 Addition Rule: ')

def p_chess_robotics():
    p_chess = len(chess)/len(all_students)
    p_robotics = len(robotics)/len(all_students)
    intersection = chess.intersection(robotics)
    prob_intersection = len(intersection)/len(all_students)
    return p_chess+p_robotics-prob_intersection
print('Probability of Chess OR Robotics: ',p_chess_robotics())

p_from_union = len(chess.union(robotics)) / len(all_students)
print("Counted from the union =", p_from_union)
print("Match?", p_chess_robotics() == p_from_union)

print('\nMutually Exclusive Events')

def mutually():
    prob_chess = len(chess)/len(all_students)
    prob_drama = len(drama)/len(all_students)
    return prob_chess+prob_drama
print('Probability of students in Chess OR Drama: ',mutually())
print('Chess AND Drama: ',chess.intersection(drama))

print('\nProbability of Dependant or Independant Events')
winning = 2
total = 5

p_put_back = winning/total
print('\nProbability of winning if the ticket is put back: ',p_put_back,'\nIndependent events')

p_Not_put_back = (winning-1)/(total-1)
print('\nProbability of winning if the ticket is Not put back: ',p_Not_put_back,'\nDependent events')

