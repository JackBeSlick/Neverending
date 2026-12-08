class Sword:
    def __init__(self):
        self.name = "sword"
        self.price = 50
        self.attack = 50


class Shield:
    def __init__(self):
        self.name = "shield"
        self.price = 25
        self.defense = 20


class Potion:
    def __init__(self):
        self.name = "potion"
        self.price = 15
        self.health = 50


class Shop:
    def __init__(self):
        sword = Sword()
        shield = Shield()
        potion = Potion()
        self.items = {
            sword.name: {
                "price": sword.price,
                "weapon_attack_stat": sword.attack
            },
            shield.name: {"price": shield.price,
                          "defense": shield.defense},
            potion.name: {"price": potion.price,
                          "health": potion.health}
        }


shop = Shop()


def purchase(player, shop):
    while True:
        print(player.gold)
        try_to_buy = input(
            "Sword, Shield, Potion? or simply type Exit, or Quit: \n").lower().strip()

        if try_to_buy in ("exit", "quit"):
            print("exitting...")
            return
        elif try_to_buy not in shop.items:
            print("Motherfucker we ain't got that")
            continue

        elif try_to_buy == "sword":
            if player.gold >= shop.items["sword"]["price"]:
                player.gold -= shop.items["sword"]["price"]
                print("Success")
                player.inventory.append("sword")
            else:
                print("You can't buy that sword you little shit!")

        elif try_to_buy == "shield":
            if player.gold >= shop.items["shield"]["price"]:
                player.gold -= shop.items["shield"]["price"]
                print("Success")
                player.inventory.append("shield")

        elif try_to_buy == "potion":
            if player.gold >= shop.items["potion"]["price"]:
                player.gold -= shop.items["potion"]["price"]
                print("Success")
                player.inventory.append("potion")

        print("Gold Left: ", player.gold)
