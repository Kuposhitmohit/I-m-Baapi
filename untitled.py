#!/usr/bin/env python3
#
#  untitled.py
#  
#  Copyright 2025 Unknown <mohit@mohitarch>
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

pg.init()

screen_width =640
screen_height = 480
Blue =(0,0,255)

screen = pg.display.set_mode((screen_width,screen_height))

running = True
while running:
    for event in pg.event.get():
        #print(event)
        if event.type == pg.QUIT:
            running = False
    screen.fill(Blue)
    pg.display.update()
