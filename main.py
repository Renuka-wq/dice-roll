from start import start_game
from instructions import instructions
from scoreboard import scoreboard
def menu():
    while True:
        print("\n---Welcome to meow games---\n1. Start Game\n2. Instructions\n3. Scoreboard\n4. Exit")
        choice = input("Please enter your choice (1-4): ")
        if choice == "1":
            start_game()
        elif choice == "2":
            instructions()
        elif choice == "3":
            scoreboard()
        elif choice == "4":
            print("Thank you for playing!")
            break
        else:
            print("Invalid choice. Please try again.")
menu()