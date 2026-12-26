
import csv
from statistics import mean, median, stdev

# =================================
# STUDENT PERFORMANCE ANALYZER
# =================================

students = [
    {"name": "Ravi", "marks": [80, 75, 90]},
    {"name": "John", "marks": [65, 70, 60]},
    {"name": "Sarah", "marks": [95, 88, 92]},
    {"name": "David", "marks": [40, 55, 48]},
    {"name": "Amal", "marks": [85, 90, 80]}
]

PASS_MARK = 50

# Calculate average
def calculate_average(marks):
    return mean(marks)

# Assign grade
def calculate_grade(average):
    if average >= 85:
        return "A"
    elif average >= 70:
        return "B"
    elif average >= 55:
        return "C"
    elif average >= PASS_MARK:
        return "S"
    else:
        return "F"

# Analyze student data
def analyze_students(data):
    results = []

    for student in data:
        avg = calculate_average(student["marks"])

        results.append({
            "name": student["name"],
            "average": avg,
            "grade": calculate_grade(avg),
            "status": "Pass" if avg >= PASS_MARK else "Fail"
        })

    return results

# Display report
def display_report(results):
    print("\nSTUDENT PERFORMANCE REPORT")
    print("=" * 45)

    for student in results:
        print(
            f'{student["name"]:10} '
            f'Average: {student["average"]:.2f} '
            f'Grade: {student["grade"]} '
            f'Status: {student["status"]}'
        )

# Statistical analysis
def statistical_analysis(data, results):
    averages = [s["average"] for s in results]

    passed = sum(
        1 for s in results if s["status"] == "Pass"
    )

    print("\nSTATISTICAL ANALYSIS")
    print("=" * 45)
    print("Total students:", len(data))
    print("Mean average:", round(mean(averages), 2))
    print("Median average:", round(median(averages), 2))
    print("Highest average:", max(averages))
    print("Lowest average:", min(averages))
    print("Pass percentage:", round(passed / len(data) * 100, 2), "%")

    if len(averages) > 1:
        print("Standard deviation:", round(stdev(averages), 2))

# Rank students
def rank_students(results):
    print("\nSTUDENT RANKING")
    print("=" * 45)

    ranked = sorted(
        results,
        key=lambda s: s["average"],
        reverse=True
    )

    for position, student in enumerate(ranked, start=1):
        print(
            f'{position}. {student["name"]} '
            f'- {student["average"]:.2f}'
        )

# Search student
def search_student(results, name):
    for student in results:
        if student["name"].lower() == name.lower():
            return student
    return None

# Export CSV report
def export_report(results):
    with open("student_report.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=["name", "average", "grade", "status"]
        )

        writer.writeheader()
        writer.writerows(results)

    print("\nReport exported successfully!")

# Main program
def main():
    results = analyze_students(students)

    display_report(results)
    statistical_analysis(students, results)
    rank_students(results)

    name = input("\nEnter student name to search: ")
    student = search_student(results, name)

    if student:
        print("Student found:", student)
    else:
        print("Student not found.")

    export_report(results)

if __name__ == "__main__":
    main()
