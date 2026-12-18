import board
import bot

print("WELCOME TO FOURMIND")
print("1. PLAYER VS PLAYER")
print("2. PLAYER VS BOT")

mode = input("CHOOSE MODE : ")
while mode != "1" and mode != "2":
    print("INVALID MODE")
    mode = input("CHOOSE MODE : ")

if mode =="2":
    print("1. EASY")
    print("2. MEDIUM")
    print("3. HARD")
    level = input("CHOOSE LEVEL: ")

    while level != "1" and level !="2" and level != "3":
        print("INVALID LEVEL")
        level=input("CHOOSE LEVEL: ")
        if level == "1":
            print("DIFFICULTY: EASY")
        elif level == "2":
             print("DIFFICULTY: MEDIUM")
        else:
             print("DIFFICULTY: HARD")
while True:
    current_player = "x"

    while True:
        board.print_board()
        if mode =="2" and current_player == "o":
            print("FOURMIND IS THINKING....")
            if level =="1":
                column = bot.easy_move()
            elif level == "2":
                column = bot.get_move("o")
            else:
                column= bot.hard_move("o")
                        
        else:
            print("Player", current_player,)
            try:
                column= int(input("Choose a column (1-7):")) - 1
            except ValueError:
                print("PLEASE ENTER A NUMBER")
                continue
        if column == None:
            print("ITS A DRAW")
            break
        
        if column < 0 or column > 6:
            print("INVALID COLUMN!")
            continue

        if board.drop_piece(column, current_player):
            if board.check_win(current_player):
                board.print_board()

                if current_player == "o" and mode =="2":
                    print("FOURMIND WINS")
                else:
                    print("PLAYER",current_player,"WINS")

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