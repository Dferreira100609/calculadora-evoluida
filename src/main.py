"""Interface de terminal da Calculadora Evoluída."""

from src import calculadora


def ler_numero(mensagem):
    """Lê um número informado pelo usuário."""
    entrada = input(mensagem).strip().replace(",", ".")
    try:
        return float(entrada)
    except ValueError as erro:
        raise ValueError("Digite um número válido.") from erro


def exibir_menu():
    print("\n=== CALCULADORA EVOLUÍDA ===")
    print("1 - Soma")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Potência")
    print("6 - Raiz quadrada")
    print("7 - Porcentagem")
    print("8 - Média")
    print("0 - Sair")


def executar():
    operacoes = {
        "1": ("Soma", calculadora.somar),
        "2": ("Subtração", calculadora.subtrair),
        "3": ("Multiplicação", calculadora.multiplicar),
        "4": ("Divisão", calculadora.dividir),
        "5": ("Potência", calculadora.potencia),
        "7": ("Porcentagem", calculadora.porcentagem),
    }

    while True:
        exibir_menu()
        opcao = input("Escolha uma opção: ").strip()

        if opcao == "0":
            print("Calculadora encerrada.")
            break

        try:
            if opcao in operacoes:
                nome, funcao = operacoes[opcao]
                primeiro = ler_numero("Informe o primeiro valor: ")
                segundo = ler_numero("Informe o segundo valor: ")
                resultado = funcao(primeiro, segundo)
            elif opcao == "6":
                numero = ler_numero("Informe o número: ")
                resultado = calculadora.raiz_quadrada(numero)
                nome = "Raiz quadrada"
            elif opcao == "8":
                entrada = input("Informe os números separados por espaço: ")
                valores = [float(item.replace(",", ".")) for item in entrada.split()]
                resultado = calculadora.calcular_media(*valores)
                nome = "Média"
            else:
                print("Opção inválida. Tente novamente.")
                continue

            print(f"{nome}: {resultado:g}")
        except (ValueError, TypeError) as erro:
            print(f"Erro: {erro}")


if __name__ == "__main__":
    executar()
