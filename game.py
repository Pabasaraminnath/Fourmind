
import board
import pygame  # pyright: ignore[reportMissingImports]
import bot

pygame.init()

width = 700
height = 650

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Fourmind")

blue = (30,100,200)
white = (255,255,255)
red = (255, 0, 0)
yellow = (255, 220, 0)
font = pygame.font.SysFont(None, 50)
smallFont=pygame.font.SysFont(None,35)

turn = "x"
game_over = False
winner = ""

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
            mouse_x, mouse_y = pygame.mouse.get_pos()

            if 150 <= mouse_x <= 370 and 575 <= mouse_y <= 625:
                board.reset_board()
                turn ="x"
                game_over = False
                winner =""

            elif 390 <= mouse_x <= 610 and 575 <= mouse_y <= 625:
                running = False

            else:
                if 50<= mouse_x <= 645:
                    col = (mouse_x - 50) // 85
                if not game_over:
                    if board.drop_piece(col,turn):
                        if board.check_win(turn):
                            game_over=True
                            winner = turn

                        elif board.check_draw():
                            game_over =True
                            winner = "draw"

                        else:
                            if turn == "x":
                                turn = "o"
                            else:
                                turn ="x"


    screen.fill(white)
    pygame.draw.rect(screen,blue,(50,50,600,510))

    for row in range(6):
        for col in range(7):
            x = 50 + col * 85 + 42
            y = 50 + row * 85 + 42

            piece = board.board[row][col]

            if piece == "x":
                color = red
            elif piece == "o":
                color = yellow
            else:
                color = white

            pygame.draw.circle(screen, color, (x, y), 32)
    if game_over:
      if winner == "draw":
         message = "It's a Draw!"
      elif winner == "x":
        message = "Red Wins!"
      else:
        message = "Yellow Wins!"

      text = font.render(message, True, (0, 0, 0))
      screen.blit(text, (220, 10))

      pygame.draw.rect(screen,blue,(150,575,220,50))
      pygame.draw.rect(screen,red,(390,575,150,50))

      playText = smallFont.render("PLAY AGAIN",True,white)
      quitText = smallFont.render("QUIT",True,white)

      screen.blit(playText,(165,590))
      screen.blit(quitText,(440,590))
    pygame.display.update()

pygame.quit()
