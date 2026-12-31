import random

print("welcome to rock.paper,scissors game")
print("let's play \n")

choice=["rock","paper","scissors"]

while True:
  player_1=input("enter your choice: ").lower()
  if player_1 in choice:
    break
  else:
    print("your choice is invalid please choose rock,paper,scissors") 

player_2=random.choice(choice)

print(f"you chose:{player_1}")
print(f"computer chose:{player_2}\n")  

if player_1==player_2:
  print("it's a tie")
elif ((player_1=="rock" and player_2=="scissors") or (player_1=="paper" and player_2=="rock") or (player_1=="scissors" and player_2=="paper") or (player_1=="paper" and player_2=="scissors") or (player_1=="scissors" and player_2=="rock") or (player_1=="rock" and player_2=="paper")):
  print(f"you win! {player_1} beats {player_2}")
else:
  print(f"computer wins! {player_2} beats {player_1}")

play_again=input("do you want to play again? (yes/no): ").lower()
if play_again!="yes":
  print("thanks for playing")