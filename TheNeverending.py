from Shop import purchase, Shop, Sword


class Character:
    def attack_text(self):
        pass

    def __init__(self, name, level, health, attack, defense):
        self.name = name
        self.level = level
        self.health = health
        self.attack = attack
        self.defense = defense

    # player.health boss.health or Enemy.Health so it knows the reference
    def take_damage(self, damage):
        # .max(0) makes negative damage not heal
        self.health -= round(max(0, damage))


class Player(Character):
    def attack_text(self):
        print("/The player attacks|")

    def __init__(self, name, level, health, attack, magic_attack, defense, gold):
        super().__init__(name, level, health, attack, defense)
        self.magic_attack = magic_attack
        self.gold = gold
        self.inventory = []


class Enemy(Character):
    def attack_text(self):
        print("/The monster attacks|")

    def __init__(self, name, level, health, attack, defense):
        super().__init__(name, level, health, attack, defense,)

    def take_damage(self, damage):
        self.health -= round(max(0, damage) * (damage >= 20))


class Boss(Character):
    def attack_text(self):
        print("/The boss attacks|")

    def __init__(self, name, level, health, attack, defense):
        super().__init__(name, level, health, attack, defense)

    def take_damage(self, damage):
        self.health -= round(max(0, damage) * .75)


player_name = input("\nGive me your name: ")

store = Shop()
Sword = Sword
# sets stats
player = Player(player_name, 1, 200, 50, 100, 0, 150)
enemy = Enemy("Shadow", 1, 50, 20, 10)
boss = Boss("Dragon", 5, 300, 50, 25)

characters = [player, enemy, boss]

for character in characters:
    character.attack_text()


def attack_enemy():  # The current combat system
    global quitting
    print("\nHP of player", player.health)
    print("\nHP of boss", enemy.health)
    while enemy.health > 0 and player.health > 0:  # conditional of both boss and player HP
        action = input(
            "\nAction|Attack, Magic attack, Counter, Block, Or Shop: ").lower()
        if action == "exit":
            print("exiting game")
            break
        if action == "attack":  # attack damge calculation
            enemy.take_damage(player.attack - enemy.defense)
            player.take_damage(enemy.attack - player.defense)
            print("HP of player", player.health)
            print("HP of Boss", enemy.health)

        elif action == "block":
            player.take_damage(enemy.attack - player.defense*2)
            print(player.health)

        elif action == "magic":  # magic damage calculation
            enemy.take_damage(player.magic_attack - enemy.defense)
            player.take_damage(enemy.attack - player.defense)
            print("HP of player", player.health)
            print("HP of Boss", enemy.health)

        elif action == "skip":  # simply skip your turn but you get hit
            player.take_damage(enemy.attack)
            print(player.health)

        elif action == "counter":
            enemy.take_damage((player.attack*.75) + (player.magic_attack*.25))
            print(enemy.health)

        elif action == "shop":  # goes to shop see shop file
            purchase(player, store)

    if player.health <= 0:
        print("You dead bitch")

    if enemy.health <= 0:
        print("that bitch dead")


attack_enemy()
