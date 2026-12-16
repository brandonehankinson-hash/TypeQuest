
from config import COLORS, BUTTON_COOLDOWN_MS, BUTTON_FONT_SIZE


import pygame



class Button:

    def __init__(self, game, text, centre, size, onClick):
        self.game = game
        self.text = text
        self.onClick = onClick

        self.rect = pygame.Rect(0, 0, size[0], size[1])
        self.rect.center = centre

        self.isHovered = False
        self.isPressed = False
        self.enabled = True
        self.lastClickTime = 0

        self.normalImage = pygame.transform.scale(
            game.assets.getImage("images/ui/button.png"), size
        )
        self.hoverImage = pygame.transform.scale(
            game.assets.getImage("images/ui/button_hover.png"), size
        )
        self.pressedImage = pygame.transform.scale(
            game.assets.getImage("images/ui/button_pressed.png"), size
        )
        self.disabledImage = pygame.transform.scale(
            game.assets.getImage("images/ui/button_disabled.png"), size
        )

    def handleEvents(self, event):
        if not self.enabled:
            self.isPressed = False
            return

        if event.type == pygame.MOUSEMOTION:
            self.isHovered = self.rect.collidepoint(event.pos)

        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            self.isPressed = self.rect.collidepoint(event.pos)

        if event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            if self.isPressed and self.rect.collidepoint(event.pos):
                self.click()

            self.isPressed = False

    def click(self):
        now = pygame.time.get_ticks()

        if now - self.lastClickTime < BUTTON_COOLDOWN_MS:
            return

        self.lastClickTime = now
        self.onClick()

    def draw(self, surface):
        if not self.enabled:
            image = self.disabledImage
        elif self.isPressed:
            image = self.pressedImage
        elif self.isHovered:
            image = self.hoverImage
        else:
            image = self.normalImage

        surface.blit(image, self.rect)

        font = self.game.assets.getFont(BUTTON_FONT_SIZE)
        label = font.render(self.text, True, COLORS["WHITE"])

        labelRect = label.get_rect(center=self.rect.center)
        surface.blit(label, labelRect)
