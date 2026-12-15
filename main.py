from screens.login import LoginScreen
from core.game import Game 

SCREENS = {
    "login": LoginScreen,
}

def main():
    game = Game(SCREENS)
    game.run("login")

if __name__ == "__main__": main()