import unittest


# ============================================================
# MILESTONE 1 & 2
# Base Student Class
# ============================================================

class Student:
    def __init__(self, name, student_id):
        self.name = name
        self.student_id = student_id

        # Private grades attribute
        self.__grades = []

    # --------------------------------------------------------
    # MILESTONE 3: 
    # --------------------------------------------------------
    def get_grades(self):
        return self.__grades.copy()

    def add_grades(self, grade):
        if 0 <= grade <= 100:
            self.__grades.append(grade)
        else:
            raise ValueError("Grade must be between 0 and 100.")

    def calculate_grade(self, grade):
        if 0 <= grade <= 100:
            if grade >= 90:
                return "A"
            elif grade >= 80:
                return "B"
            elif grade >= 70:
                return "C"
            elif grade >= 60:
                return "D"
            else:
                return "F"
        else:
            raise ValueError("Grade must be between 0 and 100.")

    def calculate_average(self):
        if len(self.__grades) == 0:
            return 0

        return sum(self.__grades) / len(self.__grades)

    def display_info(self):
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Grades:", self.get_grades())
        print("Average:", self.calculate_average())


# ============================================================
# MILESTONE 4
# ============================================================

class UndergraduateStudent(Student):
    def __init__(self, name, student_id, major):
        super().__init__(name, student_id)
        self.major = major

    # Override display_info()
    def display_info(self):
        print("----- Undergraduate Student -----")
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Major:", self.major)
        print("Grades:", self.get_grades())
        print("Average:", self.calculate_average())



class GraduateStudent(Student):
    def __init__(self, name, student_id, program_title):
        super().__init__(name, student_id)
        self.program_title = program_title

    # Override display_info()
    def display_info(self):
        print("----- Graduate Student -----")
        print("Name:", self.name)
        print("Student ID:", self.student_id)
        print("Program Title:", self.program_title)
        print("Grades:", self.get_grades())
        print("Average:", self.calculate_average())

# ============================================================
# MILESTONE 5
# ============================================================

object1= UndergraduateStudent("Omar Ali","U1001","Electrical Engineering")
object1.add_grades(78)
object1.add_grades(85)
object1.add_grades(69)
object1.display_info()

object2= GraduateStudent("Mohamed wael","U1004","AI Engineering")
object2.add_grades(90)
object2.add_grades(99)
object2.add_grades(91)
object2.display_info()

# ============================================================
# MILESTONE 6
# Bubble Sort
# ============================================================

def Grades_sort(students):
    # Bubble sort according to average grade
    n = len(students)

    for i in range(n - 1):
        for j in range(n - i - 1):

            if students[j].calculate_average() > students[j + 1].calculate_average():

                # Swap students
                students[j], students[j + 1] = students[j + 1], students[j]

    # Display sorted students
    print("\n===== Students Sorted by Average =====")

    for student in students:
        student.display_info()
        print()


# ============================================================
# MILESTONE 7
# File Handling
# ============================================================

def save_students(students):
    for student in students:

        filename = student.student_id + ".txt"

        try:
            with open(filename, "w") as file:

                file.write("Name: " + student.name + "\n")
                file.write("Student ID: " + student.student_id + "\n")

                if isinstance(student, UndergraduateStudent):
                    file.write("Type: Undergraduate Student\n")
                    file.write("Major: " + student.major + "\n")

                elif isinstance(student, GraduateStudent):
                    file.write("Type: Graduate Student\n")
                    file.write("Program Title: " + student.program_title + "\n")

                file.write("Grades: " + str(student.get_grades()) + "\n")
                file.write("Average: " + str(student.calculate_average()) + "\n")

            print("Student saved to:", filename)

        except IOError:
            print("Error: Could not save student information.")


def read_students(filename):
    try:
        with open(filename, "r") as file:
            information = file.read()

        print("\n===== Student Information =====")
        print(information)

        return information

    except FileNotFoundError:
        print("Error: File does not exist.")
        return None

    except IOError:
        print("Error: Could not read the file.")
        return None


# ============================================================
# MILESTONE 8
# UNIT TESTING
# ============================================================

#import unittest

class TestStudent(unittest.TestCase):

    # Test valid grades and average
    def test_valid_grades_average(self):
        student = Student("Ahmed", "1001")

        student.add_grades(80)
        student.add_grades(90)
        student.add_grades(100)

        self.assertEqual(student.calculate_average(), 90)

    # Test invalid grade
    def test_invalid_grade(self):
        student = Student("Ahmed", "1001")

        with self.assertRaises(ValueError):
            student.add_grades(105)

        with self.assertRaises(ValueError):
            student.add_grades(-5)

    # Test student with no grades
    def test_no_grades(self):
        student = Student("Ahmed", "1001")

        self.assertEqual(student.calculate_average(), 0)
        self.assertEqual(student.get_grades(), [])

    # Test file reading
    def test_read_file(self):
        student = Student("Ahmed", "1001")
        student.add_grades(80)
        student.add_grades(90)

        save_students([student])

        information = read_students("1001.txt")

        self.assertIsNotNone(information)
        self.assertIn("Ahmed", information)
        self.assertIn("80", information)
        self.assertIn("90", information)

    # Test missing file
    def test_missing_file(self):
        information = read_students("file_that_does_not_exist.txt")

        # The program should not crash
        self.assertIsNone(information)
    # unittest.main()

# ============================================================
# MAIN PROGRAM
# ============================================================

if __name__ == "__main__":

    # --------------------------------------------------------
    # MILESTONE 5
    # Create one UndergraduateStudent
    # --------------------------------------------------------

    undergraduate = UndergraduateStudent(
        "Ahmed",
        "1001",
        "Computer Engineering"
    )

    # Add three grades
    undergraduate.add_grades(85)
    undergraduate.add_grades(90)
    undergraduate.add_grades(95)

    # --------------------------------------------------------
    # Create one GraduateStudent
    # --------------------------------------------------------

    graduate = GraduateStudent(
        "Mohamed",
        "1002",
        "Artificial Intelligence"
    )

    # Add three grades
    graduate.add_grades(75)
    graduate.add_grades(80)
    graduate.add_grades(85)

    # --------------------------------------------------------
    # Display grades and average
    # --------------------------------------------------------

    print("===== Undergraduate Student =====")
    print("Grades:", undergraduate.get_grades())
    print("Average:", undergraduate.calculate_average())
    print()

    print("===== Graduate Student =====")
    print("Grades:", graduate.get_grades())
    print("Average:", graduate.calculate_average())
    print()

    # --------------------------------------------------------
    # MILESTONE 6
    # Create student list and sort
    # --------------------------------------------------------

    students = [undergraduate, graduate]

    Grades_sort(students)

    # --------------------------------------------------------
    # MILESTONE 7
    # Save student information
    # --------------------------------------------------------

    print("===== Saving Students =====")
    save_students(students)

    # --------------------------------------------------------
    # Read student information
    # --------------------------------------------------------

    print("\n===== Reading Student File =====")
    read_students("1001.txt")

    # --------------------------------------------------------
    # MILESTONE 8
    # Run unit tests
    # --------------------------------------------------------

    print("\n===== Running Unit Tests =====")

    unittest.main()
