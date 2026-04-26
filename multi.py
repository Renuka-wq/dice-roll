from roll import roll_dice
from scoreboard import scores
from scoreboard import scoreboard
def multi():
    while True:
        print("\n---Multi Player Mode---\n1. Start Game\n2. Back to Menu")
        choice = input("Please enter your choice (1-2): ")
        if choice == "1":
            print("Starting Multi Player game...")
            player1_name = input("Player 1, please enter your name: ")
            player2_name = input("Player 2, please enter your name: ")
            if player1_name not in scores:
                scores[player1_name] = 0
            if player2_name not in scores:
                scores[player2_name] = 0
            input("Press Enter to roll the dice...")
            player1=roll_dice()
            print(f"{player1_name} rolled a {player1}.")
            input("Press Enter to roll the dice...")
            player2=roll_dice()
            print(f"{player2_name} rolled a {player2}.")
            if player1 > player2:
                print(f"{player1_name} wins with a roll of {player1} against {player2_name}'s roll of {player2}!") 
                scores[player1_name] += 1
                scoreboard()
            elif player2 > player1:
                print(f"{player2_name} wins with a roll of {player2} against {player1_name}'s roll of {player1}!")
                scores[player2_name] += 1
                scoreboard()
            else:
                print(f"It's a tie! Both {player1_name} and {player2_name} rolled a {player1}!")
                scoreboard()
            want_to_roll_again = input("Do you want to play again? (yes - y /no - n): ")
            if want_to_roll_again.lower() == 'y' or want_to_roll_again.lower() == 'yes':
                continue
        elif choice == "2":
            return
        else:
            print("Invalid choice. Please try again.")
    wana_play_again = input("Do you want to play again? (yes - y /no - n): ")
    if wana_play_again.lower() == 'y' or wana_play_again.lower() == 'yes':
        multi()
    else:
        print("Thank you for playing! See you next time!")
        return
