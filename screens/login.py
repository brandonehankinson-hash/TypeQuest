from ui.text_input import TextInput

import pygame
from config import PASSWORD_MAX_LENGTH, USERNAME_MAX_LENGTH,COLORS
from core.screen import Screen
from ui.button import Button

class LoginScreen(Screen):
    def __init__(self, game):
        super().__init__(game)
        self.nameBox = TextInput(game, (440, 250, 400, 64), "Username", USERNAME_MAX_LENGTH)
        self.passBox = TextInput(game, (440, 340, 400, 64), "Password", PASSWORD_MAX_LENGTH, True)
        self.testButton = Button(game, "Test", (640, 480), (256, 72), self.sayHello)

    
    def handleEvents(self, event):
        self.nameBox.handleEvents(event)
        self.passBox.handleEvents(event)
        self.testButton.handleEvents(event)

    def update(self, dt):
        self.nameBox.update(dt)
        self.passBox.update(dt)

    def draw(self, surface):
        font = self.game.assets.getFont(36)
        text = font.render("Login Screen", True, COLORS["WHITE"])
        surface.blit(text, (50, 50))
        self.nameBox.draw(surface)
        self.passBox.draw(surface)
        self.testButton.draw(surface)

    def sayHello(self):
        print("clicked")
        