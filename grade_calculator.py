# Student Grade Calculator
# Week 2 Project - Control Flow & Data Structures
#
# A comprehensive grade calculator that processes multiple students' marks,
# calculates grades with personalized comments, stores results, and provides
# class statistics with a menu-driven interface.

import os

# ANSI color codes for terminal output
class Color:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    GREEN = "\033[92m"
    BLUE = "\033[94m"
    YELLOW = "\033[93m"
    RED = "\033[91m"
    CYAN = "\033[96m"
    MAGENTA = "\033[95m"


# ---------- GRADING LOGIC ----------

def calculate_grade(average):
    """Return (grade letter, comment) based on average marks.

    Grading scale:
        A: 90-100  B: 80-89  C: 70-79  D: 60-69  F: below 60
    """
    if average >= 90:
        return "A", "Excellent! Keep up the great work!"
    elif average >= 80:
        return "B", "Very Good! You're doing well."
    elif average >= 70:
        return "C", "Good. Room for improvement."
    elif average >= 60:
        return "D", "Needs Improvement. Please study more."
    else:
        return "F", "Failed. Please seek help from teacher."


def grade_color(grade):
    """Return the ANSI color code that matches a grade letter."""
    return {
        "A": Color.GREEN,
        "B": Color.CYAN,
        "C": Color.BLUE,
        "D": Color.YELLOW,
        "F": Color.RED,
    }.get(grade, Color.RESET)


# ---------- INPUT VALIDATION ----------

def get_valid_number(prompt, min_val=0, max_val=100):
    """Repeatedly prompt until the user enters a number in [min_val, max_val]."""
    while True:
        try:
            value = float(input(prompt))
            if min_val <= value <= max_val:
                return value
            print(f"  ⚠  Please enter a number between {min_val} and {max_val}.")
        except ValueError:
            print("  ⚠  Invalid input! Please enter a number.")


def get_valid_int(prompt, min_val=1):
    """Repeatedly prompt until the user enters a whole number >= min_val."""
    while True:
        try:
            value = int(input(prompt))
            if value >= min_val:
                return value
            print(f"  ⚠  Please enter a whole number >= {min_val}.")
        except ValueError:
            print("  ⚠  Invalid input! Please enter a whole number.")


