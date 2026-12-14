import board

current_player = "x"
while True:
    board.print_board()
    print("Player", current_player)
    try:
        column = int(input("Choose a column (1-7):")) - 1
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
            input("Press Enter to exit")
            break

        if board.check_draw():
            board.print_board()
            print("ITS A DRAW")
            input("Press Enter to exit")
            break

        if current_player == "x":
            current_player = "o"
        else:
            current_player = "x"
    else:
        print("Column is full")