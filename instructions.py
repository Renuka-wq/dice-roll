def instructions():
    while True:
        print("\n---Instructions---")
        print("1. The game is played with a six-sided die.")
        print("2. Each player takes turns rolling the die.")
        print("3. The player with the highest roll wins the round.")
        print("4. The first player to win 3 rounds wins the game.")
        print("5. If both players roll the same number, it's a tie and no one wins that round.")
        print("6. Have fun playing and may the best roller win!")
        back_to_menu = input("Do you want to go back to the menu? (yes - y /no - n): ")
        if back_to_menu.lower() == 'y' or back_to_menu.lower() == 'yes':
            from main import menu
            menu()
            break