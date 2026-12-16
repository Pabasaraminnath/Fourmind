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

   best_col = None
   best_score=-1

   for col in cols:
      if safe_move(col,piece):
         score = score_move(col,piece)

         if score> best_score:
            best_score = score
            best_col = col
   if best_col !=None:
      return best_col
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

def score_move(col,piece):
   score=0
   placed_row =None

   for r in range(5,-1,-1):
      if board.board[r][col]==".":
         row = r
         break
   if row is None:
      return -1

   board.board[row][col]=piece

   for row in range(6):
      for start in range(4):
         count=0
         blocked=False

         for i in range(4):
            cell=board.board[row][start+i]

            if cell==piece:
               count+=1
            elif cell!=".":
               blocked=True

         if not blocked:
            if count==2:
               score+=2
            elif count==3:
               score+=5

   for row in range(3):
      count=0
      blocked=False

      for i in range(4):
         cell=board.board[row+i][col]

         if cell==piece:
            count+=1
         elif cell!=".":
            blocked=True

      if not blocked:
         if count==2:
            score+=2
         elif count==3:
            score+=5

   for row in range (3):
      for col in range(4):
         count= 0
         blocked =False

         for i in range(4):
            cell=board.board[row+i][col+i]

            if cell == piece:
               count+=1
            elif cell !=".":
               blocked=True

      if not blocked:
         if count == 2:
          score +=2
      elif count == 3:
         score += 5

   for row in range (3,6):
      for col in range(4):
         count = 0
         blocked= False

         for i in range(4):
            cell=board.board[row-i][col+i]

            if cell == piece:
               count+=1
            elif cell!=".":
               blocked =True

         if not blocked:
            if count==2:
               score+=2
            elif count == 3:
                score +=5
      
      board.board[row][col]="."
   return score

         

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