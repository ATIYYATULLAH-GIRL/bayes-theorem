import numpy as np
import scipy.stats as stats

#simulate the outcome of rolling a fair dice with n sides for a given number of times
dice_sides=int(input("Enter the number of sides for dice whether 6/12: "))
dice=range(1,dice_sides)

#set number of rolls
num_rolls=int(input("Enter the number of times you want to roll the dice: "))

#roll the dice the set amount of times
result=np.random.choice(dice, size=num_rolls, replace=True)
print(result)



#new activity
#suppose we flip a coin ten times, calculate the probability of observing three heads
prob1=stats.binom.pmf(3,10,0.5)
print(prob1)

#probability of getting more than two heads
prob2=1-stats.binom.pmf(0,10,0.5)-stats.binom.pmf(1,10,0.5)-stats.binom.pmf(2,10,0.5)
print(prob2)