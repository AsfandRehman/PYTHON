import random

n = random.randint(1, 100)
a = -1
guesses = 0

while(a != n):
    a = int(input("Guess a number between 1 and 100: ")) 
    if a < n:
        print("Guess a higher number")
        guesses += 1
    elif a > n:
        print("Guess a lower number")
        guesses += 1

print(f"Congratulations! You guessed the number {n} in {guesses} tries.")