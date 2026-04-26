from roll import roll_dice
def single():
    while True:

        print("Continue enjoying Single Player mode!"
          "This mode is perfect for practicing your skills and having fun on your own.")
        player_name = input("Please enter your name: ")
        print(f"Welcome, {player_name}! Get ready to play and have fun!")
        player = roll_dice()
        print(f"{player_name} rolled a {player}.")
        want_to_play = input("Do you want to play again? (yes - y /no - n): ")
        wana_play_again = input("Do you want to play again? (yes - y /no - n): ")
        if wana_play_again.lower() == 'y' or wana_play_again.lower() == 'yes':
            single()
        else:
            print("Thank you for playing! See you next time!")
            return