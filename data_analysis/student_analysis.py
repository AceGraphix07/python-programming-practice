students = {
    "Collins": [85, 90, 78],
    "David": [65, 72, 80],
    "Sarah": [92, 88, 95],
    "John": [40, 55, 48]
}


def analyze_students(students):
    if not students:
        raise ValueError("Student records cannot be empty")

    student_average = {}
    student_grade = {}

    class_total = 0
    highest_average = None
    highest_student = None

    for student, scores in students.items():
        if not scores:
            raise ValueError(f"{student} has no recorded scores")

        score_total = 0

        for score in scores:
            score_total += score

        score_average = score_total / len(scores)
        student_average[student] = score_average

        if score_average >= 80:
            grade = "A"
        elif score_average >= 70:
            grade = "B"
        elif score_average >= 60:
            grade = "C"
        elif score_average >= 50:
            grade = "D"
        else:
            grade = "F"

        student_grade[student] = grade

        if highest_average is None or score_average > highest_average:
            highest_average = score_average
            highest_student = student

        class_total += score_average

    class_average = class_total / len(student_average)

    return {
        "averages": student_average,
        "grades": student_grade,
        "highest_student": highest_student,
        "highest_average": highest_average,
        "class_average": class_average
    }


def display_report(results, pupil):
    averages = results["averages"]
    grades = results["grades"]

    if pupil not in averages:
        print(f"No records found for {pupil}.")
        return

    if pupil == results["highest_student"]:
        print(
            f"{pupil}, your average score is {averages[pupil]:.2f}.\n"
            f"Your grade is {grades[pupil]}.\n"
            "You're the highest in your class!\n"
            f"The class average is {results['class_average']:.2f}.\n"
        )

    else:
        print(
            f"{pupil}, your average score is {averages[pupil]:.2f}.\n"
            f"Your grade is {grades[pupil]}.\n"
            f"The highest in your class is "
            f"{results['highest_student']} with an average of "
            f"{results['highest_average']:.2f}.\n"
            f"The class average is {results['class_average']:.2f}.\n"
        )


# Testing
results = analyze_students(students)

display_report(results, "Sarah")
display_report(results, "Collins")