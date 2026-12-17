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

        if col ==3:
           score +=3
        elif col ==2 or col ==4:
           score+=2
        elif col ==1 or col ==5:
           score +=1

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
   placed_row = None

   for r in range(5,-1,-1):
      if board.board[r][col]==".":
         placed_row = r
         break

   if placed_row is None:
      return -1

   board.board[placed_row][col]=piece

   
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
      for c in range(7):
         count=0
         blocked=False

         for i in range(4):
            cell=board.board[row+i][c]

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
      for c in range(4):
         count=0
         blocked=False

         for i in range(4):
            cell=board.board[row+i][c+i]

            if cell==piece:
               count+=1
            elif cell!=".":
               blocked=True

         if not blocked:
            if count==2:
               score+=2
            elif count==3:
               score+=5

   
   for row in range(3,6):
      for c in range(4):
         count=0
         blocked=False

         for i in range(4):
            cell=board.board[row-i][c+i]

            if cell==piece:
               count+=1
            elif cell!=".":
               blocked=True

         if not blocked:
            if count==2:
               score+=2
            elif count==3:
               score+=5

   
   board.board[placed_row][col]="."

   return score

def evaluvate(piece):
   if piece == "o":
      other = "x"
   else:
      other = "o"

   score = 0

   for row in range(6):
      for col in range(4):
         cells = []
         for i in range(4):
            cells.append(board.board[row][col+i])

         if other not in cells:
            count = cells.count(piece)
            if count == 3:
               score += 50
            else:
               score += count * count

         if piece not in cells:
            count = cells.count(other)
            if count == 3:
                score -= 60
            else:
                score -= count * count

   for row in range(3):
      for col in range(7):
         cells = []
         for i in range(4):
            cells.append(board.board[row+i][col])

         if other not in cells:
            count = cells.count(piece)

            if count ==3:
               score += 50
            else:
                score += count * count

         if piece not in cells:
            count = cells.count(other)
            if count == 3:
               score -= 60
            else:
               score -= count * count
          

   for row in range(3):
      for col in range(4):
         cells = []
         for i in range(4):
            cells.append(board.board[row+i][col+i])

         if other not in cells:
            count = cells.count(piece)

            if count ==3:
               score += 50
            else:
                score += count * count

         if piece not in cells:
            count = cells.count(other)
            if count == 3:
                 score -= 60
            else:
                  score -= count * count

   for row in range(3,6):
      for col in range(4):
         cells = []
         for i in range(4):
            cells.append(board.board[row-i][col+i])

         if other not in cells:
            count = cells.count(piece)
            if count == 3:
               score += 50
            else:
                score += count * count

         if piece not in cells:
            count = cells.count(other)
            if count == 3:
                 score -= 60
            else:
                score -= count * count

   return score

def minimax(depth,piece,ai,alpha,beta):
   if piece == "o":
      other = "x"
   else:
      other = "o"

   if board.check_win(ai):
      return 10000 + depth

   if board.check_win(other):
      return -10000 - depth

   if depth == 0 or board.check_draw():
      return evaluvate(ai)

   cols = []
   for col in [3,2,4,1,5,0,6]:
      if board.board[0][col] == ".":
         cols.append(col)

   if piece == ai:
      best_score = -100000

      for col in cols:
         for row in range(5,-1,-1):
            if board.board[row][col] == ".":
               board.board[row][col] = piece
               score = minimax(depth-1,other,ai,alpha,beta)
               board.board[row][col] = "."
               break

         if score > best_score:
            best_score = score

         if best_score > alpha:
            alpha = best_score

         if beta <= alpha:
            break

   else:
      best_score = 100000

      for col in cols:
         for row in range(5,-1,-1):
            if board.board[row][col] == ".":
               board.board[row][col] = piece
               score = minimax(depth-1,other,ai,alpha,beta)
               board.board[row][col] = "."
               break

         if score < best_score:
            best_score = score

         if best_score < beta:
            beta = best_score
         if beta <= alpha:
            break

   return best_score

def minimax_move(piece,depth):
   if piece == "o":
      other ="x"
   else:
      other = "o"

   best_col = None
   best_score = -100000

   for col in range(7):
      if board.board[0][col] == ".":
         for row in range(5,-1,-1):
            if board.board[row][col] == ".":
               board.board[row][col] = piece

               score = minimax(depth -1,other,piece,-100000,100000)
               board.board[row][col]="."
               break
         if score > best_score:
            best_score =score
            best_col = col

   return best_col
def opponent_move(piece):
   score = 0

   for col in range (7):
      if board.board[0][col]==".":
         for row in range(5,-1,-1):
            if board.board[row][col]==".":
               board.board[row][col]=piece

               if board.check_win(piece):
                  score = 100

               board.board[row][col]="."
               break
   return score

def lookahead(col,piece):
   row = None

   for r in range(5,-1,-1):
      if board.board[r][col]==".":
         row = r
         break
      if row is None:
         return 100
      board.board[row][col]= piece

      if piece=="o":
         other="x"
      else:
         other="o"

      score = opponent_move(other)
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
   return minimax_move(piece,4)

