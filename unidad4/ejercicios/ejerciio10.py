import unittest
"""covertir grados celcius a farenheit"""
def celsius_a_fahrenheir(celsiu):
    return celsiu * 9 / 5 + 32
class PruebaTemperatura(unittest.TestCase):
    def test_cero_grados(self):
        self.assertEqual(celsius_a_fahrenheir(0), 32)
    def test_temperatura_decimal(self):
        self.assertAlmostEqual(celsius_a_fahrenheir(37.2),98.96)