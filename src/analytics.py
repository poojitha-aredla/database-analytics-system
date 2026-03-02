from data_query import fetch_all_students


def calculate_average_scores():
    df = fetch_all_students()

    avg_math = df["math_score"].mean()
    avg_science = df["science_score"].mean()

    print("\nAverage Scores:")
    print(f"Average Math Score: {avg_math:.2f}")
    print(f"Average Science Score: {avg_science:.2f}")


def find_best_attendance():
    df = fetch_all_students()

    best_student = df.loc[df["attendance"].idxmax()]

    print("\nBest Attendance:")
    print(f"Student: {best_student['name']}")
    print(f"Attendance: {best_student['attendance']}%")


if __name__ == "__main__":
    calculate_average_scores()
    find_best_attendance()