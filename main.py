import random
from unittest import result

def pick_ball_experiment():
    balls = ['Blue' , 'Red' , 'Green' ]

    result = random.choice(balls)
    print(result)
    
    pro = balls.count('Red')/len(balls)
    print("Probability of Picking Red Ball is:", pro)
    
    if result == 'Red':
          return 'Red Ball was Picked'
    else:
            return 'Better luck next time!'
    
res = pick_ball_experiment()
print(res)
    
