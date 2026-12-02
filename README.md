# Calculadora Evoluída

Projeto integrador em Python: calculadora de terminal com operações básicas,
potência, raiz quadrada, porcentagem e média. Inclui testes automatizados e
pipeline CI/CD com GitHub Actions.

## Requisitos

- Python 3.10 ou superior
- pip (para instalar o Flake8)

## Como executar

Na raiz do repositório:

```bash
python -m src.main
```

No Windows, se necessário:

```bash
py -m src.main
```

## Operações

1. Soma
2. Subtração
3. Multiplicação
4. Divisão
5. Potência
6. Raiz quadrada
7. Porcentagem de um valor
8. Média de dois ou mais números

## Testes automatizados

```bash
python -m unittest discover -s tests -v
```

O projeto possui mais de cinco testes, incluindo casos de erro (divisão por zero,
raiz de número negativo, média sem valores e tipo inválido).

## Verificação de estilo

Instale e execute o Flake8:

```bash
python -m pip install flake8
python -m flake8 src tests --max-line-length=100
```

## Estrutura do repositório

```text
.
├── .github/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/
│       └── ci.yml
├── src/
│   ├── __init__.py
│   ├── calculadora.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   └── test_calculadora.py
├── .flake8
├── .gitignore
└── README.md
```

## Pipeline CI/CD — GitHub Actions

O arquivo `.github/workflows/ci.yml` automatiza as etapas:

| Etapa | Execução |
|---|---|
| `build` | Compila/verifica a sintaxe em pushes, Pull Requests e tags |
| `test` | Executa Flake8 e os testes após o build |
| `package` | Gera `dist/` e publica um artefato nas tags `v*` |
| `deploy-staging` | Executa automaticamente após testes em push na `main` |
| `deploy-production` | Executa em tags `v*`, aguardando aprovação manual do ambiente `production` |

### Configurar aprovação manual de produção

No GitHub:

1. Abra **Settings → Environments**.
2. Crie um ambiente chamado `production`.
3. Configure **Required reviewers** e escolha a professora ou responsável, se o recurso estiver disponível no plano utilizado.
4. Ao enviar uma tag `v*`, o job de produção ficará aguardando aprovação antes de continuar.

Crie a primeira tag depois que a `main` estiver pronta:

```bash
git tag -a v1.0.0 -m "Primeira versão do projeto"
git push origin v1.0.0
```

**Limite do deploy deste projeto:** a calculadora é um programa de terminal e não há servidor de hospedagem associado. Portanto, os jobs de staging e produção registram e empacotam a entrega como demonstração acadêmica do fluxo CI/CD; não publicam um serviço na internet. Um deploy real exigiria servidor/hospedagem e credenciais próprias.

## Pull Request

Crie uma branch para uma melhoria, envie-a ao GitHub e abra um Pull Request para `main`.
Peça a um colega colaborador para revisar as alterações, deixar pelo menos um comentário e aprovar o Pull Request antes de mesclar.
## Versão

- `v1.0.0` — primeira versão com operações básicas, potência, raiz quadrada,
  porcentagem e média.

## Autor

Davi Ferreira da Silva
