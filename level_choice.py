from monsters import *
from inventory import *
from states import *
from backgrounds import *
from button import *
from effects import *
from sounds import *
from heroes import *
from first_level_Helheim import *
import time


class LevelChoice:
    def __init__(self, game_name):
        self.game_name = game_name

        self.choice = True

        self.hauberk_1 = Armor(100, 0.4, ['slashing'], 0.4, ['body', 'l_arm', 'r_arm'])

        self.helm_1 = Armor(100, 0.5, ['slashing', 'crushing'], 0.4, ['head'])

        self.sword = Armament(40, 100, 1, 'slashing', 50)

        self.Oleg = Character(200, 10, armor=[self.hauberk_1, self.helm_1], armament=self.sword)

        self.player_step = False
        self.enemy_step = False

        self.questions = {'Какой из девяти миров Иггдрасиля населяют люди?':
                              ['Мидгард', 'Йотунхейм', 'Муспельхейм', 'Ванахейм'],
                          'Как называется дискообразное выпуклое изделие из металла, распложенное в '
                          'центре круглого щита?':
                              ['скандин', 'рукоять', 'умбон', 'фибула'],
                          'Родина самого знаменитого боевого топора викингов?':
                              ['Хедебю', 'Маммен', 'Бирка', 'Готланд']}
        self.questions_keys = ['Какой из девяти миров Иггдрасиля населяют люди?',
                               'Как называется дискообразное выпуклое изделие из металла, распложенное'
                               ' в центре круглого щита?',
                               'Родина самого знаменитого боевого топора викингов?']
        self.answers = ['Мидгард', 'умбон', 'Маммен']

        self.now_answer = 0

        self.tik = 600

        self.loading_mess = ''

        self.qu = True

    def start_level_choice(self):
        self.choice = True

        while self.choice:

            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    pygame.quit()
                    quit()

            screen.blit(level_choice, (0, 0))

            button_first_level = Button(300, 70, (10, 10, 10), (100, 100, 100))
            button_exit_to_the_menu = Button(300, 70, (10, 10, 10), (100, 100, 100))

            if button_first_level.draw(590, 300, 'Первый уровень', size_text=75):
                gg = FirstLevelHelheim(self.Oleg, [self.hauberk_1, self.helm_1, self.sword])
                self.loading(300, gg)
                return
            if button_exit_to_the_menu.draw(590, 390, 'Выйти в меню', size_text=75):
                self.game_name.game_state.change(State.MENU)
                return

            pygame.display.update()  # update the screen

            clock.tick(FPS)

    def loading(self, loading_time, now_level):
        tuk = 0

        fight_sound.play(-1)
        fight_sound.set_volume(0.1)

        self.quiz()
        while loading_time != 0:
            screen.fill((0, 0, 0))
            print_text('Загрузка битвы' + (tuk // 50) * ' . ', x=600, y=400, font_color=(255, 255, 255),
                       font_size=70)
            print_text(self.loading_mess, x=400, y=500, font_color=(255, 255, 255), font_size=70)
            if tuk >= 150:
                tuk = 0
            tuk += 1

            loading_time -= 1

            pygame.display.update()

            clock.tick(FPS)
        now_level.start_level(player_step=self.player_step, enemy_step=self.enemy_step)

    def quiz(self):
        self.tik = 1000
        now = random.choice(self.questions_keys)
        f = self.questions[now]
        random.shuffle(f)
        self.now_answer = f.index(self.answers[self.questions_keys.index(now)])

        self.qu = True
        while self.qu:
            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    pygame.quit()
                    quit()

            screen.fill((0, 0, 0))

            print_text(message=now, x=200, y=300, font_color=(255, 255, 255), font_size=70)

            button_answer_1 = Button(300, 70, (80, 80, 80), (165, 165, 165))
            button_answer_2 = Button(300, 70, (80, 80, 80), (165, 165, 165))
            button_answer_3 = Button(300, 70, (80, 80, 80), (165, 165, 165))
            button_answer_4 = Button(300, 70, (80, 80, 80), (165, 165, 165))

            button_answer_1.draw(300, 380, f[0], self.choose_answer_1, size_text=60)
            button_answer_2.draw(300, 480, f[1], self.choose_answer_2, size_text=60)
            button_answer_3.draw(620, 380, f[2], self.choose_answer_3, size_text=60)
            button_answer_4.draw(620, 480, f[3], self.choose_answer_4, size_text=60)

            pygame.draw.rect(screen, (255, 255, 255), (200, 560, self.tik, 50))

            self.tik -= 1

            if self.tik == 0:
                self.player_step = True
                self.enemy_step = False
                self.qu = False
                self.loading_mess = 'Время вышло'

            pygame.display.update()
            clock.tick(FPS)

    def choose_answer_1(self):
        if self.now_answer == 0:
            self.player_step = True
            self.enemy_step = False
            self.loading_mess = 'Верно, вы смогли перехватить первый ход!'

        else:
            self.player_step = False
            self.enemy_step = True
            self.loading_mess = 'Неверно, вы не смогли перехватить первый ход!'
        self.qu = False

    def choose_answer_2(self):
        if self.now_answer == 1:
            self.player_step = True
            self.enemy_step = False
            self.loading_mess = 'Верно, вы смогли перехватить первый ход!'
        else:
            self.player_step = False
            self.enemy_step = True
            self.loading_mess = 'Неверно, вы не смогли перехватить первый ход!'
        self.qu = False

    def choose_answer_3(self):
        if self.now_answer == 2:
            self.player_step = True
            self.enemy_step = False
            self.loading_mess = 'Верно, вы смогли перехватить первый ход!'
        else:
            self.player_step = False
            self.enemy_step = True
            self.loading_mess = 'Неверно, вы не смогли перехватить первый ход!'
        self.qu = False

    def choose_answer_4(self):
        if self.now_answer == 3:
            self.player_step = True
            self.enemy_step = False
            self.loading_mess = 'Верно, вы смогли перехватить первый ход!'
        else:
            self.player_step = False
            self.enemy_step = True
            self.loading_mess = 'Неверно, вы не смогли перехватить первый ход!'
        self.qu = False

