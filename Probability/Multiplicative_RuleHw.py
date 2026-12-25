#There are 1 red ball, 6 blue balls, and 3 white balls in a basket. Two balls are randomly selected.
#If the two balls are of white colour. then you win a prize. Find the probability that the second ball
#is also white given that the first ball is white. (Assume that the first shirt is replaced).

R_ball = 1
B_ball = 6
W_ball = 3
total = W_ball+R_ball+B_ball

prob_f_W = W_ball/total
prob_s_W = W_ball/total

prob_both_W = prob_f_W*prob_s_W
print('Probability of getting the FIRST 2 balls WHITE: ',prob_both_W)