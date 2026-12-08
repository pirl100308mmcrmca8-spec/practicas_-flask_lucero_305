"""pruebas unitarias"""
import unittest
def precio(cantidad):
    if cantidad<0:
        raise ValueError("cantidad negativa")
class pruebaprecio(unittest.TestCase):
    def test_compra(self):
        self.assertEqual(precio(3).75)
        def test_cantidad_negativa(self):
            with self.assertraises(ValueError)
            precio(-1)

if __name__ == "_main_":
    unittest.main()