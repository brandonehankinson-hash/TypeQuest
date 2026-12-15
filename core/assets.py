from core.error_log import logError
import pygame
import os
from config import ASSETS_DIR
from config import PLACEHOLDER_SIZE, COLORS, FONT_NAME


class Assets:
    def __init__(self):
        self.images = {}
        self.sounds = {}
        self.fonts = {}

    def getImage(self, path, scale=1):
        key = (path, scale)

        if key not in self.images:
            fullPath = os.path.join(ASSETS_DIR, path)

            try:
                image = pygame.image.load(fullPath).convert_alpha()

                if scale != 1:
                    image = pygame.transform.scale(
                        image,
                        (image.get_width() * scale, image.get_height() * scale)
                    )

            except (pygame.error, FileNotFoundError) as error:
                
                logError("Missing image: " + path)
                image = self.makePlaceholder()

            self.images[key] = image

        return self.images[key]

    def makePlaceholder(self):
        placeholder = pygame.Surface((PLACEHOLDER_SIZE, PLACEHOLDER_SIZE))
        placeholder.fill(COLORS["MAGENTA"])
        return placeholder

    def getFrames(self, path, frameWidth, frameHeight, scale=1):
        sheet = self.getImage(path)

        frames = []

        for i in range(sheet.get_width() // frameWidth):
            x = i * frameWidth

            frame = sheet.subsurface(
                pygame.Rect(x, 0, frameWidth, frameHeight)
            )

            if scale != 1:
                frame = pygame.transform.scale(
                    frame,
                    (frame.get_width() * scale, frame.get_height() * scale)
                )

            frames.append(frame)

        if not frames:
            frames.append(
                pygame.transform.scale(
                    self.makePlaceholder(),
                    (PLACEHOLDER_SIZE * scale, PLACEHOLDER_SIZE * scale)
                )
            )

        return frames

    def getFont(self, size):
        if size not in self.fonts:
            self.fonts[size] = pygame.font.SysFont(FONT_NAME, size)

        return self.fonts[size]

    def getSound(self, path):
        if path not in self.sounds:
            fullPath = os.path.join(ASSETS_DIR, path)

            try:
                sound = pygame.mixer.Sound(fullPath)

            except (pygame.error, FileNotFoundError):
                logError("Missing sound: " + path)
                
                sound = None

            self.sounds[path] = sound

        return self.sounds[path]

    


        