class Item:
    def __init__(self, name, price=0, healing=0, attack=0, magic=0, defense=0, quantity=1, stackable=False):
        self.name = name
        self.price = price
        self.healing = healing
        self.attack = attack
        self.magic = magic
        self.defense = defense
        self.stackable = stackable
        self.quantity = quantity


class Shop:
    def __init__(self):
        sword = Item("sword", 50, attack=75)
        magic_staff = Item("magic staff", 75, magic=100)
        shield = Item("shield", 45, defense=25)
        potion = Item("potion", 20, healing=50, stackable=True)

        self.items = {
            sword.name: sword,
            magic_staff.name: magic_staff,
            shield.name: shield,
            potion.name: potion
        }


def purchase(player, shop):
    while True:
        print(player.gold)
        try_to_buy = input(
            "Hey dumbass, Do you want a Sword, Shield, Magic Staff, Or do you need some potions, if not 'exit' the store!\n").lower().strip()
        if try_to_buy in ("exit", "quit"):
            print("exitting...")
            return
        if try_to_buy not in shop.items:
            print("Motherfucker we ain't got that")
            continue

        item = shop.items[try_to_buy]

        if player.gold < item.price:
            print("You're broke dipshit.")
            continue
        else:
            found = False
            for existing_item in player.inventory:
                print(existing_item.name)

                if existing_item.name == item.name:
                    found = True

                    if item.stackable:
                        player.gold -= item.price
                        print("Here's another one ")
                        existing_item.quantity += 1
                        print(existing_item.name)
                        print(existing_item.quantity)

                    else:
                        print("You already bought it shithead")
                    break
            else:
                pass
            if not found:
                player.gold -= item.price
                print("Here dumbass")
                player.inventory.append(Item(name=item.name, price=item.price, attack=item.attack,  magic=item.magic,
                                        defense=item.defense, healing=item.healing, quantity=item.quantity, stackable=item.stackable))

            for inventory_item in player.inventory:
                print(inventory_item.name)
                print(inventory_item.quantity)
            print("Gold Left: ", player.gold)
