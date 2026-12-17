from Shop import purchase, Shop


class Character:
    def attack_text(self):
        pass

    def __init__(self, name, level, health, attack, defense):
        self.name = name
        self.level = level
        self.health = health
        self.max_health = health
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

        self.equipment = {
            "weapon": None,
            "armor": None
        }


class Enemy(Character):
    def attack_text(self):
        print("/The monster attacks|")

    def __init__(self, name, level, health, attack, defense):
        super().__init__(name, level, health, attack, defense,)

    def take_damage(self, damage):
        self.health -= round(max(0, damage))


class Boss(Character):
    def attack_text(self):
        print("/The boss attacks|")

    def __init__(self, name, level, health, attack, defense):
        super().__init__(name, level, health, attack, defense)

    def take_damage(self, damage):
        self.health -= round(max(0, damage) * .75)


player_name = input("\nGive me your name: ")
store = Shop()
# sets stats
player = Player(player_name, 1, 200, 50, 100, 0, 150)
enemy = Enemy("Shadow", 1, 50, 20, 10)
boss = Boss("Dragon", 5, 300, 50, 15)


def equip_item():
    chosen_item = input("What do you want to use?\n")
    for item in player.inventory:
        print(item.name)
        if item.name == chosen_item:
            if item.attack > 0 or item.magic > 0:
                player.equipment["weapon"] = item
                print("item found", player.equipment["weapon"].name)
            elif item.defense > 0:
                player.equipment["armor"] = item
                print("item found", player.equipment["armor"].name)

            else:
                print("I'm already using it!")
            break
    else:
        print("Where dafuq is it!?\n")


def get_player_attack():
    if player.equipment["weapon"] is not None:
        return player.attack + player.equipment["weapon"].attack
    else:
        return player.attack


def player_healing():
    for item in player.inventory:
        if item.healing > 0:
            if player.health < player.max_health:
                player.health = min(
                    player.health + item.healing, player.max_health)
                item.quantity -= 1
                print("Hey that's pretty good!", item.quantity)

                if item.quantity <= 0:
                    player.inventory.remove(item)
                    print("ah shit i'm out!")

            else:
                print("I don't need that shit!")
            break
    else:
        print("not a damn thing here!")


def get_player_defense():
    if player.equipment["armor"] is not None:
        return player.defense + player.equipment["armor"].defense
    else:
        return player.defense


def show_inventory(player):
    for item in player.inventory:
        print(item.name)
        print(item.quantity)
    if not player.inventory:
        print("You like me fam")


def attack_enemy():  # The current combat system

    global quitting
    print("\nHP of player", player.health)
    print("\nHP of boss", boss.health)

    while boss.health > 0 and player.health > 0:  # conditional of both boss and player HP
        action = input(
            "\nAction|Attack, Magic attack, Counter, Block, Or Shop: ").lower()
        if action == "exit":
            print("exiting game")
            break
        elif action == "inventory":
            show_inventory(player)
        if action == "attack":  # attack damge calculation
            boss.take_damage(get_player_attack() - boss.defense)
            player.take_damage(boss.attack - get_player_defense())
            player.attack_text()
            print("HP of Boss", boss.health)
            boss.attack_text()
            print("HP of player", player.health)
        elif action == "equip":
            equip_item()
        elif action == "heal":
            player_healing()
        elif action == "block":
            boss.attack_text()
            player.take_damage(boss.attack - get_player_defense()*2)
            print(player.health)

        elif action == "magic":  # magic damage calculation
            boss.take_damage(player.magic_attack - boss.defense)
            player.take_damage(boss.attack - get_player_defense())
            player.attack_text()
            print("HP of Boss", boss.health)
            boss.attack_text()
            print("HP of player", player.health)

        elif action == "skip":  # simply skip your turn but you get hit
            player.take_damage(boss.attack)
            boss.attack_text()
            print("HP of player", player.health)

        elif action == "counter":
            boss.take_damage((get_player_attack()*.75) +
                             (player.magic_attack*.25))
            print("player countered the noob")
            print(boss.health)

        elif action == "shop":  # goes to shop see shop file
            purchase(player, store)

    if player.health <= 0:
        print("You dead bitch")

    if boss.health <= 0:
        print("that bitch dead")


attack_enemy()
