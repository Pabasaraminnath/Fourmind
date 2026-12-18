import asyncio
import board
import pygame  # pyright: ignore[reportMissingImports]

import bot
mode = "1"
level = "1"
menu = True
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
titleFont = pygame.font.SysFont(None, 80)

turn = "x"
game_over = False
winner = ""

running = True
botTime = 0

menu = True
difficultyMenu = False


async def main():
    global running, botTime, mode, level, menu, difficultyMenu
    global turn, game_over, winner

    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False

            elif event.type == pygame.MOUSEBUTTONDOWN:
                mouse_x, mouse_y = pygame.mouse.get_pos()

                if menu:
                    if 150 <= mouse_x <= 550 and 300 <= mouse_y <= 370:
                        mode = "1"
                        menu = False
                        board.reset_board()
                    elif 150 <= mouse_x <= 550 and 400 <= mouse_y <= 470:
                        mode = "2"
                        menu = False
                        difficultyMenu = True
                        board.reset_board()
                elif difficultyMenu:
                    if 200 <= mouse_x <= 500 and 280 <= mouse_y <= 340:
                        level = "1"
                        difficultyMenu = False
                        turn = "x"
                        game_over = False
                        winner = ""
                        board.reset_board()
                        botTime = 0
                    elif 200 <= mouse_x <= 500 and 370 <= mouse_y <= 430:
                        level = "2"
                        difficultyMenu = False
                        turn = "x"
                        game_over = False
                        winner = ""
                        board.reset_board()
                        botTime = 0
                    elif 200 <= mouse_x <= 500 and 460 <= mouse_y <= 520:
                        level = "3"
                        difficultyMenu = False
                        turn = "x"
                        game_over = False
                        winner = ""
                        board.reset_board()
                        botTime = 0
                else:
                    if 150 <= mouse_x <= 370 and 575 <= mouse_y <= 625:
                        board.reset_board()
                        turn = "x"
                        game_over = False
                        winner = ""
                    elif 390 <= mouse_x <= 610 and 575 <= mouse_y <= 625:
                        menu = True
                        difficultyMenu = False
                        turn = "x"
                        game_over = False
                        winner = ""
                        board.reset_board()
                        botTime = 0
                    elif not game_over and 50 <= mouse_x <= 645:
                        col = (mouse_x - 50) // 85

                        if board.drop_piece(col, turn):
                            if board.check_win(turn):
                                game_over = True
                                winner = turn
                            elif board.check_draw():
                                game_over = True
                                winner = "draw"
                            else:
                                if turn == "x":
                                    turn = "o"
                                else:
                                    turn = "x"

        if menu:
            screen.fill(white)

            title = titleFont.render("FOURMIND", True, blue)
            screen.blit(title, (230, 150))

            pygame.draw.rect(screen, blue, (150, 300, 400, 70))
            pygame.draw.rect(screen, red, (150, 400, 400, 70))

            pvpText = smallFont.render("PLAYER VS PLAYER", True, white)
            botText = smallFont.render("PLAYER VS BOT", True, white)

            screen.blit(pvpText, (220, 320))
            screen.blit(botText, (240, 420))

            pygame.display.update()
            await asyncio.sleep(0)
            continue

        if difficultyMenu:
            screen.fill(white)

            title = titleFont.render("CHOOSE DIFFICULTY", True, blue)
            screen.blit(title, (100, 150))

            pygame.draw.rect(screen, blue, (200, 280, 300, 60))
            pygame.draw.rect(screen, yellow, (200, 370, 300, 60))
            pygame.draw.rect(screen, red, (200, 460, 300, 60))

            easyText = smallFont.render("EASY", True, white)
            mediumText = smallFont.render("MEDIUM", True, white)
            hardText = smallFont.render("HARD", True, white)

            screen.blit(easyText, (310, 295))
            screen.blit(mediumText, (300, 385))
            screen.blit(hardText, (310, 475))

            pygame.display.update()
            await asyncio.sleep(0)
            continue

        if mode == "2" and turn == "o" and not game_over:
            botTime += 1

            if botTime >= 20:
                if level == "1":
                    col = bot.easy_move()
                elif level == "2":
                    col = bot.get_move("o")
                else:
                    col = bot.hard_move("o")

                if col is not None:
                    if board.drop_piece(col, "o"):
                        if board.check_win("o"):
                            game_over = True
                            winner = "o"
                        elif board.check_draw():
                            game_over = True
                            winner = "draw"
                        else:
                            turn = "x"

                botTime = 0

        screen.fill(white)
        pygame.draw.rect(screen, blue, (50, 50, 600, 510))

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
                message = "Yelloow Wins!"

            text = font.render(message, True, (0, 0, 0))
            screen.blit(text, (220, 10))

            pygame.draw.rect(screen, blue, (150, 575, 220, 50))
            pygame.draw.rect(screen, red, (390, 575, 150, 50))

            playText = smallFont.render("PLAY AGAIN", True, white)
            quitText = smallFont.render("QUIT", True, white)

            screen.blit(playText, (165, 590))
            screen.blit(quitText, (440, 590))

        if mode == "2" and turn == "o" and not game_over:
            thinking = smallFont.render("FOURMIND IS THINKING..", True, white)
            screen.blit(thinking, (180, 15))

        pygame.display.update()
        await asyncio.sleep(0)
        continue

asyncio.run(main())
pygame.quit()
