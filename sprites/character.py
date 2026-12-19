FRAME_SIZE = 28
FRAME_INDEX = {"idle": [0, 1], "run": [2, 3, 4, 5], "attack": [6, 7, 8], "hurt": [9]}
FRAME_TIME = {"idle": 0.45, "run": 0.1, "attack": 0.08, "hurt": 0.35}

class Character:
    def __init__(self, game, skin, position, scale):
        self.frames = game.assets.getFrames(
            "images/characters/" + skin + ".png",
            FRAME_SIZE, FRAME_SIZE, scale
        )

        self.position = position
        self.animation = "idle"
        self.frameNumber = 0
        self.timer = 0
        self.loop = True

    def play(self, animation, loop):
        self.animation = animation
        self.loop = loop
        self.frameNumber = 0
        self.timer = 0

    def update(self, dt):
        self.timer += dt

        if self.timer >= FRAME_TIME[self.animation]:
            self.timer = 0
            self.frameNumber += 1

            if self.frameNumber >= len(FRAME_INDEX[self.animation]):
                if self.loop:
                    self.frameNumber = 0
                else:
                    self.play("idle", True)

    def currentFrame(self):
        index = FRAME_INDEX[self.animation][self.frameNumber]
        return self.frames[index % len(self.frames)]

    def draw(self, surface):
        frame = self.currentFrame()
        rect = frame.get_rect(midbottom=self.position)
        surface.blit(frame, rect)