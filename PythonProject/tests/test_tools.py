import unittest
from tools import ping, derivative
class HelloTests(unittest.TestCase):
    def test_hello(self):
        self.assertEqual(ping(), "pong")
class DerivativeTests(unittest.TestCase):
    def test_polynomial(self):
        self.assertEqual(derivative("x**3 - 3*x**2 + 2"), "3*x**2 - 6*x")