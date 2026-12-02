"""Funções matemáticas da Calculadora Evoluída."""


def _validar_numero(valor):
    """Garante que o valor recebido seja numérico."""
    if isinstance(valor, bool) or not isinstance(valor, (int, float)):
        raise TypeError("O valor deve ser um número.")


def somar(a, b):
    _validar_numero(a)
    _validar_numero(b)
    return a + b


def subtrair(a, b):
    _validar_numero(a)
    _validar_numero(b)
    return a - b


def multiplicar(a, b):
    _validar_numero(a)
    _validar_numero(b)
    return a * b


def dividir(a, b):
    _validar_numero(a)
    _validar_numero(b)
    if b == 0:
        raise ValueError("Não é possível dividir por zero.")
    return a / b


def resto_divisao(a, b):
    """Retorna o resto da divisão entre dois números."""
    _validar_numero(a)
    _validar_numero(b)
    if b == 0:
        raise ValueError("Não é possível calcular o resto com divisor zero.")
    return a % b
    

def potencia(base, expoente):
    _validar_numero(base)
    _validar_numero(expoente)
    return base ** expoente


def raiz_quadrada(numero):
    _validar_numero(numero)
    if numero < 0:
        raise ValueError("Não existe raiz quadrada real de número negativo.")
    return numero ** 0.5


def porcentagem(valor, percentual):
    _validar_numero(valor)
    _validar_numero(percentual)
    return valor * percentual / 100


def calcular_media(*valores):
    if not valores:
        raise ValueError("Informe pelo menos um número para calcular a média.")
    for valor in valores:
        _validar_numero(valor)
    return sum(valores) / len(valores)
