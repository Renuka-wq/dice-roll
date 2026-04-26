scores={}
def scoreboard():
    print("\n---Scoreboard---")
    for player, score in scores.items():
        print(f"{player}: {score}")