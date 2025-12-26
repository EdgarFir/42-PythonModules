def get_category_analytics(categories: dict, category_name: str)-> dict:
    """
        Get category with category_name, iterate category items and save information in a dictionary to return.

        :param category: categories information(weapon, consumable, armor).
        :param category_name: category name to get information
        :return:
            Dictionary with category information: Category value, number of items, rare items.
    """

    analytics = {
        category_name: {
            "items": [],
            "total_items": 0,
            "total_gold": 0,
            "rarest_items": []
        }
    }
    if category_name not in categories:
        return
    category_items = categories.get(category_name)
    for k,v in category_items.items():
        analytics[category_name]["items"].append(dict({k: v}))
        analytics[category_name]["total_items"] += v["qty"]
        analytics[category_name]["total_gold"] += v["gold"] * v["qty"]
        if v["rarity"] == "rare":
             analytics[category_name]["rarest_items"].append(k)

    return analytics

def get_gen_inventory_analytics(players: dict)-> None:
    """
        Analyze all players and print inventory analytics information

        :param player_inventory: Players information including inventory
    """

    players_name = [*players.keys()]
    mvp = {"name": "", "gold": 0}
    most_items = {"name": "", "items": 0}
    rarest_items = []

    for name in players_name:
        inv_report = get_inventory_report(players, name, False)
        inv_gold = inv_report["total_gold"]
        inv_items = inv_report["total_items"]
        if inv_gold > mvp["gold"]:
            mvp["name"] = name
            mvp["gold"] = inv_gold
        if inv_items > most_items["items"]:
            most_items["name"] = name
            most_items["items"] = inv_items
        rarest_items += inv_report["total_rarest"]
    print(f"Most valuable player: {mvp['name']} ({mvp['gold']} gold)")
    print(f"Most items: {most_items['name']} ({most_items['items']} items)")
    print(f"Rarest items: {', '.join(r for r in rarest_items)}")


def give_consumable(giver: dict, receiver: dict, item: str, n: int)-> None:
    """
        Take from giver n item and give to receiver. Update both player dictionaries.

        :param giver: player consumables that will give items
        :param receiver: player consumables that will receive items
        :param item: item key
        :param n: amount of items to give
    """

    if item not in receiver:
        receiver[item] = dict(giver[item])
        receiver[item]["qty"] = n
    else:
        receiver[item]["qty"] += n
    giver[item]["qty"] -= n    
    print("Transaction successfull!")


def get_inventory_report(players: dict, player_name: str, verbose=True)-> dict:
    """
        Print inventory report
            
        :param player_inventory: Player inventory
    """
    
    player_inventory_categories = players.get(player_name)["inventory"]
    
    weapon_analytics = get_category_analytics(player_inventory_categories, "weapon")
    consumable_analytics = get_category_analytics(player_inventory_categories, "consumable")
    armor_analytics = get_category_analytics(player_inventory_categories, "armor")
    
    weapon_total_items = weapon_analytics["weapon"]["total_items"]
    consumable_total_items = consumable_analytics["consumable"]["total_items"]
    armor_total_items = armor_analytics["armor"]["total_items"]
    item_count = weapon_total_items + consumable_total_items + armor_total_items
    
    weapons_total_gold = weapon_analytics["weapon"]["total_gold"]
    consumable_total_gold = consumable_analytics["consumable"]["total_gold"]
    armor_total_gold = armor_analytics["armor"]["total_gold"]
    inventory_total = weapons_total_gold + consumable_total_gold + armor_total_gold

    weapon_rarest = weapon_analytics["weapon"]["rarest_items"]
    consumable_rarest = consumable_analytics["consumable"]["rarest_items"]
    armor_rarest = armor_analytics["armor"]["rarest_items"]

    total_rarest = {*(weapon_rarest + consumable_rarest + armor_rarest)}
 
    if verbose:
        print(f"==== {player_name} Inventory ===")
        for item in weapon_analytics["weapon"]["items"]:
            for k,v in item.items():
                rarity = v["rarity"]
                qty = v["qty"]
                gold = v["gold"]
                item_value = qty * gold
                print(f"{k} (weapon, {rarity}): {qty}x @ {gold} each = {item_value}")
        for item in consumable_analytics["consumable"]["items"]:
            for k,v in item.items():
                rarity = v["rarity"]
                qty = v["qty"]
                gold = v["gold"]
                item_value = qty * gold
                print(f"{k} (consumable, {rarity}): {qty}x @ {gold} each = {item_value}")
        for item in armor_analytics["armor"]["items"]:
            for k,v in item.items():
                rarity = v["rarity"]
                qty = v["qty"]
                gold = v["gold"]
                item_value = qty * gold
                print(f"{k} (armor, {rarity}): {qty}x @ {gold} each = {item_value}")
        print()
        print(f"Inventory value: {inventory_total} gold")
        print(f"Item count: {item_count}")
        print(f"Categories: weapon({weapon_total_items}), consumable({consumable_total_items}), armor({armor_total_items}))")
    return {"name": player_name, "total_gold": inventory_total, "total_items": item_count, "total_rarest": total_rarest}

def add_inventory(inventory: dict, item_names: list, items: dict)-> dict:
    """
        Iterate list item names, search for name as key in items and add/update to inventory.
        
        :param inventory: Player inventory
        :param item_names: Item names
        :param items: Global items
        :return: 'inventory' updated.
    """

    for name in item_names:
        if name in inventory:
            inventory[name]["qty"] += 1
        else:
            inventory[name] = dict(items[name])
            inventory[name]["qty"] = 1    
    return inventory


def add_player(name: str)-> dict:
    """ Return default player inventory dictionary """

    return {
        name: {
            "inventory": {
                "weapon": {},
                "consumable": {},
                "armor": {}
            }
        }
    }


def main():
    items = {
        "sword": {"rarity": "rare", "gold": 500},
        "potion": {"rarity": "common", "gold": 50},
        "shield": {"rarity": "uncommon", "gold": 200},
        "magic_ring": {"rarity": "rare", "gold": 500}
    }
    print("=== Player Inventory System ===\n")
    players = dict()
    players.update(add_player("Alice"))
    add_inventory(players["Alice"]["inventory"]["consumable"], ["potion", "potion", "potion", "potion", "potion"], items)
    add_inventory(players["Alice"]["inventory"]["weapon"], ["sword"], items)
    add_inventory(players["Alice"]["inventory"]["armor"], ["shield"], items)
    players.update(add_player("Bob"))
    add_inventory(players["Bob"]["inventory"]["armor"], ["shield"], items)
    add_inventory(players["Bob"]["inventory"]["weapon"], ["magic_ring"], items)
    get_inventory_report(players, "Alice")
    alice_consumables = players["Alice"]["inventory"]["consumable"]
    bob_consumables = players["Bob"]["inventory"]["consumable"]
    print()
    print("=== Transaction: Alice gives Bob 2 potions ===")
    give_consumable(alice_consumables, bob_consumables, "potion", 2)
    print()
    print("=== Updated Inventories ===")
    print(f"Alice potions: {alice_consumables['potion']['qty']}")
    print(f"Bob potions: {bob_consumables['potion']['qty']}")
    print()
    get_gen_inventory_analytics(players)
    return 0


if __name__ == "__main__":
    main()