from colours import Colours
import pygame as pg
from Position import *

class Block:
    def __init__(self,id):
        self.id = id
        self.cell ={}
        self.cell_size = 30
        self.row_offset = 0
        self.col_offset = 0
        self.rotation_state = 0
        self.colours = Colours.get_cell_colours()
        
    def move(self,rows,columns):
        self.row_offset +=rows
        self.col_offset += columns
    
    def get_cell_positions(self):
        tiles = self.cells[self.rotation_state]
        moved_tiles = []
        for position in tiles:
            position = Position(position.row+self.row_offset,position.column+self.col_offset)
            moved_tiles.append(position)
            return moved_tiles
            
        
    def draw(self,screen):
        tiles =self.get_cell_positions()
        for tile in tiles:
            tile_rect= pg.Rect(tile.column*self.cell_size+1,tile.row*self.cell_size+1,self.cell_size-1,self.cell_size-1) 
            pg.draw.rect(screen,self.colours[self.id],tile_rect)
