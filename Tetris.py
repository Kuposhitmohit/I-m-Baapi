#!/usr/bin/env python3
#
#  Tetris.py
#  
#  Copyright 2025 Unknown <KuposhitMohit>
#  
#  This program is free software; you can redistribute it and/or modify
#  it under the terms of the GNU General Public License as published by
#  the Free Software Foundation; either version 2 of the License, or
#  (at your option) any later version.
#  
#  This program is distributed in the hope that it will be useful,
#  but WITHOUT ANY WARRANTY; without even the implied warranty of
#  MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#  GNU General Public License for more details.
#  
#  You should have received a copy of the GNU General Public License
#  along with this program; if not, write to the Free Software
#  Foundation, Inc., 51 Franklin Street, Fifth Floor, Boston,
#  MA 02110-1301, USA.
#  
#  


import sys
import pygame as pg
from grid import Grid
from Blocks_Tile import *

pg.init()

screen_width =300
screen_height = 600
Dark_Blue =(44,44,127)
clock = pg.time.Clock()
screen = pg.display.set_mode((screen_width,screen_height))
game_grid = Grid()

block = SBlock()
block.move(3,4)
game_grid.print_grid()

running = True
while running:
    for event in pg.event.get():      
        if event.type == pg.QUIT:
            running = False
            pg.quit()
            sys.exit()
    screen.fill(Dark_Blue)
    game_grid.draw(screen)
    block.draw(screen)
    pg.display.update()
    clock.tick(60)
