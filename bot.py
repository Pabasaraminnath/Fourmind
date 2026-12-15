import random
import board

def block_move(piece):
   for col in range(7):
      if board.board[0][col]==".":
         for row in range(5,-1,-1):
            if board.board[row][col]==".":
               board.board[row][col]= piece

               if board.check_win(piece):
                  board.board[row][col]="."
                  return col
               board.board[row][col]="."
               break
   return None

def get_move(piece):
   cols=[]
   for col in range(7):
      if board.board[0][col]==".":
         cols.append(col)

   if len(cols)==0:
      return None
   for col in cols:
      for row in range(5,-1,-1):
         if board.board[row][col]==".":
            board.board[row][col]= piece

            if board.check_win(piece):
               board.board[row][col]="."
               return col
            board.board[row][col]="."
            break
   if piece =="o":
      other ="x"
   else:
      other ="o"
   move = block_move(other)
   if move != None:
      return move
   return random.choice(cols)