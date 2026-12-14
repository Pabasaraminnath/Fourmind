import board

current_player = "x"
while True:
    board.print_board()
    print("Player", current_player)
    column = int(input("Choose a column (1-7):")) - 1

    if column < 0 or column > 6:
        print("INVALID COLUMN!")
        continue

    if board.drop_piece(column, current_player):
        if board.check_win(current_player):
            board.print_board
            print("PLAYER",current_player,"WINS")
            break
        if current_player == "x":
            current_player = "o"
        else:
            current_player = "x"
    else:
        print("Column is full")