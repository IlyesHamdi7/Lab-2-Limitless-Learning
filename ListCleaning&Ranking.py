def clean_and_rank(numbers):
    """
    Takes a list of numbers (possibly with duplicates and negatives),
    removes negatives and duplicates, then returns the list sorted
    in descending order with rankings.
    """
    cleaned = list(set([n for n in numbers if n >= 0]))
    ranked = sorted(cleaned, reverse=True)
 
    print("=== List Cleaning and Ranking ===")
    print(f"Original  : {numbers}")
    print(f"Cleaned   : {cleaned}")
    print("Ranked List:")
    for i, val in enumerate(ranked, start=1):
        print(f"  Rank {i}: {val}")
    print()
 
    return ranked
 
 
# Test C2
clean_and_rank([5, -3, 8, 5, 2, -1, 8, 10, 0, 2])
clean_and_rank([100, -50, 75, 75, 20, -10, 20])
 
