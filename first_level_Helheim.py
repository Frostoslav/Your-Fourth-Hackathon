from monsters import *
from inventory import *
from states import *
from backgrounds import *
from button import *
from effects import *
from sounds import *
from heroes import *
import time


class FirstLevelHelheim:
    def __init__(self, player: Character, inventory: list):

        self.player = player

        self.inventory = inventory

        self.game_state = GameState()

        self.fight_time = False

        self.player_step = True
        self.enemy_step = False

        self.lose = False
        self.win = False

        self.num = 1

        self.fight_mess = ''

        self.hints_for_player = {'Вы замечаете, что противник смотрит вам в глаза...': ['head', 'l_arm', 'r_arm'],
                                 'Вы обратили внимание, что противник опустил свой взор...': ['l_leg', 'r_leg', 'body'],
                                 'Противник делает выпад в лево...': ['head', 'l_arm', 'l_leg'],
                                 'Противник делает нескольо шагов в правую сторону...': ['head', 'r_arm', 'r_leg'],
                                 'Вам кажется, что противник хочет выбить вам дух...': ['body', 'head']}

        self.hints_for_player_keys = ['Вы замечаете, что противник смотрит вам в глаза...',
                                      'Вы обратили внимание, что противник опустил свой взор...',
                                      'Противник делает выпад в лево...',
                                      'Противник делает нескольо шагов в правую сторону...',
                                      'Вам кажется, что противник хочет выбить вам дух...']

        self.hint = random.choice(self.hints_for_player_keys)

        self.player_box_keys = ['head', 'body', 'r_arm', 'l_arm', 'r_leg', 'l_leg']

        self.player_box_name = {'head': 'голову', 'body': 'тело', 'r_arm': 'правую руку',
                                'l_arm': ' левую руку', 'r_leg': 'правую ногу', 'l_leg': 'левую ногу'}

        self.hauberk_2 = Armor(100, 0.4, ['slashing'], 0.4, ['body', 'l_arm', 'r_arm'])

        self.helm_2 = Armor(100, 0.5, ['slashing', 'crushing'], 0.4, ['head'])

        self.mace = Armament(40, 100, 1, 'crushing', 5)

        self.Gay = Enemies(200, 10, armor=[self.hauberk_2, self.helm_2], armament=self.mace)

    def start_level(self, enemy_step, player_step):
        self.lose = False
        self.win = False

        self.player_step = player_step
        self.enemy_step = enemy_step

        while self.fighting():
            pass

    def you_win(self):
        self.win = True

        while self.win:

            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    pygame.quit()
                    quit()

            screen.blit(win_pct, (0, 0))

            print_text(message='Ты выиграл', font_color=(165, 165, 165), font_size=100, x=640, y=280)

            button_continious = Button(370, 70, (80, 80, 80), (165, 165, 165), False)
            button_go_to_the_menu = Button(370, 70, (80, 80, 80), (165, 165, 165))

            button_continious.draw(640, 390, 'Продолжить', size_text=75)
            if button_go_to_the_menu.draw(640, 480, 'Выбор уровней', size_text=75):
                self.win = False
                return

            pygame.display.update()  # update the screen

            clock.tick(FPS)

    def you_lose(self):
        self.lose = True

        while self.lose:

            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    pygame.quit()
                    quit()

            screen.blit(lose_pct, (0, 0))

            print_text(message='Ты проиграл', font_color=(165, 165, 165), font_size=100, x=640, y=280)

            button_return = Button(400, 70, (80, 80, 80), (165, 165, 165))
            button_go_to_the_menu = Button(400, 70, (80, 80, 80), (165, 165, 165))

            if button_return.draw(640, 390, 'Начать сначала', size_text=75):
                self.lose = False
                return
            if button_go_to_the_menu.draw(640, 480, 'Выбор уровней', size_text=75):
                self.lose = False
                return

            pygame.display.update()  # update the screen

            clock.tick(FPS)

    def protect_r_arm(self):
        p_target = 'r_arm'
        part_of_your_body_damage = self.Gay.enemy_attack(self.hints_for_player[self.hint])
        if self.player.you_block(p_target, self.Gay, part_of_your_body_damage):
            self.fight_mess = 'Враг не пробил!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вас атаковали ' + self.player_box_name[part_of_your_body_damage] + '!'

            player_sound.play()
            player_sound.set_volume(0.3)

        self.player_step = True
        self.enemy_step = False
        self.num += 1

        time.sleep(0.5)
        self.hint = ''

    def protect_l_arm(self):
        p_target = 'l_arm'
        part_of_your_body_damage = self.Gay.enemy_attack(self.hints_for_player[self.hint])
        if self.player.you_block(p_target, self.Gay, part_of_your_body_damage):
            self.fight_mess = 'Враг не пробил!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вас атаковали ' + self.player_box_name[part_of_your_body_damage] + '!'

            player_sound.play()
            player_sound.set_volume(0.3)

        self.player_step = True
        self.enemy_step = False
        self.num += 1

        time.sleep(0.5)
        self.hint = ''

    def protect_r_leg(self):
        p_target = 'r_leg'
        part_of_your_body_damage = self.Gay.enemy_attack(self.hints_for_player[self.hint])
        if self.player.you_block(p_target, self.Gay, part_of_your_body_damage):
            self.fight_mess = 'Враг не пробил!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вас атаковали ' + self.player_box_name[part_of_your_body_damage] + '!'

            player_sound.play()
            player_sound.set_volume(0.3)

        self.player_step = True
        self.enemy_step = False
        self.num += 1

        time.sleep(0.5)
        self.hint = ''

    def protect_l_leg(self):
        p_target = 'l_leg'
        part_of_your_body_damage = self.Gay.enemy_attack(self.hints_for_player[self.hint])
        if self.player.you_block(p_target, self.Gay, part_of_your_body_damage):
            self.fight_mess = 'Враг не пробил!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вас атаковали ' + self.player_box_name[part_of_your_body_damage] + '!'

            player_sound.play()
            player_sound.set_volume(0.3)

        self.player_step = True
        self.enemy_step = False
        self.num += 1

        time.sleep(0.5)
        self.hint = ''

    def protect_head(self):
        p_target = 'head'
        part_of_your_body_damage = self.Gay.enemy_attack(self.hints_for_player[self.hint])
        if self.player.you_block(p_target, self.Gay, part_of_your_body_damage):
            self.fight_mess = 'Враг не пробил!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вас атаковали в ' + self.player_box_name[part_of_your_body_damage] + '!'

            player_sound.play()
            player_sound.set_volume(0.3)

        self.player_step = True
        self.enemy_step = False
        self.num += 1

        time.sleep(0.5)
        self.hint = ''

    def protect_body(self):
        p_target = 'body'
        part_of_your_body_damage = self.Gay.enemy_attack(self.hints_for_player[self.hint])
        if self.player.you_block(p_target, self.Gay, part_of_your_body_damage):
            self.fight_mess = 'Враг не пробил!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вас атаковали в ' + self.player_box_name[part_of_your_body_damage] + '!'

            player_sound.play()
            player_sound.set_volume(0.3)

        self.player_step = True
        self.enemy_step = False
        self.num += 1

        time.sleep(0.5)
        self.hint = ''

    def damage_r_arm(self):
        p_target = 'r_arm'
        if self.player.you_attack(p_target, self.Gay) is False:
            self.fight_mess = 'Враг не пробит!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вы атаковали врага в правую руку!'
            troll_sound.play()
            troll_sound.set_volume(0.3)

        self.player_step = False
        self.enemy_step = True
        self.num += 1

        time.sleep(0.5)
        self.hint = random.choice(self.hints_for_player_keys)

    def damage_l_arm(self):
        p_target = 'l_arm'
        if self.player.you_attack(p_target, self.Gay) is False:
            self.fight_mess = 'Враг не пробит!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вы атаковали врага в левую руку!'
            troll_sound.play()
            troll_sound.set_volume(0.3)

        self.player_step = False
        self.enemy_step = True
        self.num += 1

        time.sleep(0.5)
        self.hint = random.choice(self.hints_for_player_keys)

    def damage_r_leg(self):
        p_target = 'r_leg'
        if self.player.you_attack(p_target, self.Gay) is False:
            self.fight_mess = 'Враг не пробит!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вы атаковали врага в правую ногу!'
            troll_sound.play()
            troll_sound.set_volume(0.3)

        self.player_step = False
        self.enemy_step = True
        self.num += 1

        time.sleep(0.5)
        self.hint = random.choice(self.hints_for_player_keys)

    def damage_l_leg(self):
        p_target = 'l_leg'
        if self.player.you_attack(p_target, self.Gay) is False:
            self.fight_mess = 'Враг не пробит!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вы атаковали врага в левую ногу!'
            troll_sound.play()
            troll_sound.set_volume(0.3)

        self.player_step = False
        self.enemy_step = True
        self.num += 1

        time.sleep(0.5)
        self.hint = random.choice(self.hints_for_player_keys)

    def damage_head(self):
        p_target = 'head'
        if self.player.you_attack(p_target, self.Gay) is False:
            self.fight_mess = 'Враг не пробит!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вы атаковали врага в голову!'
            troll_sound.play()
            troll_sound.set_volume(0.3)

        self.player_step = False
        self.enemy_step = True
        self.num += 1

        time.sleep(0.5)
        self.hint = random.choice(self.hints_for_player_keys)

    def damage_body(self):
        p_target = 'body'
        if self.player.you_attack(p_target, self.Gay) is False:
            self.fight_mess = 'Враг не пробит!'
            miss_sound.play(1)
        else:
            self.fight_mess = 'Вы атаковали врага в тело!'
            troll_sound.play()
            troll_sound.set_volume(0.3)

        self.player_step = False
        self.enemy_step = True
        self.num += 1

        time.sleep(0.5)
        self.hint = random.choice(self.hints_for_player_keys)

    def fighting(self):

        self.num = 1

        if self.enemy_step and self.num == 1:
            self.hint = random.choice(self.hints_for_player_keys)
        else:
            self.hint = ''

        self.fight_time = True

        self.fight_mess = ''

        while self.fight_time:

            for event in pygame.event.get():  # Ввод процесса (события)
                if event.type == pygame.QUIT:  # check for closing window
                    pygame.quit()
                    quit()

            screen.blit(background, (0, 0))

            screen.blit(player_pct, (50, 100))

            # draw_troll()
            screen.blit(undeath_pct, (1050, 220))

            screen.blit(wooden_p, (0, 600))

            button_inventory = Button(160, 40, (77, 34, 14), (149, 95, 32), False)
            button_back_to_the_menu = Button(200, 40, (77, 34, 14), (149, 95, 32))

            button_inventory.draw(10, 830, 'Инвентарь', size_text=40)
            if button_back_to_the_menu.draw(180, 830, 'Вернуться в  меню', size_text=35):
                self.game_state.change(State.LEVEL_CHOICE)
                return

            print_text(message=self.hint, font_size=50, x=350, y=300, font_color=(200, 200, 200))

            print_text(message=self.fight_mess, font_size=50, x=600, y=680, font_color=(200, 200, 200))
            print_text(message='ХОД' + str(self.num), font_size=60, x=700, y=600, font_color=(200, 200, 200))

            print_text(message='Выберите место защиты:', font_size=50, x=410, y=730, font_color=(200, 200, 200))

            print_text(message='Выберите место атаки:', font_size=50, x=800, y=730, font_color=(200, 200, 200))

            print_text(message='Ваше здоровье: ' + str(int(self.player.get_hp()[1])), font_size=60, x=50, y=600,
                       font_color=(200, 200, 200))

            pygame.draw.rect(screen, (100, 0, 0), (50, 660, 300, 30))
            pygame.draw.rect(screen, (200, 0, 0), (50, 660, 300 * (self.player.get_hp()[1] / self.player.get_hp()[0]),
                                                   30))

            print_text(message='Здоровье врага: ' + str(int(self.Gay.get_hp()[1])), font_size=60, x=1150, y=600,
                       font_color=(200, 200, 200))

            pygame.draw.rect(screen, (100, 0, 0), (1150, 660, 300, 30))
            pygame.draw.rect(screen, (200, 0, 0), (1150, 660,  300 * (self.Gay.get_hp()[1] / self.Gay.get_hp()[0]), 30))

            button_your_r_arm = Button(135, 40, (77, 34, 14), (149, 95, 32), self.enemy_step)
            button_your_r_leg = Button(135, 40, (77, 34, 14), (149, 95, 32), self.enemy_step)
            button_your_l_arm = Button(120, 40, (77, 34, 14), (149, 95, 32), self.enemy_step)
            button_your_l_leg = Button(120, 40, (77, 34, 14), (149, 95, 32), self.enemy_step)
            button_your_head = Button(100, 40, (77, 34, 14), (149, 95, 32), self.enemy_step)
            button_your_body = Button(100, 40, (77, 34, 14), (149, 95, 32), self.enemy_step)

            button_your_r_arm.draw(410, 830, 'Правая  рука', self.protect_r_arm, size_text=35)
            button_your_r_leg.draw(410, 780, 'Правая  нога', self.protect_r_leg, size_text=35)
            button_your_l_arm.draw(555, 830, 'Левая  рука', self.protect_l_arm, size_text=35)
            button_your_l_leg.draw(555, 780, 'Левая  нога', self.protect_l_leg, size_text=35)
            button_your_head.draw(685, 830, 'Голова', self.protect_head, size_text=40)
            button_your_body.draw(685, 780, 'Тело', self.protect_body, size_text=40)

            button_enemy_r_arm = Button(135, 40, (77, 34, 14), (149, 95, 32), self.player_step)
            button_enemy_r_leg = Button(135, 40, (77, 34, 14), (149, 95, 32), self.player_step)
            button_enemy_l_arm = Button(120, 40, (77, 34, 14), (149, 95, 32), self.player_step)
            button_enemy_l_leg = Button(120, 40, (77, 34, 14), (149, 95, 32), self.player_step)
            button_enemy_head = Button(100, 40, (77, 34, 14), (149, 95, 32), self.player_step)
            button_enemy_body = Button(100, 40, (77, 34, 14), (149, 95, 32), self.player_step)

            button_enemy_r_arm.draw(800, 830, 'Правая  рука', self.damage_r_arm, size_text=35)
            button_enemy_r_leg.draw(800, 780, 'Правая  нога', self.damage_r_leg, size_text=35)
            button_enemy_l_arm.draw(945, 830, 'Левая  рука', self.damage_l_arm, size_text=35)
            button_enemy_l_leg.draw(945, 780, 'Левая  нога', self.damage_l_leg, size_text=35)
            button_enemy_head.draw(1075, 830, 'Голова', self.damage_head, size_text=40)
            button_enemy_body.draw(1075, 780, 'Тело', self.damage_body, size_text=40)

            if self.Gay.are_they_alive() is False:
                self.fight_time = False
                self.you_win()
            elif self.player.are_you_alive() is False:
                self.fight_time = False
                self.you_lose()

            pygame.display.update()  # update the screen

            clock.tick(FPS)
