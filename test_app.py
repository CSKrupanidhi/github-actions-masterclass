import unittest
from app import add_numbers, multiply_numbers, welcome_message


class TestApllication(unittest.TestCase):

	def test_add_numbers(self):
		self.assertEqual(add_numbers(10,20), 30)

	def test_multiply_numbers(self):
		self.assertEqual(multiply_numbers(5,4), 20)

	def test_welcome_message(self):
		self.assertEqual(
			welcome_message("Jane"),
			"welcome Jane to Devops!"
		)

if __name__ == "__main__":
	unittest.main()
