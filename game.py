import board
import pygame


pygame.init()

width = 700
height = 650

screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Fourmind")

blue =(30,100,200)
white = (255,255,255)
red = (255, 0, 0)
yellow = (255, 220, 0)

turn = "x"

running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.MOUSEBUTTONDOWN:
           mouse_x, mouse_y = pygame.mouse.get_pos()

        if 50 <= mouse_x <= 645:
                 col = (mouse_x - 50) // 85
 
        if board.drop_piece(col, turn):
            if turn == "x":
                turn = "o"
            else:
                turn = "x"

    screen.fill(white)
    pygame.draw.rect(screen,blue,(50,100,600,510))

    for row in range(6):
        for col in range(7):
            x=50 + col * 85 + 42
            y = 50 + row * 85 + 42

            piece = board.board[row][col]

        if piece == "x":
            color = red
        elif piece == "o":
           color = yellow
        else:
           color = white

    pygame.draw.circle(screen, color, (x, y), 32)
    pygame.display.update()
pygame.quit()

