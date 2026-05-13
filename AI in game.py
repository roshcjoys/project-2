import random

j = input("Enter your name: ")
print("Glad to meet you", j)
print("Today we are going to be playing Rock Paper Scissors")



def ai_move():
    return random.choice(["rock", "paper", "scissors"])



def determine_winner(player, ai):
    if player == ai:
        return "tie"
    elif (
        (player == "rock" and ai == "scissors") or
        (player == "paper" and ai == "rock") or
        (player == "scissors" and ai == "paper")
    ):
        return "player"
    else:
        return "ai"



def play_game():

    player_score = 0
    ai_score = 0

    print("=== Rock Paper Scissors ===")
    print("First to 10 points wins!")

    while True:

        
        player_move = input("\nEnter rock, paper, or scissors: ").lower().strip()

    
        while player_move not in ["rock", "paper", "scissors"]:
            print("Invalid input! Please enter rock, paper, or scissors.")
            player_move = input("Enter your move: ").lower().strip()

        
        computer_move = ai_move()

        print(f"You chose: {player_move}")
        print(f"AI chose: {computer_move}")

        
        result = determine_winner(player_move, computer_move)

        if result == "tie":
            print("It's a tie!")

        elif result == "player":
            print("You win this round!")
            player_score += 1

        else:
            print("AI wins this round!")
            ai_score += 1

        
        print(f"Score -> You: {player_score} | AI: {ai_score}")

        
        if player_score == 10 or ai_score == 10:

            print("\n=== GAME OVER ===")

            if player_score == 10:
                print("Congratulations! You won the game!")

            else:
                print("The AI won the game!")

            
            choice = input("\nDo you want to play again? (yes/no): ").lower().strip()

            if choice == "yes":
                player_score = 0
                ai_score = 0
                print("\nStarting a new game...")

            else:
                print("Thanks for playing!")
                break



play_game()
