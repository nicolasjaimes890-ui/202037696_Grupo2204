"""Pruebas de comportamiento de los módulos."""

import unittest

from control_gas import controlar_presion
from presion_hidraulica import optimizado, original
from registros_sdm630 import consultar_registro


class TestProyecto(unittest.TestCase):
    def test_gas(self):
        self.assertEqual(controlar_presion(6.0), [(6.0, 'Abortar')])
        self.assertEqual(controlar_presion(2.0)[0][1], 'Flujo normal')
        self.assertEqual(controlar_presion(4.5)[0][1], 'Flujo normal')
        self.assertEqual(controlar_presion(4.6)[0][1], 'Abrir escape')

    def test_registros(self):
        self.assertEqual(consultar_registro('0x00')['phase'], 'L1')
        self.assertIsNone(consultar_registro('0x99'))

    def test_presion(self):
        for lectura in (4.9, 5.0, 5.1):
            self.assertEqual(original([1.0], lectura),
                             optimizado([1.0], lectura))


if __name__ == '__main__':
    unittest.main()
