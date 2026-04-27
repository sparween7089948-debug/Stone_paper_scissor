import random

options = ("stone", "paper", "scissors")

def start_game():
    playing = True

    while playing:
        player = None
        computer = random.choice(options)

        while player not in options:
            player = input("Enter a choice (stone, paper, scissors): ").strip().lower()

        print(f"player: {player}")
        print(f"computer: {computer}")

        if player == computer:
            print("It's a tie!")
        elif player == "stone" and computer == "scissors":
            print("You win!")
        elif player == "paper" and computer == "stone":
            print("You win!")
        elif player == "scissors" and computer == "paper":
            print("You win!")
        else:
            print("You lose!")

        play_again = input("Play again? (y/n): ").lower()
        if play_again != "y":
            playing = False
            break

    print("Thanks for playing!")

start_game()