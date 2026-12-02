# Calculadora Evoluída

Calculadora de linha de comando desenvolvida em Python. O projeto oferece operações
básicas, potência, raiz quadrada, porcentagem e média, com validação de entradas
e testes automatizados.

## Requisitos

- Python 3.10 ou superior
- pip

## Como executar

Clone o repositório e, na pasta do projeto, execute:

```bash
python -m src.main
```

No Windows, se o comando `python` não funcionar, tente `py -m src.main`.

## Operações disponíveis

- Soma, subtração, multiplicação e divisão
- Potência
- Raiz quadrada
- Porcentagem (calcula quanto é uma porcentagem de um valor)
- Média de dois ou mais números

A calculadora também pode ser usada como biblioteca importando as funções de
`src.calculadora`.

## Como executar os testes

```bash
python -m unittest discover -s tests -v
```

## Verificação de estilo

```bash
python -m pip install flake8
python -m flake8 src tests --max-line-length=100
```

## Estrutura

```text
calculadora-github/
├── .github/
│   ├── workflows/
│   │   └── ci.yml
│   └── PULL_REQUEST_TEMPLATE.md
├── src/
│   ├── __init__.py
│   ├── calculadora.py
│   └── main.py
├── tests/
│   ├── __init__.py
│   └── test_calculadora.py
├── .gitignore
├── .flake8
└── README.md
```

## Pipeline CI/CD — GitHub Actions

O workflow em `.github/workflows/ci.yml` substitui o `.gitlab-ci.yml` do roteiro.

| Etapa | Job | Quando executa |
|---|---|---|
| Build | `build` | Push, Pull Request e tag |
| Testes | `test` | Após o build |
| Pacote | `package` | Após testes, em tags `v*` |
| Staging | `deploy-staging` | Automaticamente em push na `main` |
| Produção | `deploy-production` | Manual, por `workflow_dispatch` |

**Observação sobre deploy:** como este projeto é uma aplicação Python de terminal e
não possui servidor ou hospedagem, os jobs de staging e produção demonstram o fluxo
de CI/CD e registram o pacote como artefato de implantação. Eles não publicam um
serviço acessível pela internet. Para um deploy real, seria necessário configurar
um servidor ou serviço de hospedagem e seus segredos.

### Aprovação manual de produção

No GitHub, acesse **Settings → Environments → New environment**, crie o ambiente
`production` e configure **Required reviewers** (se essa opção estiver disponível
no seu plano/repositório). O job de produção também é iniciado manualmente em
**Actions → CI da Calculadora → Run workflow**.

## Pull Request

Crie uma branch para uma melhoria, envie-a ao GitHub e abra um Pull Request para
`main`. Peça ao colega para revisar, comentar e aprovar antes de mesclar.

## Versões

- `v1.0.0` — primeira versão com operações básicas, potência, raiz quadrada,
  porcentagem e média.

## Autor

Davi Ferreira da Silva
