import sys

class NegativeNumberError(Exception):
    pass

def get_scores(argv: list) -> list:
    """ 
        Convert args passed by user to integer and ensures that are not negative numbers.

        :raises:
            ValueError, if args contains non numeric values.
            NegativeNumberError, if args contain negative numeric values.
        
        :returns:
            List of scores if no errors found.
    """

    scores = []

    for i in range(len(sys.argv) - 1):
        n = int(sys.argv[i + 1])
        if n < 0:
            raise NegativeNumberError("Error: only positive numbers accepted.")
        scores.append(n)
    return scores


def main():
    """ Start of program and main execution """

    print("=== Player scores analytics ===")
    players = len(sys.argv) - 1
    if not players:
        print("No scores provided. Usage: python3 ft_score_analytics.py <score1> <score2> ...")
        return 1
    scores = []
    try:
        scores = get_scores(sys.argv[1:])
    except ValueError:
        print(f"Error: only numeric values accepted.")
        return 1
    except NegativeNumberError as error:
        print(f"{error}")
        return 1
    total_score = sum(scores)
    average_score = float(total_score) / players
    high_score = max(scores)
    low_score = min(scores)
    score_range = high_score - low_score
    print(f"Scores processed: {scores}")
    print(f"Total players: {players}")
    print(f"Total score: {total_score}")
    print(f"Average score: {average_score}")
    print(f"High score: {high_score}")
    print(f"Low score: {low_score}")
    print(f"Score range: {score_range}")
    return 0

if __name__ == "__main__":
    main()
    