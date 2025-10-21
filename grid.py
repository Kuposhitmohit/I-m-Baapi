import pygame as pg
from colours import Colours
class Grid:
    def __init__(self):
       self.num_rows = 20
       self.num_col = 10
       self.cell_size = 30
       self.grid = [[0 for j in range(self.num_col)]for i in range(self.num_rows)] 
       self.colours = Colours.get_cell_colours()
       
    def print_grid(self):
       for row in range(self.num_rows):
           for column in range(self.num_col):
               print(self.grid[row][column], end="")
           print()           
   
    def draw(self,screen):
       for row in range(self.num_rows):
           for column in range(self.num_col):
               cell_value=self.grid[row][column]
               cell_rect= pg.Rect(column*self.cell_size+1, row*self.cell_size+1,self.cell_size-1,self.cell_size-1)
               pg.draw.rect(screen,self.colours[cell_value],cell_rect)
