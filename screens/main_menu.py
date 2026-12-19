
from config import COLORS, SCREEN_WIDTH

from core.screen import Screen
TITLE_Y = 200
WELCOME_Y = 360
WELCOME_FONT_SIZE = 40

class MainMenuScreen(Screen):
    def __init__(self, game):
        super().__init__(game)

        self.titleImage = game.assets.getImage("images/ui/title.png")

        font = self.game.assets.getFont(WELCOME_FONT_SIZE)
        self.welcomeText = font.render("Welcome, " + self.game.currentUser["FirstName"], True, COLORS["WHITE"])

    def draw(self, surface):
        titleRect = self.titleImage.get_rect(center=(SCREEN_WIDTH // 2, TITLE_Y))
        surface.blit(self.titleImage, titleRect)
        surface.blit(self.welcomeText, self.welcomeText.get_rect(center=(SCREEN_WIDTH // 2, WELCOME_Y)))