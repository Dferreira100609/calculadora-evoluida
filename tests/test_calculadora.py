"""Testes unitários das operações da calculadora."""

import unittest

from src import calculadora


class TestCalculadora(unittest.TestCase):
    def test_somar(self):
        self.assertEqual(calculadora.somar(4, 6), 10)

    def test_subtrair(self):
        self.assertEqual(calculadora.subtrair(10, 3), 7)

    def test_multiplicar(self):
        self.assertEqual(calculadora.multiplicar(4, 5), 20)

    def test_dividir(self):
        self.assertEqual(calculadora.dividir(9, 3), 3)

    def test_divisao_por_zero_gera_erro(self):
        with self.assertRaises(ValueError):
            calculadora.dividir(10, 0)

    def test_potencia(self):
        self.assertEqual(calculadora.potencia(2, 3), 8)

    def test_raiz_quadrada(self):
        self.assertEqual(calculadora.raiz_quadrada(9), 3)

    def test_raiz_de_numero_negativo_gera_erro(self):
        with self.assertRaises(ValueError):
            calculadora.raiz_quadrada(-1)

    def test_porcentagem(self):
        self.assertEqual(calculadora.porcentagem(100, 10), 10)

    def test_media(self):
        self.assertEqual(calculadora.calcular_media(6, 8), 7)

    def test_media_sem_valores_gera_erro(self):
        with self.assertRaises(ValueError):
            calculadora.calcular_media()

    def test_tipo_invalido_gera_erro(self):
        with self.assertRaises(TypeError):
            calculadora.somar("4", 2)

    def test_resto_divisao(self):
        self.assertEqual(calculadora.resto_divisao(10, 3), 1)

    def test_resto_divisao_exata(self):
        self.assertEqual(calculadora.resto_divisao(10, 5), 0)

    def test_resto_divisao_por_zero(self):
        with self.assertRaises(ValueError):
            calculadora.resto_divisao(10, 0)


if __name__ == "__main__":
    unittest.main()
