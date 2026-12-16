board = []
for row in range(6):
    board.append(['.'] * 7)

def print_board():
    for row in board:
        print(' '.join(row))
    print("1 2 3 4 5 6 7")

def drop_piece(column, piece):
    if not isinstance(column, int) or not 0 <= column < 7:
        return False

    for row in range(5, -1, -1):
        if board[row][column] == ".":
            board[row][column] = piece
            return True

    return False

def check_win(piece):
    for row in range(6):
        for col in range(4):
            if(board[row][col]== piece and
               board[row][col +1]== piece and
               board[row][col + 2]== piece and
               board[row][col + 3] == piece):
               return True
    for row in range(3):
        for col in range(7):
            if(board[row][col]==piece and
               board[row +1][col] ==piece and
               board[row + 2][col] == piece and
               board[row +3][col]== piece):
                return True 

    for row in range(3,6):
        for col in range (4):
            if(board[row][col]== piece and
               board[row -1][col +1]==piece and
               board[row - 2][col + 2] == piece and
               board[row -3][col +3] == piece):
               return True
            
    for row in range(3):
         for col in range(4):
           if(board[row][col]== piece and
              board[row +1][col +1] == piece and
              board[row +2][col +2]== piece and
              board[row + 3][col +3]== piece):
                return True
    return False

def check_draw():
        for col in range(7):
            if board[0][col]==".":
                return False
            
        return True
def reset_board():
    for row in range(6):
        for col in range(7):
            board[row][col] = "."