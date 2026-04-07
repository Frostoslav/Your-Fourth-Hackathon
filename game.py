from button import *
from effects import *
from parametrs import *
from backgrounds import *
from bestiary import *
from level_choice import *
from sounds import *
from states import *
from monsters import *
from inventory import *
import time
import random


class Game:
    def __init__(self):

        pygame.display.set_caption("Viking")

        self.game_state = GameState()

        self.display_resolution = '1600x900'

        self.music_state = 'on'

        self.note = LevelChoice(self)

        self.settings_time = False

        self.best = False

        self.midgard_f = False
        self.monsters_f = False
        self.legends_f = False
        self.life_f = False
        self.swords_f = False

        self.article_f = False

        self.menu = True

    def start(self):
        pygame.mixer.music.play(-1)
        pygame.mixer.music.set_volume(0.1)
        while True:
            if self.game_state.check(State.MENU):
                pygame.mixer.music.unpause()
                self.show_menu()
            elif self.game_state.check(State.START):
                pygame.mixer.music.pause()
            elif self.game_state.check(State.BESTIARY):
                self.bestiary()
            elif self.game_state.check(State.SETTINGS):
                self.settings()
            elif self.game_state.check(State.LEVEL_CHOICE):
                pygame.mixer.music.pause()
                self.note.start_level_choice()
            elif self.game_state.check(State.MIDGARD):
                self.midgard()
            elif self.game_state.check(State.MONSTERS):
                self.monsters()
            elif self.game_state.check(State.LEGENDS):
                self.legends()
            elif self.game_state.check(State.ARMAMENT):
                self.swords()
            elif self.game_state.check(State.CONTINUE):
                pass
            elif self.game_state.check(State.QUIT):
                break

    def show_menu(self):
        self.menu = True

        while self.menu:

            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    pygame.quit()
                    quit()

            screen.blit(menu_background_1600x900, (0, 0))

            button_new_game = Button(300, 70, (10, 10, 10), (100, 100, 100), False)
            button_continue = Button(300, 70, (10, 10, 10), (100, 100, 100))
            button_settings = Button(300, 70, (10, 10, 10), (100, 100, 100))
            button_bestiary = Button(300, 70, (10, 10, 10), (100, 100, 100))
            button_exit = Button(300, 70, (10, 10, 10), (100, 100, 100))

            print_text(message='Alpha 0.2(test Unstable version)', font_size=30, x=0, y=0,
                       font_type= "fonts/Comic Sans MS.ttf",
                       font_color=(255, 255, 255))

            print_text(message='Fallen Viking', font_size=150, x=510, y=100, font_type="fonts/Runic_Regular.ttf",
                       font_color=(10, 10, 10))

            if button_new_game.draw(640, 300, 'Новая Игра', size_text=75):
                pass
            if button_continue.draw(640, 390, 'Продолжить', size_text=75):
                self.game_state.change(State.LEVEL_CHOICE)
                return
            if button_settings.draw(640, 480, 'Настройки', size_text=75):
                self.game_state.change(State.SETTINGS)
                return
            if button_bestiary.draw(640, 570, 'Бестиарий', size_text=75):
                self.game_state.change(State.BESTIARY)
                return
            if button_exit.draw(640, 660, 'Выход', size_text=75):
                self.game_state.change(State.QUIT)
                return
            # Обновлени

            pygame.display.update()  # update the screen

            clock.tick(FPS)

    def settings(self):
        self.settings_time = True

        while self.settings_time:

            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    quit()

            screen.blit(settings_background, (0, 0))

            button_resolution = Button(300, 70, (77, 34, 14), (149, 95, 32))
            button_music = Button(300, 70, (77, 34, 14), (149, 95, 32), False)

            button_back_to_the_menu = Button(280, 50, (77, 34, 14), (149, 95, 32))

            print_text(x=1000, y=300, message=self.display_resolution, font_color=(77, 34, 14))
            print_text(x=1000, y=390, message=self.music_state, font_color=(77, 34, 14))

            if button_resolution.draw(640, 300, 'Разрешение', size_text=75):
                pass
            if button_music.draw(640, 390, 'Музыка', size_text=75):
                pass

            if button_back_to_the_menu.draw(50, 810, 'Вернуться в  меню', size_text=50):
                self.game_state.change(State.MENU)
                self.settings_time = False
                return

            pygame.display.update()  # update the screen

            clock.tick(FPS)

    def bestiary(self):
        self.best = True

        while self.best:

            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    quit()

            screen.blit(best_background, (0, 0))

            screen.blit(iggdrasil, (820, 30))

            button_back_to_the_menu = Button(280, 50, (77, 34, 14), (149, 95, 32))

            if button_back_to_the_menu.draw(50, 810, 'Вернуться в  меню', size_text=50):
                self.game_state.change(State.MENU)
                return

            button_asgard = Button(100, 50, (77, 34, 14), (149, 95, 32), False)
            button_vanaheim = Button(180, 50, (77, 34, 14), (149, 95, 32), False)
            button_alvheim = Button(180, 50, (77, 34, 14), (149, 95, 32), False)
            button_midgard = Button(130, 50, (77, 34, 14), (149, 95, 32))
            button_svartalheim = Button(190, 50, (77, 34, 14), (149, 95, 32), False)
            button_muspelheim = Button(180, 50, (77, 34, 14), (149, 95, 32), False)
            button_jotunheim = Button(180, 50, (77, 34, 14), (149, 95, 32), False)
            button_nivlheim = Button(180, 50, (77, 34, 14), (149, 95, 32), False)
            button_helheim = Button(180, 50, (77, 34, 14), (149, 95, 32), False)

            button_legends = Button(350, 370, (77, 34, 14), (149, 95, 32))
            button_monsters = Button(350, 370, (77, 34, 14), (149, 95, 32))
            button_swords = Button(350, 370, (77, 34, 14), (149, 95, 32))
            button_life = Button(350, 370, (77, 34, 14), (149, 95, 32), False)

            button_asgard.draw(980, 170, 'Асгард', 30)
            button_vanaheim.draw(1260, 270, 'Ванахейм', 30)
            button_alvheim.draw(830, 350, 'Альфхейм', 30)
            if button_midgard.draw(1060, 480, 'Мидгард', 30):
                self.game_state.change(State.MIDGARD)
                return
            button_svartalheim.draw(820, 455, 'Свартальхейм', 30)
            button_muspelheim.draw(1260, 455, 'Муспельхейм', 30)
            button_jotunheim.draw(820, 560, 'Йотунхейм', 30)
            button_nivlheim.draw(1260, 560, 'Нифельхейм', 30)
            button_helheim.draw(1040, 830, 'Хельхейм', 30)

            if button_legends.draw(45, 30, 'Мифология', size_text=50, img=legends_pct):
                self.game_state.change(State.LEGENDS)
                return
            if button_monsters.draw(435, 430, 'Существа', size_text=50, img=monsters_pct):
                self.game_state.change(State.MONSTERS)
                return
            if button_swords.draw(45, 430, 'Вооружение', size_text=50, img=swords_pct):
                self.game_state.change(State.ARMAMENT)
                return
            if button_life.draw(435, 30, 'Быт', size_text=50, img=life_pct):
                return

            pygame.display.update()  # update the screen

            clock.tick(FPS)

    def midgard(self):
        self.midgard_f = True
        while self.midgard_f:
            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    pygame.quit()
                    quit()
            screen.blit(midgard_best, (0, 0))

            button_back_to_the_best = Button(330, 50, (77, 34, 14), (149, 95, 32))

            if button_back_to_the_best.draw(1210, 810, 'Вернуться в оглавление', size_text=50):
                self.game_state.change(State.BESTIARY)
                self.midgard_f = False
                return

            pygame.display.update()  # update the screen

            clock.tick(FPS)

    def legends(self):
        self.legends_f = True
        while self.legends_f:
            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    pygame.quit()
                    quit()
            screen.blit(best_background, (0, 0))

            button_herm = Button(700, 50, (77, 34, 14), (149, 95, 32))

            button_herm.draw(80, 60, 'Герр Маннелиг', self.article(Herr_pct, State.LEGENDS), 50)

            button_back_to_the_best = Button(340, 50, (77, 34, 14), (149, 95, 32))

            if button_back_to_the_best.draw(1210, 810, 'Вернуться в оглавление', size_text=50):
                self.game_state.change(State.BESTIARY)
                self.legends_f = False
                return

            pygame.display.update()  # update the screen

            clock.tick(FPS)

    def monsters(self):
        self.monsters_f = True
        while self.monsters_f:
            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    pygame.quit()
                    quit()
            screen.blit(best_background, (0, 0))

            button_m = Button(700, 50, (77, 34, 14), (149, 95, 32))

            button_m.draw(80, 60, 'Тролль', self.article(troll_best, State.MONSTERS), 50)

            button_back_to_the_best = Button(340, 50, (77, 34, 14), (149, 95, 32))

            if button_back_to_the_best.draw(1210, 810, 'Вернуться в оглавление', size_text=50):
                self.game_state.change(State.BESTIARY)
                self.monsters_f = False
                return

            pygame.display.update()  # update the screen

            clock.tick(FPS)

    def swords(self):
        self.swords_f = True
        while self.swords_f:
            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    pygame.quit()
                    quit()
            screen.blit(best_background, (0, 0))

            button_axe = Button(700, 50, (77, 34, 14), (149, 95, 32))
            button_block = Button(700, 50, (77, 34, 14), (149, 95, 32))

            button_axe.draw(80, 60, 'Топор', self.article(axe_pct, State.ARMAMENT), 50)
            button_block.draw(80, 160, 'Щит', self.article(block_pct, State.ARMAMENT), 50)

            button_back_to_the_best = Button(340, 50, (77, 34, 14), (149, 95, 32))

            if button_back_to_the_best.draw(1210, 810, 'Вернуться в оглавление', size_text=50):
                self.game_state.change(State.BESTIARY)
                return

            pygame.display.update()  # update the screen

            clock.tick(FPS)

    def life(self):
        self.life_f = True
        pass

    def article(self, pct, chapter):
        self.article_f = True
        while self.article_f:
            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    pygame.quit()
                    quit()
            screen.blit(pct, (0, 0))

            button_back_to_the_best = Button(340, 50, (77, 34, 14), (149, 95, 32))

            if button_back_to_the_best.draw(1250, 810, 'Вернуться в раздел', size_text=50):
                self.article_f = False
                return

            pygame.display.update()  # update the screen

            clock.tick(FPS)

