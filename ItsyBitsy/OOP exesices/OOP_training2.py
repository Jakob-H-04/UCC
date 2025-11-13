# Simple RPG game

import random

class Character:

    def deal_damage(self, enemy):
        if isinstance(self, Hero):
            damage = random.randint(1, self.AP+Boni(self).AP)
            print(f'{self.name} attacked {enemy.name} for {damage} damage')
            enemy.take_damage(damage)
        else:
            damage = random.randint(1, self.AP)
            print(f'{self.name} attacked {enemy.name} for {damage} damage')
            enemy.take_damage(damage)


    def take_damage(self, damage):
        self.HP -= damage
        print(f'{self.name} got {damage} damage. ({self.HP} HP)')
        

    def heal(self, ammount):
        HP_before = self.HP
        self.HP = min(self.HP+ammount, self.HPmax)
        print(f'{self.name} healed {self.HP-HP_before} HP to {self.HP} HP')

class Hero(Character):

    def __init__(self, name, HP, AP, D_res=0):
        self.name = name
        self.HP = HP
        self.HPmax = HP
        self.AP = AP
        self.D_res = D_res
        self.backpack = []
        self.sword = Sword('Rusty Sword', 1)
        self.armor = Armor('Leather Armor', 0)
        self.shild = Shild('Wooden Shield', 0)
        self.aktiv_potion = None

    def presentation(self):
        return f'\n{self.name} (HP: {self.HP}, AP: {self.AP})'

class Monster(Character):

    def __init__(self, name, HP, AP):
        self.name = name
        self.HP = HP
        self.HPmax = HP
        self.AP = AP


class Boni(object): 

    potion_count = 0

    def __init__(self, hero):
        if isinstance(hero, Hero):
            if hero.aktiv_potion == 1 and Boni.potion_count > 0:
                self.AP = (hero.sword).bonus_AP + 3
                self.armor = (hero.armor).bonus_armor + (hero.shild).bonus_armor
            elif hero.aktiv_potion == 2 and Boni.potion_count > 0:
                self.AP = (hero.sword).bonus_AP 
                self.armor = (hero.armor).bonus_armor + (hero.shild).bonus_armor + 1
            else:
                self.AP = (hero.sword).bonus_AP 
                self.armor = (hero.armor).bonus_armor + (hero.shild).bonus_armor


class Item:

    def in_backpack(self, hero):
        return self.name in hero.backpack

class Equipment(Item):

    def equip(self, hero):
        if isinstance(self, Sword):
            hero.sword = self
        elif isinstance(self, Armor):
            hero.armor = self
        elif isinstance(self, Shild):
            hero.shild = self
    
class Sword(Item):

    def __init__(self, name, bonus_AP):
        self.name = name
        self.bonus_AP = bonus_AP

class Armor(Item):

    def __init__(self, name, bonus_armor):
        self.name = name
        self.bonus_armor = bonus_armor

class Shild(Item):

    def __init__(self, name, bonus_armor):
        self.name = name
        self.bonus_armor = bonus_armor


class Potion(Item):

    def __init__(self,  name):
        self.name = name

    def drink(self, drinker):
        if isinstance(drinker, Hero):
            if isinstance(self, AP_potion):
                drinker.aktiv_potion = 1
                Boni.potion_count = 3
                print(f'{drinker.name} drank {self.name} this lasts for 3 rounds')
            elif isinstance(self, D_res_potion):
                drinker.aktiv_potion = 2
                Boni.potion_count = 3
                print(f'{drinker.name} drank {self.name} this lasts for 3 rounds')
            elif isinstance(self, Heal_potion):
                drinker.heal(10)
                print(f'Throw {self.name}')

    def potion_presentation(self, hero):
        if isinstance(hero, Hero):
            return f'\n{self.name} ({hero.backpack.count(self)} available):     '


class AP_potion(Potion):

    def __init__(self,  name):
        self.name = name


class D_res_potion(Potion):

    def __init__(self,  name):
        self.name = name


class Heal_potion(Potion):

    def __init__(self,  name):
        self.name = name


class Game(object):

    def __init__(self):
        self.heroes = []
        self.enemies = []
        self.equipment = []
        self.potions = []
        self.smal_heal = 3
        self.victories = 0

    def add_hero(self, hero):
        if isinstance(hero, Hero):
            self.heroes.append(hero)
        else:
            print(f'{hero} has to be in "Hero"')
    
    def add_enemy(self, enemy):
        if isinstance(enemy, Character):
            self.enemies.append(enemy)
        else:
            print(f'{enemy} has to be in "Character"')
        
    def add_equipment(self, equipment):
        if isinstance(equipment, Equipment):
            self.equipment.append(equipment)
        else:
            print(f'{equipment} has to be in "Equipment"')

    def add_potion(self, potion):
        if isinstance(potion, Potion):
            self.potions.append(potion)
        else:
            print(f'{potion} has to be in "Potions"')

    def pick_character(self):
        introduction = '\n Choosable heroes:'
        question = '\n Give the number behind the hero you want to choose: '
        presentation = ' '
        count = 0
        for hero in self.heroes[:]:
            if isinstance(hero, Hero):
                presentation = presentation + hero.presentation() + f' {count}'
                count += 1
        choise = int(input(introduction+presentation+question))
        print(f'\n you chose {(self.heroes[choise]).name}')
        return self.heroes[choise]
    
    def hero_aktions(self, hero, enemy):
        if isinstance(hero, Hero) and isinstance(enemy, Character):
            info_hero = f'\n {hero.name} has {hero.HP} HP and {hero.AP} AP'
            info_enemy = f'\n {enemy.name} has {enemy.HP} HP and {enemy.AP} AP'
            info_aktions = '\n attack:  1\n heal:   2\n potion   3'
            question = '\n Choose one by entering the number behinde: '
            choise = int(input(info_hero+info_enemy+info_aktions+question))
            return choise
    
    def potion_choise(self, hero):
        if isinstance(hero, Hero):
            introduction = '\n Choosable potions:'
            question = '\n Give the number behind the potion you want to choose: '
            presentation = ' '
            count = 0
            for potion in self.potions[:]:
                if isinstance(potion, Potion):
                    presentation = presentation + potion.potion_presentation(hero) + f' {count}'
                    count += 1
            choise = int(input(introduction+presentation+question))
            print(f'\n you chose {(self.potions[choise]).name}')
            return self.potions[choise]


    def fight(self, hero, enemy):
        if isinstance(hero, Hero) and isinstance(enemy, Character):
            while hero.HP > 0:
                hero_aktion = self.hero_aktions(hero, enemy)        #hero turn
                if hero_aktion == 1:
                    hero.deal_damage(enemy)
                    if enemy.HP <= 0:
                        self.victories += 1
                        break
                elif hero_aktion == 2:
                    hero.heal(self.smal_heal)
                elif hero_aktion == 3:
                    (self.potion_choise(hero)).drink(hero)
                    continue
                else:
                    print('\n invalid input only the chosen number!')
                    continue
                enemy.deal_damage(hero)                                  #enemy turn
                Boni.potion_count -= 1
            return self.victories

    def game_loop(self, enemy):
        hero = self.pick_character()
        if isinstance(hero, Hero) and isinstance(enemy, Character):
            print('Battle begins')
            victories = self.fight(hero, enemy)
            if victories == 0:
                print(f'{hero.name} is dead, you lose')
            else:
                print('Victory, you won')

Charls = Hero('Charls', 15, 4)

Goblin = Monster('Goblin', 10, 3)

game = Game()

game.add_hero(Charls)
game.add_enemy(Goblin)

game.game_loop(Goblin)


