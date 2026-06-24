import random
while True:
    choices = ["rock", "paper", "scissors"]
    computer_choice = random.choice(choices)
    user = input("enter your choice(rock,paper,scissors): ").lower()
    
    if user not in choices:
        print("Invalid choice.")
    elif(user==computer_choice):
        print("It's a tie")
    elif(user=='rock' and computer_choice=='paper') or (user=='paper' and computer_choice=='scissors') or (user=='scissors' and computer_choice=='rock'):
     print("Computer wins")
    else:
        print("You win")
    exit=input("Do you want to exit (yes/no):")
    if exit.lower()=='yes':
       break