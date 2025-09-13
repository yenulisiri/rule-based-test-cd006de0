import unittest
from unittest.mock import patch, MagicMock
from io import StringIO
import sys
from main import Calculator, CalculatorUI  # Import actual classes from main.py

class TestCalculator(unittest.TestCase):
    def setUp(self):
        self.calculator = Calculator()

    def test_add_positive_floats(self):
        self.assertEqual(self.calculator.add(2.5, 3.7), 6.2)
        self.assertEqual(self.calculator.getResult(), 6.2)

    def test_add_positive_and_negative_floats(self):
        self.assertEqual(self.calculator.add(5.0, -2.5), 2.5)
        self.assertEqual(self.calculator.getResult(), 2.5)

    def test_subtract_positive_floats(self):
        self.assertEqual(self.calculator.subtract(10.5, 5.2), 5.3)
        self.assertEqual(self.calculator.getResult(), 5.3)

    def test_subtract_negative_floats(self):
        self.assertEqual(self.calculator.subtract(-10.5, -5.2), -5.3)
        self.assertEqual(self.calculator.getResult(), -5.3)

    def test_multiply_positive_floats(self):
        self.assertEqual(self.calculator.multiply(2.5, 4.0), 10.0)
        self.assertEqual(self.calculator.getResult(), 10.0)

    def test_multiply_positive_and_negative_floats(self):
        self.assertEqual(self.calculator.multiply(2.5, -4.0), -10.0)
        self.assertEqual(self.calculator.getResult(), -10.0)

    def test_divide_positive_floats(self):
        self.assertEqual(self.calculator.divide(10.0, 2.0), 5.0)
        self.assertEqual(self.calculator.getResult(), 5.0)

    def test_divide_negative_by_positive_floats(self):
        self.assertEqual(self.calculator.divide(-10.0, 2.0), -5.0)
        self.assertEqual(self.calculator.getResult(), -5.0)

    def test_divide_by_zero_raises_value_error(self):
        with self.assertRaises(ValueError) as context:
            self.calculator.divide(10.0, 0.0)
        self.assertEqual(str(context.exception), "Cannot divide by zero")

    def test_get_result(self):
        self.calculator.add(5.0, 2.0)
        self.assertEqual(self.calculator.getResult(), 7.0)

    def test_clear(self):
        self.calculator.add(5.0, 2.0)
        self.calculator.clear()
        self.assertEqual(self.calculator.getResult(), 0.0)


class TestCalculatorUI(unittest.TestCase):

    def setUp(self):
        self.calculator = Calculator()
        self.ui = CalculatorUI(self.calculator)
        self.held, sys.stdout = sys.stdout, StringIO()

    def tearDown(self):
        sys.stdout = self.held

    @patch('builtins.input', side_effect=['1', '2.5', '3.5', '6'])
    def test_add_operation(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("2.5 + 3.5 = 6.0", output)

    @patch('builtins.input', side_effect=['2', '10.0', '5.0', '6'])
    def test_subtract_operation(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("10.0 - 5.0 = 5.0", output)

    @patch('builtins.input', side_effect=['3', '2.0', '3.0', '6'])
    def test_multiply_operation(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("2.0 * 3.0 = 6.0", output)

    @patch('builtins.input', side_effect=['4', '10.0', '2.0', '6'])
    def test_divide_operation(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("10.0 / 2.0 = 5.0", output)

    @patch('builtins.input', side_effect=['4', '10.0', '0.0', '6'])
    def test_divide_by_zero_error_handling(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Error: Cannot divide by zero", output)

    @patch('builtins.input', side_effect=['5', '6'])
    def test_clear_operation(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Calculator cleared. Result is 0.0", output)

    @patch('builtins.input', side_effect=['7', '6'])
    def test_invalid_choice(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Invalid choice. Please try again.", output)

    @patch('builtins.input', side_effect=['1', 'abc', '2.0', '6'])
    def test_invalid_number_input(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Invalid input. Please enter a floating-point number.", output)

    @patch('builtins.input', side_effect=['6'])
    def test_exit_operation(self, mock_input):
        self.ui.start()
        output = sys.stdout.getvalue().strip()
        self.assertIn("Goodbye!", output)

    def test_show_menu(self):
        self.ui.calculator.add(10, 5)
        self.ui.showMenu()
        output = sys.stdout.getvalue().strip()
        self.assertIn(f"Current Result: {self.ui.calculator.getResult()}", output)
        self.assertIn("1. Add", output)
        self.assertIn("2. Subtract", output)
        self.assertIn("3. Multiply", output)
        self.assertIn("4. Divide", output)
        self.assertIn("5. Clear", output)
        self.assertIn("6. Exit", output)