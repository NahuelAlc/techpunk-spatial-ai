import unittest
from random import Random
from experimentos.profundidad import escena, medir


class Experimento(unittest.TestCase):
    def test_pares(self):
        pixeles = escena(Random(42), 1.0, 0.15)
        self.assertEqual(len(pixeles), 100)
        self.assertEqual(sum(p > 1.4 for p in pixeles), 15)

    def test_repetible(self):
        self.assertEqual(list(medir(3, 5)), list(medir(3, 5)))

    def test_limites_del_modelo(self):
        datos = {p: (a, b) for _, _, p, a, b in medir()}
        self.assertLess(datos[0][0], datos[0][1])
        self.assertLess(datos[15][1], datos[15][0])
        self.assertGreater(datos[60][1], datos[60][0])
