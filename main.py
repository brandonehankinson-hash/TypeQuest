from screens.loading import LoadingScreen
from screens.login import LoginScreen
from core.game import Game
from screens.main_menu import MainMenuScreen 

SCREENS = {
    "login": LoginScreen,
    "loading": LoadingScreen,
    "mainMenu": MainMenuScreen
}

def main():
    game = Game(SCREENS)
    game.run("login")

if __name__ == "__main__": main()