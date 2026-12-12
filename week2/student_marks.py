"""Week 2 - Objective 2: Student Marks Analysis using lists and loops."""


def analyze_student_marks(names: list[str], marks: list[float]) -> None:
    """Display topper, lowest scorer, class average, and count above average."""
    if len(names) != len(marks) or not names:
        raise ValueError("Names and marks lists must be non-empty and equal length.")

    top_index = 0
    low_index = 0
    total = 0.0

    for i in range(len(marks)):
        total += marks[i]
        if marks[i] > marks[top_index]:
            top_index = i
        if marks[i] < marks[low_index]:
            low_index = i

    average = total / len(marks)
    above_avg_students = [
        (names[i], marks[i]) for i in range(len(marks)) if marks[i] > average
    ]

    print("=== Class Marks Summary (10 Students) ===")
    for name, mark in zip(names, marks):
        print(f"  {name:<12}: {mark:>5.1f}")

    print("\n--- Results ---")
    print(f"Topper             : {names[top_index]} ({marks[top_index]:.1f})")
    print(f"Lowest Scorer      : {names[low_index]} ({marks[low_index]:.1f})")
    print(f"Class Average      : {average:.2f}")
    print(f"Scored Above Avg   : {len(above_avg_students)} students")
    print(
        "Above Avg Students : "
        + ", ".join(f"{name} ({mark:.1f})" for name, mark in above_avg_students)
    )


def main() -> None:
    student_names = [
        "Aarav",
        "Bhavya",
        "Chirag",
        "Diya",
        "Eshan",
        "Farah",
        "Gaurav",
        "Hina",
        "Ishaan",
        "Jiya",
    ]
    student_marks = [88, 74, 95, 62, 79, 91, 54, 83, 68, 76]
    analyze_student_marks(student_names, student_marks)


if __name__ == "__main__":
    main()
