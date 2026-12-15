import board
import bot

print("WELCOME TO FOURMIND")
print("1. PLAYER VS PLAYER")
print("2. PLAYER VS BOT")

mode = input("CHOOSE MODE : ")
while mode != "1" and mode != "2":
    print("INVALID MODE")
    mode = input("CHOOSE MODE : ")

while True:
    current_player = "x"

    while True:
        board.print_board()
        if mode == "2" and current_player == "o":
            print("FOURMIND IS THINKING....")
            column= bot.get_move("o")
        else:
            print("Player", current_player,)
            try:
                column= int(input("Choose a column (1-7):")) - 1
            except ValueError:
                print("PLEASE ENTER A NUMBER")
                continue

        if column < 0 or column > 6:
            print("INVALID COLUMN!")
            continue

        if board.drop_piece(column, current_player):
            if board.check_win(current_player):
                board.print_board()
                print("PLAYER", current_player, "WINS")
                break

            if board.check_draw():
                board.print_board()
                print("ITS A DRAW")
                break

            if current_player == "x":
                current_player ="o"
            else:
                current_player = "x"

        else:
            print("Column is full")

    answer =input("PLAY AGAIN? (y/n):").lower()

    if answer != "y":
        print("THANKS FOR PLAYING FOURMIND!")
        break

    board.reset_board()