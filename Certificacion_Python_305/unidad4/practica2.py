"""Pruebas unitarias"""
import unittest
def suma(a, b):
    return a + b
def resta(a, b):
    return a - b
def multiplicacion(a, b):
    return a * b
def division(a, b):
    return a / b
class PruebaOperaciones(unittest.TestCase):
    def test_suma(self):
        self.assertEqual(suma(5, 3), 8)

    def test_resta(self):
        self.assertEqual(resta(5, 3), 2)

    def test_multiplicacion(self):
        self.assertEqual(multiplicacion(5, 3), 15)
        
    def test_division(self):
        self.assertEqual(division(6, 3), 2)
def main():
    unittest.main()

if __name__ == "_main_":
    main()