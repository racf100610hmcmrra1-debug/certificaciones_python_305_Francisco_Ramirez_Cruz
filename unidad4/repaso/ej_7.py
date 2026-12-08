import unittest
from edades import validar_edad

class TestLimitesEdad(unittest.TestCase):

    def test_limites_incluidos(self):
        self.assertEqual(validar_edad(0), 0)
        self.assertEqual(validar_edad(120), 120)

    def test_edad_negativa(self):
        with self.assertRaises(ValueError):
            validar_edad(-1)

    def test_edad_mayor(self):
        with self.assertRaises(ValueError):
            validar_edad(121)

if __name__ == "__main__":
    unittest.main()