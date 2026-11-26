import unittest
import rectangle
import square
import triangle
import circle
class RectangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)
    def test_square_mul(self):
        res = rectangle.area(10, 5)
        self.assertEqual(res, 50)
    def test_zero_per(self):
        res = rectangle.perimeter(10, 2)
        self.assertEqual(res, 24)
class SquareTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = square.area(0)
        self.assertEqual(res, 0)
    def test_square_mul(self):
        res = square.area(10)
        self.assertEqual(res, 100)
    def test_zero_per(self):
        res = square.perimeter(10)
        self.assertEqual(res, 40)
class TriangleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = triangle.area(4, 0)
        self.assertEqual(res, 0)
    def test_square_mul(self):
        res = triangle.area(4, 3)
        self.assertEqual(res, 6)
    def test_zero_per(self):
        res = triangle.perimeter(4, 5, 3)
        self.assertEqual(res, 12)
class CircleTestCase(unittest.TestCase):
    def test_zero_mul(self):
        res = circle.area(0)
        self.assertEqual(res, 0)
    def test_square_mul(self):
        res = circle.area(2)
        self.assertAlmostEqual(res, 12.56637, places=5)
    def test_zero_per(self):
        res = circle.perimeter(4)
        self.assertAlmostEqual(res, 25.13274, places=5)