import random


class Character:
    def __init__(self, hp, damage, xp=None, armament=None, armor=None, perks=None):
        self.hp_max = hp
        self.hp = hp
        self.damage = damage
        self.xp = xp
        self.armament = armament
        self.armor = armor
        self.perks = perks
        self.part_of_your_body = ['head', 'body', 'r_arm', 'l_arm', 'r_leg', 'l_leg']

    def get_hp(self):
        return [self.hp_max, self.hp]

    def get_damage(self, damage, type_of_damage, part_of_the_body):
        output_damage = damage
        if self.armor is not None:
            for armor_counter in self.armor:
                if part_of_the_body in armor_counter.protected_parts_of_the_body:
                    if armor_counter.check_damage_for_armor(type_of_damage) is not None:
                        output_damage = damage * (1 - armor_counter.check_damage_for_armor(type_of_damage))
                    else:
                        output_damage = damage * (1 - armor_counter.get_taked_damage())
                    armor_counter.get_damage_for_armor(damage)
                    if armor_counter.hp_now <= 0:
                        del self.armor[self.armor.index(armor_counter)]
                    damage = output_damage
        self.hp -= output_damage

    def making_damage(self):
        if self.armament is not None:
            return [self.armament.make_damage_from_armament(), self.armament.get_type_of_damage()]
        else:
            return [self.damage, 'fisting']

    def are_you_alive(self):
        if self.hp > 0:
            return True
        else:
            return False

    def you_block(self, part_of_the_body_block, other, part_of_the_body_damage):
        if part_of_the_body_block == part_of_the_body_damage:
            return True
        else:
            damage_now = other.making_damage()
            self.get_damage(damage_now[0], damage_now[1], part_of_the_body_damage)
            return False

    def you_attack(self, part_of_the_body_attack, other):
        if part_of_the_body_attack != other.enemy_block():
            damage_now = self.making_damage()
            other.get_damage(damage_now[0], damage_now[1], part_of_the_body_attack)
            return True
        else:
            return False


class Enemies:
    def __init__(self, hp, damage, xp=None, temper=None, armament=None, armor=None, perks=None, loot=None):
        self.hp_max = hp
        self.hp = hp
        self.damage = damage
        self.xp = xp
        self.temper = temper
        self.armament = armament
        self.armor = armor
        self.perks = perks
        self.loot = loot
        self.part_of_enemy_body = ['head', 'body', 'r_arm', 'l_arm', 'r_leg', 'l_leg']

    def get_hp(self):
        return [self.hp_max, self.hp]

    def get_damage(self, damage, type_of_damage, part_of_the_body):
        output_damage = damage
        if self.armor is not None:
            for armor_counter in self.armor:
                if part_of_the_body in armor_counter.protected_parts_of_the_body:
                    if armor_counter.check_damage_for_armor(type_of_damage) is not None:
                        output_damage = damage * (1 - armor_counter.check_damage_for_armor(type_of_damage))
                    else:
                        output_damage = damage * (1 - armor_counter.get_taked_damage())
                    armor_counter.get_damage_for_armor(damage)
                    if armor_counter.hp_now <= 0:
                        del self.armor[self.armor.index(armor_counter)]
                    damage = output_damage
        self.hp -= output_damage

    def making_damage(self):
        if self.armament is not None:
            return [self.armament.make_damage_from_armament(), self.armament.get_type_of_damage()]
        else:
            return [self.damage, 'fisting']

    def are_they_alive(self):
        if self.hp > 0:
            return True
        else:
            return False

    def enemy_block(self):
        return random.choice(self.part_of_enemy_body)

    def enemy_attack(self, parts_of_body):
        return random.choice(parts_of_body)
