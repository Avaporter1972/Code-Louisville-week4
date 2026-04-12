import random

mylist = ["rock", "paper", "scissor"]
player = None
computer = random.choice(mylist)

while player not in mylist:
    player = input("Please enter :rock, paper or scissor:")

print(f'Player: {player}')
print(f'Computer: {computer}')

if player == computer:
    print("It's a tie!")
elif (player == "rock" and computer == "scissor"):
    print('You win')
elif(player == "paper" and computer == "rock"):
    print('You win')
elif(player == "scissor" and computer == "paper"):
    print('You win')

else:
    print('You lose')



