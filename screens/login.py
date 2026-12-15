import pygame
from core.screen import Screen

class LoginScreen(Screen):
    def __init__(self, game):
        super().__init__(game)

    def draw(self, surface):
        surface.fill((0, 0, 0))
        font = pygame.font.Font(None, 36)
        text = font.render("Login Screen", True, (255, 255, 255))
        surface.blit(text, (50, 50))
        
        