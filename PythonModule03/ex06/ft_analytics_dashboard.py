def list_comprehensions(players: list[dict])-> None:
    """
        Show list comprehension
    """

    print("=== List Comprehension Examples ===")
    high_scores = sorted([p["name"] for p in players if p["score"] > 2000])
    scores_doubled = sorted([p["score"] * 2 for p in players])
    active_players = sorted([p["name"] for p in players if p["active"]])
    print(f"High scores (>2000): {high_scores}")
    print(f"Scores doubled: {scores_doubled}")
    print(f"Active players: {active_players}\n")


def dict_comprehensions(players: list[dict])->None:
    """
        Show dict comprehension
    """

    print("=== Dict Comprehension Examples ===")
    scores = dict()
    achievements = dict()
    summary = dict()
    for p in players:
        if p["active"]:
            scores[p["name"]] = p["score"]
            achievements[p["name"]] = p["achievements"]
    print(f"Player scores: {scores}")
    print(f"Achievement counts: {achievements}")
    summary["total_scores"] = sum(p['score'] for p in players if p['active'])
    summary["total_achievements"] = sum(p['achievements'] for p in players if p['active'])
    print(f"Summary: {summary}\n")

def set_comprehensions()->None:
    """
        Show set comprehension
    """

    print("=== List Comprehension Examples ===")
    
    players = [
        {"name": "alice", "achievements": {"first_kill"}},
        {"name": "bob", "achievements": {"level_10"}},
        {"name": "charlie", "achievements": {"level_10", "boss_slayer"}},
        {"name": "diana", "achievements": {"boss_slayer"}}
    ]
    print(f"Unique players: {sorted(set.union(*({p['name']} for p in players)))}")
    print(f"Unique achievements: {set.union(*(p['achievements'] for p in players))}")
    alive_achvms = players[0]["achievements"]
    bob_achvms = players[1]["achievements"]
    charlie_achvms = players[2]["achievements"]
    diana_achvms = players[3]["achievements"]
    print(f"Bob vs Charlie common achievements: {bob_achvms.intersection(charlie_achvms)}")
    print(f"Alice exclusive achievements: {alive_achvms.difference(charlie_achvms, bob_achvms, diana_achvms)}\n")

def main():
    """ Main execute function """

    players = [
        {"name": "alice", "score": 2300, "active": True, "achievements": 5},
        {"name": "bob", "score": 1800, "active": True, "achievements": 3},
        {"name": "charlie", "score": 2150, "active": True, "achievements": 7},
        {"name": "diana", "score": 2050, "active": False, "achievements": 0}
    ]
    list_comprehensions(players)
    dict_comprehensions(players)
    set_comprehensions()
    print("=== Combined Analysis ===")
    print(f"Total players: {len(players)}")
    print(f"Average score: {sum(p['score'] for p in players) / len(players)}")
    top_perfomer = max(players, key=lambda p: p["score"])
    print(
        f"Top performer: {top_perfomer['name']} "
        f"({top_perfomer['score']} points, "
        f"{top_perfomer['achievements']} achievements)"
        )
    return 0

if __name__ == "__main__":
    main()