def analyze_students(students):
    """
    Takes a list of (name, score) tuples and returns:
    - The student with the highest score
    - The student with the lowest score
    - Average score of all students
    - List of students who passed (score >= 50)
    """
    if not students:
        print("No student records provided.")
        return
 
    highest_student = max(students, key=lambda s: s[1])
    lowest_student = min(students, key=lambda s: s[1])
    average = sum(s[1] for s in students) / len(students)
    passed = [s[0] for s in students if s[1] >= 50]
 
    print("=== Student Record Analyzer ===")
    for name, score in students:
        print(f"  {name}: {score}")
    print(f"Top Student : {highest_student[0]} ({highest_student[1]})")
    print(f"Low Student : {lowest_student[0]} ({lowest_student[1]})")
    print(f"Class Average: {average:.2f}")
    print(f"Passed      : {passed}")
    print()
 
    return highest_student, lowest_student, average, passed
 
 
analyze_students([
    ("Alice", 88),
    ("Bob", 45),
    ("Charlie", 72),
    ("Diana", 95),
    ("Eve", 38)
])
analyze_students([
    ("Youssef", 60),
    ("Amina", 49),
    ("Karima", 77),
    ("Omar", 55)
])
