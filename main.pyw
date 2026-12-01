import pygame as pg
import tkinter as tk 
from tkinter import filedialog as fd
import os 

black = (0, 0, 0)
white = (255, 255, 255)
grey = (53, 60, 77)


class Screen: 
    def __init__(self, type):
        self.type = type 






class NyahOS:
    def __init__(self):
        pg.init()
        self.width, self.height = 1300, 800
        self.win = pg.display.set_mode((self.width, self.height)) #School standard 
        self.running = True 
        with open("config.paw", "r") as f: 
            bg = pg.image.load(f.read())
            f.close()
        self.backdrop = pg.transform.scale(bg, (self.width, self.height - 75))
        self.taskbar = pg.surface.Surface(size=(self.width, 75), masks=grey)
        self.fe = pg.transform.scale(pg.image.load("fe.png"), (50, 50))
        self.power = pg.transform.scale((pg.image.load("power.png")), (50, 50))

        self.run()

    def save_bg(self, bg:str):
        self.backdrop = pg.transform.scale(pg.image.load(bg), (self.width, self.height))
        with open("config.paw", "w") as f: 
            f.write(bg)
            f.close()
        
        

    def run(self):
        while self.running:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    self.running = False 
                    pg.quit()
                if event.type == pg.MOUSEBUTTONDOWN:
                    if event.button == 3:
                        self.save_bg(bg = fd.askopenfilename())  
                    if event.button == 1:
                        if self.fes.collidepoint(pg.mouse.get_pos()):
                            print("File Explorer")
                        if self.pows.collidepoint(pg.mouse.get_pos()):
                            self.running = False
                            pg.quit()   
                            os.abort()           
                    
            self.win.fill(black)
            self.win.blit(self.backdrop, (0, 0))
            self.win.blit(self.taskbar, (0, 725))
            self.fes = self.win.blit(self.fe, (650, 732))
            self.pows = self.win.blit(self.power, (10, 732))
            pg.display.flip() 

if __name__ == "__main__":
    nyah = NyahOS()