import random


class Armament:
    def __init__(self, damage: int, hp, number_of_arm, type_of_damage, chance_of_critical_damage=None, runes=None,
                 effects=None, time_of_effects=None):
        self.hp_now = hp
        self.hp_max = hp
        self.state = self.hp_now // self.hp_max
        self.damage = damage * self.state
        self.number_of_arm = number_of_arm
        self.type_of_damage = type_of_damage
        self.chance_of_critical_damage = chance_of_critical_damage
        self.runes = runes
        self.effects = effects
        self.time_of_effects = time_of_effects

    def make_damage_from_armament(self):
        return int(''.join(random.choices([str(self.damage), str(self.damage * 2)],
                                          weights=[100 - self.chance_of_critical_damage,
                                                   self.chance_of_critical_damage])))

    def get_type_of_damage(self):
        return self.type_of_damage


class Armor:
    def __init__(self, hp, taked_damage, type_of_armor, non_blocking_damage, protected_parts_of_the_body: list, runes=None, effects=None,
                 time_of_effects=None):
        """taked_damage - процент урона, который броня принимает"""
        '''non_blocking_damage - процент, сколько урона анигилирует броня, если он приоритетный'''
        self.hp_now = hp
        self.hp_max = hp
        self.state = self.hp_now // self.hp_max
        self.taked_damage = taked_damage * self.state
        self.type_of_armor = type_of_armor
        self.non_blocking_damage = non_blocking_damage
        self.protected_parts_of_the_body = protected_parts_of_the_body
        self.runes = runes
        self.effects = effects
        self.time_of_effects = time_of_effects

    def get_damage_for_armor(self, damage):
        self.hp_now -= damage * self.taked_damage
    
    def check_damage_for_armor(self, type_of_damage):
        if type_of_damage in self.type_of_armor:
            return self.non_blocking_damage + self.taked_damage
        else:
            return None

    def get_taked_damage(self):
        return self.taked_damage



