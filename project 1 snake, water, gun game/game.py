
'''
-1 for water
0 for gun
1 for snake
'''
import random

computer = random.choice([-1, 0, 1])
choice = input("Enter your choice (0 for gun, 1 for snake, -1 for water): ")
code = {"g": 0, "s": 1, "w": -1}
you = code[choice]

print(f"Computer chose: {computer}, You chose: {you}")

if(computer == -1 and you == 0):
    print("You win! Gun beats water.")
elif(computer == 0 and you == 1):
    print("You win! Snake beats gun.")

elif(computer == 1 and you == -1):
    print("You win! Water beats snake.")
elif(computer == 0 and you == -1):
    print("You lose! Water beats gun.")

elif(computer == 1 and you == 0):
    print("You lose! Gun beats snake.")
elif(computer == -1 and you == 1):
    print("You lose! Snake beats water.")

elif(computer == you):
    print("It's a tie! You both chose the same.")

else:
    print("Invalid choice! Please enter 0 for gun, 1 for snake, or -1 for water.")