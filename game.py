#!/usr/bin/env python3

import random

print("welcome to the number guessing game")
print("I am thinking of a number game between 1 to 77")

secret_number = random.randint(1, 77)
attempts = 0

while True:
	guess = input("Enter your guess: ")
	if not guess.isdigit():
		print("please enter a valid number bitch")
		continue
	guess = int(guess)
	attempts += 1

	if guess < secret_number:
		print("too low!")
	elif guess > secret_number:
		print("too high bro!")
	else:
		print(f" Correcto! You guessed the right it in {attempts} attempts.")
		break