def get_non_empty_string(prompt):
    """Repeatedly prompt until the user enters non-empty text."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("  ⚠  This field cannot be empty.")


# ---------- DATA COLLECTION ----------

def collect_students():
    """Collect student data and return a list of result dictionaries."""
    print()
    num_students = get_valid_int("Enter number of students: ", min_val=1)

    results = []
    for i in range(num_students):
        print(f"\n{Color.BOLD}=== STUDENT {i + 1} ==={Color.RESET}")
        name = get_non_empty_string("Student name: ")

        print("Enter marks (0-100):")
        math = get_valid_number("  Math:    ")
        science = get_valid_number("  Science: ")
        english = get_valid_number("  English: ")

        marks = [math, science, english]
        average = sum(marks) / len(marks)
        grade, comment = calculate_grade(average)

        results.append({
            "name": name,
            "math": math,
            "science": science,
            "english": english,
            "average": average,
            "grade": grade,
            "comment": comment,
        })

    return results


# ---------- DISPLAY ----------

def print_header(title):
    line = "=" * 60
    print(f"\n{Color.BOLD}{line}")
    print(title.center(60))
    print(f"{line}{Color.RESET}")


def display_results(results):
    """Display all student results in a formatted, color-coded table."""
    if not results:
        print("\nNo students to display.")
        return

    print_header("RESULTS SUMMARY")
    print(f"{'Name':<20} | {'Math':>5} | {'Sci':>5} | {'Eng':>5} | "
          f"{'Avg':>5} | {'Grade':^5} | Comment")
    print("-" * 90)

    for r in results:
        c = grade_color(r["grade"])
        print(f"{r['name']:<20} | {r['math']:>5.1f} | {r['science']:>5.1f} | "
              f"{r['english']:>5.1f} | {r['average']:>5.1f} | "
              f"{c}{r['grade']:^5}{Color.RESET} | {r['comment']}")


def display_statistics(results):
    """Compute and print class-wide statistics."""
    if not results:
        print("\nNo data for statistics.")
        return

    averages = [r["average"] for r in results]
    class_avg = sum(averages) / len(averages)
    max_avg = max(averages)
    min_avg = min(averages)

    top_student = max(results, key=lambda r: r["average"])
    bottom_student = min(results, key=lambda r: r["average"])

    # Grade distribution
    distribution = {"A": 0, "B": 0, "C": 0, "D": 0, "F": 0}
    for r in results:
        distribution[r["grade"]] += 1

    print_header("CLASS STATISTICS")
    print(f"Total Students:  {len(results)}")
    print(f"Class Average:   {class_avg:.1f}")
    print(f"Highest Average: {max_avg:.1f} ({top_student['name']})")
    print(f"Lowest Average:  {min_avg:.1f} ({bottom_student['name']})")
    print("\nGrade Distribution:")
    for grade in ["A", "B", "C", "D", "F"]:
        count = distribution[grade]
        bar = "█" * count
        c = grade_color(grade)
        print(f"  {c}{grade}{Color.RESET}: {count:>3}  {c}{bar}{Color.RESET}")


# ---------- SEARCH ----------

def search_student(results):
    """Search for a specific student by name (case-insensitive partial match)."""
    if not results:
        print("\nNo students to search.")
        return

    term = input("Enter name (or part of it) to search: ").strip().lower()
    if not term:
        print("  ⚠  Search term cannot be empty.")
        return

    matches = [r for r in results if term in r["name"].lower()]

    if not matches:
        print(f"\nNo students found matching '{term}'.")
        return

    print(f"\nFound {len(matches)} match(es):")
    print("-" * 60)
    for r in matches:
        c = grade_color(r["grade"])
        print(f"Name:    {r['name']}")
        print(f"  Math:    {r['math']:.1f}")
        print(f"  Science: {r['science']:.1f}")
        print(f"  English: {r['english']:.1f}")
        print(f"  Average: {r['average']:.1f}")
        print(f"  Grade:   {c}{r['grade']}{Color.RESET}  -  {r['comment']}")
        print("-" * 60)


# ---------- FILE OPERATIONS ----------

def save_to_file(results, filename="results_sample.txt"):
    """Save the formatted results and statistics to a text file."""
    if not results:
        print("\nNo data to save.")
        return

    try:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("=" * 60 + "\n")
            f.write("STUDENT GRADE CALCULATOR - RESULTS\n")
            f.write("=" * 60 + "\n\n")

            f.write(f"{'Name':<20} | {'Math':>5} | {'Sci':>5} | {'Eng':>5} | "
                    f"{'Avg':>5} | {'Grade':^5} | Comment\n")
            f.write("-" * 90 + "\n")

            for r in results:
                f.write(f"{r['name']:<20} | {r['math']:>5.1f} | "
                        f"{r['science']:>5.1f} | {r['english']:>5.1f} | "
                        f"{r['average']:>5.1f} | {r['grade']:^5} | "
                        f"{r['comment']}\n")

            averages = [r["average"] for r in results]
            f.write("\n" + "=" * 60 + "\n")
            f.write("CLASS STATISTICS\n")
            f.write("=" * 60 + "\n")
            f.write(f"Total Students:  {len(results)}\n")
            f.write(f"Class Average:   {sum(averages) / len(averages):.1f}\n")
            f.write(f"Highest Average: {max(averages):.1f}\n")
            f.write(f"Lowest Average:  {min(averages):.1f}\n")

        print(f"\n✅  Results saved to '{filename}'")
    except IOError as e:
        print(f"\n⚠  Could not save file: {e}")


# ---------- MENU ----------

def show_menu():
    print(f"\n{Color.BOLD}{'=' * 30}")
    print("MAIN MENU".center(30))
    print(f"{'=' * 30}{Color.RESET}")
    print("1. Enter Student Data")
    print("2. View All Results")
    print("3. View Class Statistics")
    print("4. Search Student")
    print("5. Save Results to File")
    print("6. Exit")
    print("=" * 30)


def main():
    print_header("STUDENT GRADE CALCULATOR")
    print("Welcome! This program calculates grades and statistics ".center(60))
    print("for a class of students.".center(60))

    results = []

    while True:
        show_menu()
        choice = input("Enter your choice (1-6): ").strip()

        if choice == "1":
            results = collect_students()
            print(f"\n✅  Collected data for {len(results)} student(s).")
        elif choice == "2":
            display_results(results)
        elif choice == "3":
            display_statistics(results)
        elif choice == "4":
            search_student(results)
        elif choice == "5":
            save_to_file(results)
        elif choice == "6":
            print_header("Thank you for using the Grade Calculator!")
            break
        else:
            print("  ⚠  Invalid choice. Please enter a number from 1 to 6.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nProgram interrupted by user. Goodbye!")
