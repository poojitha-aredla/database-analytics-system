from database_setup import create_database
from data_query import fetch_all_students, fetch_top_students
from analytics import calculate_average_scores, find_best_attendance


def main():
    print("Setting up database...")
    create_database()

    print("\nFetching all students...")
    print(fetch_all_students())

    print("\nFetching top performing students...")
    print(fetch_top_students())

    calculate_average_scores()
    find_best_attendance()


if __name__ == "__main__":
    main()