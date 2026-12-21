# BolsoRadar (expense-analyst)

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?logo=sqlite&logoColor=white)

Aplicação de linha de comando para registrar receitas e despesas, ver o resumo do
mês e descobrir quais gastos fugiram do padrão. O código fica na pasta
[`bolso-radar/`](bolso-radar/).

## O que faz

- Cadastra receitas e despesas (descrição, categoria, valor e data) em um banco SQLite local.
- Mostra o resumo de um mês: total de receitas, total de despesas, saldo, ranking das
  categorias com mais gasto e quantidade de lançamentos.
- Detecta gastos atípicos: compara cada despesa com o histórico da mesma categoria e
  marca as que passam de 1,6 vez a média ou de média + 2 desvios padrão (o que for maior).
- Gera recomendações de economia a partir da categoria de maior gasto, dos gastos
  atípicos e do saldo do mês.
- Lista as transações mais recentes.
- Carrega dados de demonstração para testar sem digitar nada.

## Tecnologias

- Python 3.10+, somente biblioteca padrão
- SQLite (`sqlite3`)
- `statistics` para média e desvio padrão
- Testes com `unittest`

## Como rodar

Requer Python 3.10 ou superior. Não há dependências externas.

```bash
git clone https://github.com/dantasvvs/expense-analyst.git
cd expense-analyst/bolso-radar
python main.py
```

O menu principal:

```text
1. Adicionar transação
2. Ver resumo mensal
3. Detectar gastos atípicos
4. Ver recomendações de economia
5. Carregar dados de demonstração
6. Listar transações recentes
0. Sair
```

Para conhecer o sistema rapidamente, escolha a opção `5` e depois a `2` ou a `4`.
Os meses são informados no formato `AAAA-MM`.

### Testes

Dentro de `bolso-radar/`:

```bash
python -m unittest discover -s tests
```

## Estrutura

```text
expense-analyst/
└── bolso-radar/
    ├── main.py              # ponto de entrada
    ├── data/bolso_radar.db  # banco SQLite local
    ├── src/
    │   ├── cli.py           # menu do terminal
    │   ├── database.py      # conexão e criação da tabela
    │   ├── models.py        # modelo de transação
    │   ├── services.py      # resumo, gastos atípicos e recomendações
    │   └── sample_data.py   # dados de demonstração
    └── tests/
        └── test_services.py
```

Mais detalhes e exemplos de uso em [`bolso-radar/README.md`](bolso-radar/README.md).
