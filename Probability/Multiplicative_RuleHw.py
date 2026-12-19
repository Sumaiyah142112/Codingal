R_ball = 1
B_ball = 6
W_ball = 3
total = W_ball+R_ball+B_ball

prob_f_W = W_ball/total
prob_s_W = W_ball/total

prob_both_W = prob_f_W*prob_s_W
print('Probability of getting the FIRST 2 balls WHITE: ',prob_both_W)