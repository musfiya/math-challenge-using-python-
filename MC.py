import random 
import time
operations=["+","-"]
min_value=2
max_value=50
def generate_problems():
    left=random.randint(min_value,max_value)
    right=random.randint(min_value,max_value)
    operator=random.choice(operations)
    expr=str(left)+""+operator+""+str(right)
    answer=eval(expr)
    return expr,answer
while True:
    players=input("enter the number of players playing this game").strip().lower()
    if players.isdigit():
        players=int(players)
        if 2<=players<=4:
            break
        else:
            print("you need minimum of two players to play this game ")
    else:
        print("enter a valid number")
players_time=[]
for player_idx in range(players):
    print("your turn is about to start buckle up genuis")
    print(f"this is player {player_idx+1} turn")
    time.sleep(4)
    wrong=0
    total_problems=10
    print("---------------")
    print(" the math challenge is on")
    start_time=time.time()
    for i in range(total_problems):
        expr,answer=generate_problems()
        while True:
            guess=input("problem #"+str(i+1)+":"+expr+"=")
            if guess==str(answer):
                break
            wrong+=1
    end_time=time.time()
    total_time=end_time-start_time
    players_time.append(total_time)

    print("nice work you have finished in",total_time,"seconds")
    print("--------------")
    min_timing=min(players_time)
    winning_idx=players_time.index(min_timing)
print(f"player number {winning_idx+1} has won")
for i,t in enumerate(players_time):
    print(f"players{i+1}:time={t:.2f}seconds")
print("better luck next time to the other player ")
