
import pygame
from pygame import surface

from config import (
    COLORS,
    CARET_BLINK_SECONDS,
    INPUT_PADDING,
    INPUT_FONT_SIZE,
    INPUT_BORDER_WIDTH
)


class TextInput:

    def __init__(self, game, rect, placeholder, maxLength, isPassword=False):
        self.game = game
        self.rect = pygame.Rect(rect)
        self.placeholder = placeholder
        self.maxLength = maxLength
        self.isPassword = isPassword

        self.text = ""
        self.isFocused = False

        self.caretTimer = 0
        self.caretVisible = True

    def drawFrame(self, surface, rect, colour):
        W = INPUT_BORDER_WIDTH
        pygame.draw.rect(surface, COLORS["INPUT_FILL"], rect.inflate(-2 * W, -2 * W))
        pygame.draw.rect(surface, colour, (rect.x + W, rect.y, rect.width - 2 * W, W))
        pygame.draw.rect(surface, colour, (rect.x + W, rect.bottom - W, rect.width - 2 * W, W))
        pygame.draw.rect(surface, colour, (rect.x, rect.y + W, W, rect.height - 2 * W))
        pygame.draw.rect(surface, colour, (rect.right - W, rect.y + W, W, rect.height - 2 * W))


    def handleEvents(self, event):

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.isFocused = self.rect.collidepoint(event.pos)

        if not self.isFocused:
            return

        if event.type == pygame.TEXTINPUT:
            if len(self.text) + len(event.text) <= self.maxLength:
                self.text += event.text

        if event.type == pygame.KEYDOWN:
            if event.key == pygame.K_BACKSPACE:
                self.text = self.text[:-1]

    def update(self, dt):

        if self.isFocused:
            self.caretTimer += dt

            if self.caretTimer >= CARET_BLINK_SECONDS:
                self.caretTimer = 0
                self.caretVisible = not self.caretVisible
        else:
            self.caretVisible = False

    def draw(self, surface):

        self.drawFrame(surface, self.rect.move(INPUT_BORDER_WIDTH, INPUT_BORDER_WIDTH),
            COLORS["INPUT_SHADOW"])

        if self.isFocused:
            borderColour = COLORS["GOLD"]
        else:
            borderColour = COLORS["INPUT_BORDER"]

        self.drawFrame(surface, self.rect, borderColour)
        

        font = self.game.assets.getFont(INPUT_FONT_SIZE)

        if not self.text:
            displayText = self.placeholder
            colour = COLORS["LIGHT_GREY"]
        elif self.isPassword:
            displayText = "*" * len(self.text)
            colour = COLORS["WHITE"]
        else:
            displayText = self.text
            colour = COLORS["WHITE"]

        label = font.render(displayText, True, colour)

        textRect = label.get_rect(
            midleft=(self.rect.x + INPUT_PADDING, self.rect.centery)
        )

        surface.blit(label, textRect)

        if self.isFocused and self.caretVisible:
            if self.text:
                caretX = textRect.right + 2
            else:
                caretX = self.rect.x + INPUT_PADDING

            pygame.draw.line(
                surface,
                COLORS["WHITE"],
                (caretX, textRect.top),
                (caretX, textRect.bottom),
                2
            )

    def getText(self):
        return self.text

    def clear(self):
        self.text = ""
