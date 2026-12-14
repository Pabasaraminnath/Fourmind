board = []
for row in range(6):
    board.append(['.'] * 7)

def print_board():
    for row in board:
        print(' '.join(row))
    print("1 2 3 4 5 6 7")

def drop_piece(column,piece):
    for row in range(5,-1,-1):
        if board[row][column] == ".":
            board[row][column]= piece
            return True
        return False