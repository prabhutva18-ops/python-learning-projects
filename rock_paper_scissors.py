import random

# Define the possible choices in the game.
options = ("rock", "paper", "scissors")
play = True

# Outer loop to allow replaying the game.
while play:
    round = 0
    player_points = 0
    computer_points = 0
    

    # Ask the player how many rounds they want to play.
    rounds = int(input("Enter the number of rounds you want to play: "))

    # Play through the specified number of rounds.
    while round < rounds:
        computer = random.choice(options)

        # Display the current round number.
        print(f"Round {round + 1}")

        # Get the player's choice and normalize it to lowercase.
        player = input("Enter your choice (rock, paper, or scissors): ").lower()
        print()

        # Determine round outcome.
        if player == computer:
            print(f"Computer chose {computer}. It's a tie!")
            print("-------------------------------------------------------------")
            print()
        elif (
            (player == "rock" and computer == "scissors")
            or (player == "paper" and computer == "rock")
            or (player == "scissors" and computer == "paper")
        ):
            print(f"Computer chose {computer}. You win!")
            print("-------------------------------------------------------------")
            print()
            player_points += 1
        else:
            print(f"Computer chose {computer}. You lose!")
            print("-------------------------------------------------------------")
            print()
            computer_points += 1

        round += 1
        
    
     


    # After the round loop, compare the final scores and print the result.
    if player_points > computer_points:
        print(
            f"Congratulations 🎉🎉🎉 !!!! You won the game with having {player_points} points in your hand!"
        )
        print(f"Computer scored {computer_points} points.")
        print("-------------------------------------------------------------")
        print()
    elif player_points < computer_points:
        print(
            f"Ohhh Shittt 🫣 !!! You lost the game with having {player_points} points in your hand!"
        )
        print(f"Computer scored {computer_points} points.")
        print("-------------------------------------------------------------")
        print()
    else:
        print(f"The game is a tie  🤝🤝  with both players having {player_points} points!")
        print("-------------------------------------------------------------")
        print()

    # Ask whether the player wants to play again.
    play_again = input("Do you want to play again? (y/n): ").strip().lower()
    if play_again == "y":
        print("Great! Let's play again!")
        print()
        play = True
    else:
        play = False
        print("Thanks for playing! See you next time.")
