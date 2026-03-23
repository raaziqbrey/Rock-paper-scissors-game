import random

def game():
    running = True

    while running:
        user_choice = input("What do you pick? Rock, paper or scissors?: ").lower()
        choices = ["rock", "paper", "scissors"]
        computer_choice = random.choice(choices)

        if user_choice == computer_choice:
            print("Tie!")
            print(f"You picked: {user_choice}. Computer picked: {computer_choice}.")
            break
        elif user_choice == "rock" and computer_choice == "paper":
            print("You lose!")
            print(f"You picked: {user_choice}. Computer picked: {computer_choice}.")
            break
        elif user_choice == "paper" and computer_choice == "scissors":
            print("You lose!")
            print(f"You picked: {user_choice}. Computer picked: {computer_choice}.")
            break
        elif user_choice == "scissors" and computer_choice == "rock":
            print("You lose!")
            print(f"You picked: {user_choice}. Computer picked: {computer_choice}.")
            break
        elif user_choice == "rock" and computer_choice == "scissors":
            print("You win!")
            print(f"You picked: {user_choice}. Computer picked: {computer_choice}.")
            break
        elif user_choice == "paper" and computer_choice == "rock":
            print("You win!")
            print(f"You picked: {user_choice}. Computer picked: {computer_choice}.") 
            break 
        elif user_choice == "scissors" and computer_choice == "paper":
            print("You win!")
            print(f"You picked: {user_choice}. Computer picked: {computer_choice}.")
            break
        else:
            print("Inavlid choice. Please type in 'Rock', 'Paper' or 'Scissors'.")
game()