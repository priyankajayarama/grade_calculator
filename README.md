# Student Grade Calculator

> Week 2 Project — Control Flow & Data Structures

## Project Description

A comprehensive grade calculator that processes multiple students' marks across three subjects (Math, Science, English), assigns letter grades with personalized comments, and provides detailed class statistics. The program features a menu-driven interface, full input validation, color-coded output, search functionality, and the ability to save results to a file.

## What I Learned

- **Conditional Logic** — using `if`/`elif`/`else` to assign grades based on marks ranges.
- **Comparison Operators** — `>=`, `<=` to define grade boundaries.
- **Lists** — storing student records as a list of dictionaries; using `min()`, `max()`, and list comprehensions to compute statistics.
- **For Loops** — iterating over students to collect data and display results.
- **While Loops** — driving the menu and validating user input until correct.
- **Error Handling** — `try`/`except ValueError` to catch invalid numeric input gracefully.
- **Functions** — splitting the program into single-purpose, reusable functions.

## Features

- ✅ Processes any number of students
- ✅ Calculates grades using a custom A–F grading scale
- ✅ Provides personalized comments for each grade
- ✅ Class statistics: total, average, highest, lowest, grade distribution
- ✅ Color-coded grades in the terminal (green=A, cyan=B, blue=C, yellow=D, red=F)
- ✅ Formatted table output for results
- ✅ Input validation for all user input (names, marks, menu choices)
- ✅ Error handling with `try`/`except`
- ✅ Search students by name (case-insensitive partial match)
- ✅ Save results to a text file
- ✅ Menu-driven interface
- ✅ Graceful handling of `Ctrl+C` interruption

## How to Run

```bash
# Navigate to the project folder
cd week2-grade-calculator

# Run the program
python grade_calculator.py

# Run with the provided test data
python grade_calculator.py < test_students.txt
```

> Requires Python 3.6 or later. No external libraries needed.

## Grading System

| Grade | Range  | Comment                                  |
| ----- | ------ | ---------------------------------------- |
| A     | 90–100 | Excellent! Keep up the great work!       |
| B     | 80–89  | Very Good! You're doing well.            |
| C     | 70–79  | Good. Room for improvement.              |
| D     | 60–69  | Needs Improvement. Please study more.    |
| F     | 0–59   | Failed. Please seek help from teacher.   |

## Code Structure

```
week2-grade-calculator/
├── grade_calculator.py     # Main program
├── test_students.txt       # Sample input for automated testing
├── results_sample.txt      # Sample output saved by the program
├── README.md               # This file
└── .gitignore              # Files Git should ignore
```

### Key Functions

| Function              | Purpose                                                 |
| --------------------- | ------------------------------------------------------- |
| `calculate_grade()`   | Returns grade letter and comment for a given average    |
| `get_valid_number()`  | Reads a number in a given range, looping until valid    |
| `get_valid_int()`     | Reads a positive integer, looping until valid           |
| `collect_students()`  | Gathers data for all students into a list of dicts      |
| `display_results()`   | Prints the formatted, color-coded results table         |
| `display_statistics()`| Prints class statistics and grade distribution          |
| `search_student()`    | Finds students by partial name match                    |
| `save_to_file()`      | Writes results and statistics to a `.txt` file          |
| `main()`              | Runs the menu loop                                      |

## Sample Output

```
============================================================
                      RESULTS SUMMARY
============================================================
Name                 |  Math |   Sci |   Eng |   Avg | Grade | Comment
------------------------------------------------------------------------------------------
John Smith           |  85.0 |  92.0 |  88.0 |  88.3 |   B   | Very Good! You're doing well.
Sarah Johnson        |  78.0 |  81.0 |  85.0 |  81.3 |   B   | Very Good! You're doing well.
Mike Brown           |  95.0 |  98.0 |  92.0 |  95.0 |   A   | Excellent! Keep up the great work!

============================================================
                      CLASS STATISTICS
============================================================
Total Students:  3
Class Average:   88.2
Highest Average: 95.0 (Mike Brown)
Lowest Average:  81.3 (Sarah Johnson)

Grade Distribution:
  A:   1  █
  B:   2  ██
  C:   0
  D:   0
  F:   0
```

## Challenges & Solutions

**Challenge:** Validating numeric marks while still allowing decimals.
**Solution:** Used `float(input())` inside a `try`/`except ValueError`, plus a range check, all wrapped in a `while True` loop.

**Challenge:** Producing a clean, aligned results table.
**Solution:** Used Python's f-string format specifiers (`:<20`, `:>5.1f`, `:^5`) for consistent column widths.

**Challenge:** Tracking which student had the highest/lowest average.
**Solution:** Used `max(results, key=lambda r: r["average"])` so the whole record (name + score) is returned together.

**Challenge:** Handling unexpected exits like Ctrl+C.
**Solution:** Wrapped `main()` in a `try`/`except KeyboardInterrupt` for a friendly goodbye message.

## Quality Standards Checklist

- [x] Clear project overview and goals
- [x] Step-by-step setup instructions
- [x] Well-organized code with clear file hierarchy
- [x] Sample output included
- [x] Explanation of algorithms and data structures
- [x] Test input file included for evidence of testing
