from core.assets import Assets #added after creating assets.py
import pygame
from config import COLORS, DATABASE_PATH, FPS, SCREEN_HEIGHT, SCREEN_WIDTH, TITLE, FULLSCREEN
from database.database import Database
from database.seed import seedDemoData



class Game:
    def __init__(self, screenClasses):
        pygame.init()
        flags = pygame.SCALED
        if FULLSCREEN:
            flags |= pygame.FULLSCREEN
        pygame.display.set_caption(TITLE)

        self.database = Database(DATABASE_PATH)
        seedDemoData(self.database)
        self.window = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT),flags)
        self.clock = pygame.time.Clock()
        self.running = True
        self.screenClasses = screenClasses
        self.currentScreen = None
        self.overlay = None
        self.currentUser = None
        self.assets = Assets()  # Initialized the Assets class
    
    def changeScreen(self, name):
        self.currentScreen = self.screenClasses[name](self)
        self.overlay = None

    def openOverlay(self, overlay):
        self.overlay = overlay
        

    def closeOverlay(self):
        self.overlay = None

    def handleEvents(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.quit()
            elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE:
                self.quit()
            elif self.overlay:
                self.overlay.handleEvents(event)
            elif self.currentScreen:
                self.currentScreen.handleEvents(event)          
                

    def update(self, dt):
        if self.overlay:
            self.overlay.update(dt)
        elif self.currentScreen:
            self.currentScreen.update(dt)


    def draw(self):
        self.window.fill(COLORS["BACKGROUND"])
        if self.currentScreen:
            self.currentScreen.draw(self.window)
        if self.overlay:
            self.overlay.draw(self.window)
        pygame.display.flip()

    def run(self,firstScreenName):
        self.changeScreen(firstScreenName)
        while self.running:
            dt = self.clock.tick(FPS)/1000
            self.handleEvents()
            self.update(dt)
            self.draw()
        self.database.close()
        pygame.quit()

    def quit(self):
        self.running = False
