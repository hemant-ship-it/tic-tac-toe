import sys 
import pygame
from constants import *
import numpy as np

# PYGAME SETUP
pygame.init()
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Tic Tac Toe")
screen.fill(BG_COLOR)


class Board:
    def __init__(self):
        self.squares = np.zeros((ROWS, COLS))
        
    def mark_sqr(self,row,col,player):
        self.squares[row][col] = player
    
    def empty_sqr(self,row,col):
        return self.squares[row][col] == 0
            
 

class Game:
    def __init__(self):
        self.board = Board()
        self.player = 1 # 1 - X  # 2 - O
        self.show_lines()

    def show_lines(self):
        #vertical
        pygame.draw.line(screen, LINE_COLOR, (SQUARE_SIZE, 0), (SQUARE_SIZE, HEIGHT), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (WIDTH-SQUARE_SIZE, 0), (WIDTH-SQUARE_SIZE, HEIGHT), LINE_WIDTH)
        #horizontal
        pygame.draw.line(screen, LINE_COLOR, (0, SQUARE_SIZE), (WIDTH, SQUARE_SIZE), LINE_WIDTH)
        pygame.draw.line(screen, LINE_COLOR, (0, HEIGHT-SQUARE_SIZE), (WIDTH, HEIGHT-SQUARE_SIZE), LINE_WIDTH)

    def draw_figures(self,row,col):
        if self.player == 1:
            # draw_X
            start_desc = (col * SQUARE_SIZE + OFFSET, row * SQUARE_SIZE + OFFSET)
            end_desc = (col * SQUARE_SIZE + SQUARE_SIZE- OFFSET, row * SQUARE_SIZE + SQUARE_SIZE- OFFSET)
            pygame.draw.line(screen,CROSS_COLOR,start_desc,end_desc,CROSS_WIDTH)

            start_asc = (col * SQUARE_SIZE + OFFSET, row * SQUARE_SIZE + SQUARE_SIZE- OFFSET)
            end_asc = (col * SQUARE_SIZE + SQUARE_SIZE- OFFSET, row * SQUARE_SIZE + OFFSET)
            pygame.draw.line(screen,CROSS_COLOR,start_asc,end_asc,CROSS_WIDTH)


        elif self.player == 2:
            #draw O
            center = (col * SQUARE_SIZE + SQUARE_SIZE//2, row * SQUARE_SIZE + SQUARE_SIZE//2)
            pygame.draw.circle(screen, CIRC_COLOR, center , RADIUS, CIRC_WIDTH)

    def next_turn(self):
        self.player = self.player % 2 + 1
    
    


def main():
    game = Game()
    board = game.board

    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                pos = event.pos
                col = pos[0] // SQUARE_SIZE
                row = pos[1] // SQUARE_SIZE
                
                if board.empty_sqr(row,col):
                    board.mark_sqr(row,col,game.player)
                    game.draw_figures(row,col)
                    game.next_turn()


        pygame.display.update()

main()

