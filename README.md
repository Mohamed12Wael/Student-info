# Student Grade Management System

A Python program that manages student records and grades using Object-Oriented Programming (OOP). It was built for the KH4001ENG Engineering Programming and Applications portfolio at Coventry University.

Repository: https://github.com/Mohamed12Wael/Student-info

---

## 1. System Description

The system stores students, records their grades and calculates their averages. There are two types of student: undergraduate students (who have a major) and graduate students (who have a program title).

**Features**

- Create undergraduate and graduate students.
- Add grades to a student. Grades must be between 0 and 100, otherwise an error is raised.
- Convert a grade into a letter (A, B, C, D or F).
- Calculate a student's average.
- Display a student's information.
- Sort students by average grade using bubble sort.
- Save each student to a text file and read it back, with error handling for missing files.
- Unit tests for the main behaviour.

**Letter grades**

| Grade range | Letter |
|-------------|--------|
| 90 – 100    | A      |
| 80 – 89     | B      |
| 70 – 79     | C      |
| 60 – 69     | D      |
| Below 60    | F      |

---

## 2. Code Breakdown

All the code is in one file, `Student.py`, organised by milestone.

### `Student` class (Milestones 1 and 3)

The base class for all students.

| Member | Description |
|--------|-------------|
| `__init__(name, student_id)` | Stores the name and ID and creates a private list of grades (`__grades`). |
| `get_grades()` | Returns a copy of the grades list. |
| `add_grades(grade)` | Adds a grade if it is between 0 and 100, otherwise raises a `ValueError`. |
| `calculate_grade(grade)` | Returns the letter grade for a number. Raises a `ValueError` if it is outside 0–100. |
| `calculate_average()` | Returns the average grade, or `0` if there are no grades. |
| `display_info()` | Prints the name, ID, grades and average. |

The grades list is private, so grades can only be added through `add_grades()`, which checks that each grade is valid.

### `UndergraduateStudent` class (Milestone 4)

Inherits from `Student` and adds a `major`. It overrides `display_info()` to show the major.

### `GraduateStudent` class (Milestone 4)

Inherits from `Student` and adds a `program_title`. It overrides `display_info()` to show the program title.

### `Grades_sort(students)` (Milestone 6)

Sorts a list of students by average grade (lowest to highest) using bubble sort, then prints each student.

### `save_students(students)` and `read_students(filename)` (Milestone 7)

- `save_students` writes each student to a text file named after their ID (for example `1001.txt`). It catches `IOError` if saving fails.
- `read_students` prints and returns the contents of a file. If the file is missing or cannot be read, it prints an error and returns `None`.

### `TestStudent` class (Milestone 8)

Unit tests using Python's `unittest` module (see Testing).

### Main program (Milestone 9)

The `if __name__ == "__main__":` block creates one undergraduate and one graduate student with three grades each, displays their averages, sorts them, saves them to files, reads one file back and runs the unit tests.

---

## 3. Usage

Requires Python 3 only. No extra libraries are needed.

Run the program from the project folder:

```bash
python Student.py
```

(On Linux or Raspberry Pi use `python3 Student.py`.)

The program prints each student's grades and average, then the students sorted by average, then saves them to `1001.txt` and `1002.txt`, prints the contents of `1001.txt`, and finally runs the unit tests.

Each saved file looks like this:

```
Name: Ahmed
Student ID: 1001
Type: Undergraduate Student
Major: Computer Engineering
Grades: [85, 90, 95]
Average: 90.0
```

---

## 4. Testing

The tests use Python's built-in `unittest` module and are in the `TestStudent` class.

| Test | What it checks | Expected result |
|------|----------------|-----------------|
| `test_valid_grades_average` | Grades 80, 90 and 100 | Average is 90 |
| `test_invalid_grade` | Grades 105 and -5 | `ValueError` is raised |
| `test_no_grades` | A student with no grades | Average is 0 and the list is empty |
| `test_read_file` | Save a student, then read the file | Text contains the name and grades |
| `test_missing_file` | Read a file that does not exist | Returns `None` without crashing |

Running `python Student.py` runs the demonstration and then the tests. To run only the tests:

```bash
python -m unittest Student -v
```

All 5 tests should pass and the output should end with `OK`.

---

## 5. Deployment Instructions

To run the system on a Raspberry Pi:

1. Check that Python 3 is installed:
   ```bash
   python3 --version
   ```
2. Clone the repository:
   ```bash
   git clone https://github.com/Mohamed12Wael/Student-info.git
   ```
3. Go into the folder:
   ```bash
   cd Student-info
   ```
4. Run the program:
   ```bash
   python3 Student.py
   ```

---

## Author

Mohamed Wael
