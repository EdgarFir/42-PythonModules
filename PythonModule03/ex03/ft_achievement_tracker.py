"""
    Sets are collections that doesn't have duplicated values and are unordered.
    set.intersection(set1, set2, ..): Return a set of values with similarity in all sets compared.
    set.difference(): Return a set that contains the item that only exist in one set and not in all compared.
"""

def print_player_achievements(name: str, achievements: set):
    print(f"Player {name} achievements: {achievements}")


def get_rare_achievements(players_achvms: list[set])-> set:
    """ 
        Iterate players, add their rare achivement, if they got one into a new tuple and return it

        :param: all_achievements: A tuple will all possible achievements
        :param: players_achvms: A list of tuples will players achievements  

        :return:
            A set with all players exclusive achivements
    """

    rare_achievements = set()
    for achvms in players_achvms:
        rare_achievements = rare_achievements.union(achvms.difference(*(a for a in players_achvms if a != achvms)))
    return rare_achievements


def main():
    alice_achvmts = {"first_kill", "level_10", "treasure_hunter", "speed_demon"}
    bob_achvmts = {"first_kill", "level_10", "boss_slayer", "collector"}
    charlie_achvmts = {"level_10", "treasure_hunter", "boss_slayer", "speed_demon", "perfectionist"}

    print("=== Achievement Tracker System ===\n")
    print_player_achievements("alice", alice_achvmts)
    print_player_achievements("bob", bob_achvmts)
    print_player_achievements("charlie", charlie_achvmts)
    print()
    print("=== Achievement Analytics ===\n")
    unique_achvmts = set().union(alice_achvmts, bob_achvmts, charlie_achvmts)
    print(f"All unique achievements: {unique_achvmts}")
    print(f"Total unique achievements: {len(unique_achvmts)}")
    common_achvm = unique_achvmts.intersection(alice_achvmts, bob_achvmts, charlie_achvmts)
    print(f"Common to all players: {common_achvm}")
    print(f"Rare achievements (1 player): {get_rare_achievements([alice_achvmts, bob_achvmts, charlie_achvmts])}")
    print(f"Alice vs Bob common: {alice_achvmts.intersection(bob_achvmts)}")
    print(f"Alice unique: {alice_achvmts.difference(bob_achvmts)}")
    print(f"Bob unique: {bob_achvmts.difference(alice_achvmts)}")
    return 0

if __name__ == "__main__":
    main()