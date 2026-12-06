
import unittest
from marks import calculate_total, calculate_average, calculate_grade


class TestStudentMarks(unittest.TestCase):

    def test_total(self):
        self.assertEqual(calculate_total([80, 90, 70]), 240)

    def test_average(self):
        self.assertEqual(calculate_average([80, 90, 70]), 80)

    def test_grade_A(self):
        self.assertEqual(calculate_grade(95), "A")

    def test_grade_B(self):
        self.assertEqual(calculate_grade(85), "B")

    def test_grade_C(self):
        self.assertEqual(calculate_grade(75), "C")

    def test_grade_F(self):
        self.assertEqual(calculate_grade(45), "F")


if __name__ == "__main__":
    unittest.main()
