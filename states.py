from enum import Enum


class State(Enum):
    MENU = 0
    BESTIARY = 1
    LEVEL_CHOICE = 2
    CONTINUE = 3
    FIRST_LEVEL = 4
    SETTINGS = 5
    LEGENDS = 6
    MONSTERS = 7
    ARMAMENT = 8
    MIDGARD = 9
    QUIT = 10
    START = 11


class GameState:
    def __init__(self):
        self.state = State.MENU

    def change(self, state):
        self.state = state

    def check(self, state):
        if self.state == state:
            return True
        else:
            return False
