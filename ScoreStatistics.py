def score_statistics(scores):
    """Takes a list of scores and returns statistics:
    highest, lowest, average, and count of passing scores (>= 50).
    """
    if not scores:
        print("No scores provided.")
        return
 
    highest = max(scores)
    lowest = min(scores)
    average = sum(scores) / len(scores)
    passing = len([s for s in scores if s >= 50])
 
    print("=== Score Statistics ===")
    print(f"Scores      : {scores}")
    print(f"Highest     : {highest}")
    print(f"Lowest      : {lowest}")
    print(f"Average     : {average:.2f}")
    print(f"Passing (>=50): {passing}")
    print()
 
    return highest, lowest, average, passing
 
 

score_statistics([85, 42, 90, 55, 73, 30, 68])
score_statistics([100, 50, 20, 75, 60])
 
 
