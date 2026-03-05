#Task 1 — Processing Student Scores
#The goal is to compute each student’s average score, rounded to 2 decimal places.
def process_scores(students):
    averages = {}
    for name, scores in students.items():
        avg = round(sum(scores) / len(scores), 2)
        averages[name] = avg
    return averages

#Task 2 — Classifying Grade
#This function assigns a letter grade based on the average.
#The grading thresholds are defined inside the function as required.
def classify_grades(averages):
    classified = {}

    # Grade thresholds (defined inside the function)
    A_min = 90
    B_min = 75
    C_min = 60

    for name, avg in averages.items():
        if avg >= A_min:
            grade = "A"
        elif avg >= B_min:
            grade = "B"
        elif avg >= C_min:
            grade = "C"
        else:
            grade = "F"

        classified[name] = (avg, grade)

    return classified

#Task 3 — Generating the Report
#This prints a formatted report and returns the number of students who passed.
def generate_report(classified, passing_avg=70):
    print("===== Student Grade Report =====")

    passed_count = 0

    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        if status == "PASS":
            passed_count += 1

        print(f"{name:<10} | Avg: {avg:<5} | Grade: {grade} | Status: {status}")

    total = len(classified)
    failed = total - passed_count

    print("================================")
    print(f"Total Students : {total}")
    print(f"Passed         : {passed_count}")
    print(f"Failed         : {failed}")

    return passed_count

#Main Program (Putting It All Together

if __name__ == "__main__":
    students = {
        "Alice": [80, 90, 85, 90],
        "Bob": [60, 70, 55, 65],
        "Clara": [95, 100, 90, 100]
    }

    averages = process_scores(students)
    classified = classify_grades(averages)
    generate_report(classified, 60) # passing_avg becomes 60

    averages = process_scores(students)
    classified = classify_grades(averages)
    generate_report(classified) # passing_avg becomes 70 automatically
