import os

SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
FULLSCREEN = False


PIXEL_SCALE = 4
SALT_BYTES = 16

BUTTON_FONT_SIZE = 32
INPUT_FONT_SIZE = 28
INPUT_PADDING = 20       # gap between the box edge and the text
CARET_BLINK_SECONDS = 0.5
INPUT_BORDER_WIDTH = 4


FPS = 60

TITLE = "Type Quest"

COLORS = {
    "INPUT_SHADOW": (10, 6, 18),
    "BACKGROUND": (34, 22, 56),
    "BLACK": (0, 0, 0),
    "WHITE": (255, 255, 255),
    "RED": (255, 0, 0),
    "GREEN": (0, 255, 0),
    "GOLD": (255, 215, 0),
    "GREY": (128, 128, 128),
    "MAGENTA": (255, 0, 255),
    "DARK_GREY": (64, 64, 64),
    "BLUE": (0, 0, 255),
    "LIGHT_BLUE": (173, 216, 230),
    "DARK_BLUE": (0, 0, 139),
    "YELLOW": (255, 255, 0),
    "ORANGE": (255, 165, 0),
    "PURPLE": (128, 0, 128),
    "PINK": (255, 192, 203),
    "CYAN": (0, 255, 255),
    "MAGENTA": (255, 0, 255),
    "BROWN": (165, 42, 42),
    "LIGHT_GREY": (211, 211, 211),
    "DARK_GREEN": (0, 100, 0),
    "LIGHT_GREEN": (144, 238, 144), 
    "INPUT_FILL": (18, 10, 30),
    "INPUT_BORDER": (150, 110, 220),
    }

# Folders
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
IMAGES_DIR = os.path.join(ASSETS_DIR, "images")
SOUNDS_DIR = os.path.join(ASSETS_DIR, "sounds")
MUSIC_DIR = os.path.join(ASSETS_DIR, "music")
LOGIN_ASSETS_DIR = os.path.join(ASSETS_DIR, "login")
DATA_DIR = os.path.join(BASE_DIR, "data")

# Files
DATABASE_PATH = os.path.join(DATA_DIR, "typequest.db")
ERROR_LOG_PATH = os.path.join(DATA_DIR, "error_log.txt")

MAX_LOGIN_ATTEMPTS = 3
LOCKOUT_SECONDS = 30
BUTTON_COOLDOWN_MS = 300

USERNAME_MIN_LENGTH = 3
USERNAME_MAX_LENGTH = 20

PASSWORD_MIN_LENGTH = 8
PASSWORD_MAX_LENGTH = 20
PLACEHOLDER_SIZE = 16
FONT_NAME = "cambria,palatinolinotype,arial"