
import unittest

def sumar(numero1, numero2):
    return numero1 + numero2

class PruebaSuma(unittest.TestCase):
    def test_sumar(self):
        self.assertEqual(sumar(8, 4), 12)


def resta(numero1, numero2):
    return numero1 - numero2

class PruebaResta(unittest.TestCase):
    def test_resta(self):
        self.assertEqual(resta(8, 4), 4)


def division(numero1, numero2):
    return numero1 / numero2

class PruebaDivision(unittest.TestCase):
    def test_division(self):
        self.assertEqual(division(8, 4), 2)

    def test_division_cero(self):
        with self.assertRaises(ZeroDivisionError):
            division(8, 0)

def multiplicacion(numero1, numero2):
    return numero1 * numero2

class PruebaMultiplicacion(unittest.TestCase):
    def test_multiplicacion(self):
        self.assertEqual(multiplicacion(9, 3), 27)

