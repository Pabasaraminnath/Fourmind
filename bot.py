import random
import board

def easy_move():
   cols=[]
   for col in range(7):
      if board.board[0][col]==".":
         cols.append(col)

   if len(cols)==0:
      return None
   
   return random.choice(cols)

def hard_move(piece):
   cols=[]
   for col in range(7):
      if board.board[0][col]==".":
         cols.append(col)

   if len(cols)== 0:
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
      other = "x"
   else:
      other="o"
   move = block_move(other)

   if move != None:
      return move

   for col in [3,2,4,1,5,0,6]:
      if col in cols and safe_move(col,piece):
         return col
   return random.choice(cols)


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

def safe_move(col,piece):
   if piece =="o":
      other ="x"
   else:
      other="o"

   for row in range(5,-1,-1):
      if board.board[row][col]==".":
         board.board[row][col]=piece
         if block_move(other)!=None:
            board.board[row][col]="."
            return False
         board.board[row][col]="."
         return True
   return False
         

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