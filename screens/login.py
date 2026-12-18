

from core import game
from logic.auth import AuthService
from ui.text_input import TextInput

import pygame
from config import PASSWORD_MAX_LENGTH, USERNAME_MAX_LENGTH,COLORS,SCREEN_WIDTH,SCREEN_HEIGHT
from core.screen import Screen
from ui.button import Button

BOX_WIDTH = 440
BOX_HEIGHT = 56
NAME_BOX_Y = 300
PASS_BOX_Y = 390
LOGIN_BUTTON_Y = 500
LOGIN_BUTTON_SIZE = (260, 64)
TITLE_Y = 130
MESSAGE_Y = 570
MESSAGE_FONT_SIZE = 24
BOX_X = SCREEN_WIDTH // 2 - BOX_WIDTH // 2




class LoginScreen(Screen):

    def __init__(self, game):
        super().__init__(game)

        self.auth = AuthService(game.database)

        self.nameBox = TextInput(
            game, (BOX_X, NAME_BOX_Y, BOX_WIDTH, BOX_HEIGHT), "Username", USERNAME_MAX_LENGTH
            )

        self.passBox = TextInput(
            game, (BOX_X, PASS_BOX_Y, BOX_WIDTH, BOX_HEIGHT), "Password", PASSWORD_MAX_LENGTH, True
            )

        self.loginButton = Button(
            game,
            "Log In",
            (SCREEN_WIDTH // 2, LOGIN_BUTTON_Y),
            LOGIN_BUTTON_SIZE,
            self.tryLogin
        )

        self.message = ""
        self.messageColour = COLORS["RED"]

        self.titleImage = game.assets.getImage("images/ui/title.png")

        self.nameBox.isFocused = True

    def tryLogin(self):

        user, message = self.auth.login(
            self.nameBox.getText(),
            self.passBox.getText()
        )

        self.message = message

        if user is None:
            self.messageColour = COLORS["RED"]
            self.passBox.clear()

        else:
            self.game.currentUser = user
            self.messageColour = COLORS["GREEN"]

    def switchFocus(self):

        if self.nameBox.isFocused:
            self.nameBox.isFocused = False
            self.passBox.isFocused = True
        else:
            self.nameBox.isFocused = True
            self.passBox.isFocused = False

    def handleEvents(self, event):

        if event.type == pygame.KEYDOWN:

            if event.key == pygame.K_TAB:
                self.switchFocus()
                return

            if event.key == pygame.K_RETURN or event.key == pygame.K_KP_ENTER:
                self.loginButton.click()
                return

        self.nameBox.handleEvents(event)
        self.passBox.handleEvents(event)
        self.loginButton.handleEvents(event)

    def update(self, dt):

        self.nameBox.update(dt)
        self.passBox.update(dt)

    def draw(self, surface):

        titleRect = self.titleImage.get_rect(
            center=(SCREEN_WIDTH // 2, TITLE_Y)
        )

        surface.blit(self.titleImage, titleRect)

        self.nameBox.draw(surface)
        self.passBox.draw(surface)
        self.loginButton.draw(surface)

        if self.message:
            font = self.game.assets.getFont(MESSAGE_FONT_SIZE)

            messageImage = font.render(
                self.message, True, self.messageColour
            )

            messageRect = messageImage.get_rect(
                center=(SCREEN_WIDTH // 2, MESSAGE_Y)
            )

            surface.blit(messageImage, messageRect)
