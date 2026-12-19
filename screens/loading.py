import pygame
from config import COLORS, PIXEL_SCALE, SCREEN_WIDTH
from core.screen import Screen
from sprites.character import Character
LOADING_FONT_SIZE = 28 

BAR_RECT = pygame.Rect(240, 560, 800, 28)
LOADS_PER_FRAME = 3
MINIMUM_SECONDS = 1.5      
TITLE_Y = 250

class LoadingScreen(Screen):
    def __init__(self, game):
        super().__init__(game)

        self.toLoad = [
            "images/ui/button.png",
            "images/ui/button_hover.png",
            "images/ui/button_pressed.png",
            "images/ui/button_disabled.png",
            "images/ui/title.png",
            "images/ui/panel.png",
            "images/icons/coin.png",
            "images/backgrounds/castle/layer0.png",
            "images/backgrounds/castle/layer1.png",
            "images/backgrounds/castle/layer2.png",
            "images/backgrounds/castle/layer3.png",
            "sounds/tick.wav",
            "sounds/menu_close.wav"
        ]

        self.total = len(self.toLoad)
        self.loaded = 0
        self.elapsed = 0

        self.runner = Character(game, "knight", (BAR_RECT.x, BAR_RECT.y), PIXEL_SCALE)
        self.runner.play("run", True)

        self.title = game.assets.getImage("images/ui/title.png")

    def getProgress(self):
        return min(
            self.loaded / self.total,
            self.elapsed / MINIMUM_SECONDS
        )

    def update(self, dt):
        self.elapsed += dt

        for i in range(LOADS_PER_FRAME):
            if self.loaded < self.total:
                path = self.toLoad[self.loaded]

                if path.startswith("sounds/"):
                    self.game.assets.getSound(path)
                else:
                    self.game.assets.getImage(path)

                self.loaded += 1

        progress = self.getProgress()

        self.runner.position = (
            BAR_RECT.x + int(BAR_RECT.width * progress),
            BAR_RECT.y
        )

        self.runner.update(dt)

        if progress >= 1:
            self.game.changeScreen("mainMenu")

    def draw(self, surface):
        progress = self.getProgress()

        titleRect = self.title.get_rect(center=(SCREEN_WIDTH // 2, TITLE_Y))
        surface.blit(self.title, titleRect)

        pygame.draw.rect(surface, COLORS["INPUT_FILL"], BAR_RECT)

        fillRect = BAR_RECT.copy()
        fillRect.width = int(BAR_RECT.width * progress)

        pygame.draw.rect(surface, COLORS["INPUT_BORDER"], fillRect)

        percentage = int(progress * 100)
        font = self.game.assets.getFont(LOADING_FONT_SIZE)
        text = font.render(
            "Loading... " + str(percentage) + "%",
            True,
            COLORS["WHITE"]
        )

        textRect = text.get_rect(
            center=(BAR_RECT.centerx, BAR_RECT.bottom + 30)
        )
        surface.blit(text, textRect)

        self.runner.draw(surface)