from single import single
from multi import multi
def start_game():
    print("Starting the game...")
    print("Please choose a game mode:")
    print("1. Single Player")
    print("2. Multi Player")
    print("3. Back to Menu")
    mode_choice = input("Enter your choice (1-3): ")
    if mode_choice.isdigit():
        mode_choice = int(mode_choice)
        if mode_choice == 1:
            print("You have chosen Single Player mode.")
            single()
        elif mode_choice == 2:
            print("You have chosen Multi Player mode.")
            multi()
        elif mode_choice == 3:
            return
        else:
            print("Invalid choice. Please try again.")