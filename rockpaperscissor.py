#!/usr/bin/env python3
import random

choices = {
	"r": "Rock",
	"p": "Paper",
	"s": "Scissors",
}

user_score = 0
computer_score = 0

print("Rock Paper Scissor Game, Bro")
print("Type r for Rock, p for Paper, s for Scissor")

while True:
	user_choice = input("\nYour choice (r,p,s): ").lower()

	if user_choice not in choices:
		print("Bitch, its RPS game")
		continue

	computer_choice = random.choice(list(choices.keys()))

	print(f"You choose: {choices[user_choice]}")
	print(f"Computer choose: {choices[computer_choice]}")

	if user_choice == computer_choice:
		print("You a bot, why play like one then")
	elif (
		(user_choice == "r" and computer_choice == "s") or
		(user_choice == "p" and computer_choice == "r") or
		(user_choice == "s" and computer_choice == "p")
	):
		print("dude, you won this for now")
		user_score += 1
	else:
		print("you played like bot, but I played being bot better!!")
		computer_score += 1

	print(f"Score -> You: {user_score} | Computer: {computer_score}")

	play_again = input("Play another round? (y/n): ").lower()
	if play_again != "y":
		print("Game over")
		break
