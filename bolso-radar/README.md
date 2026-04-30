# BolsoRadar

## Descrição
BolsoRadar é um assistente de linha de comando para acompanhar gastos pessoais e identificar oportunidades reais de economia. Em vez de ser apenas um cadastro simples, o projeto analisa o histórico financeiro do usuário, destaca categorias com maior impacto no orçamento e detecta despesas fora do padrão.

## Problema que resolve
Muitas pessoas registram gastos, mas continuam sem entender:

- para onde o dinheiro está indo;
- quais categorias mais pesam no orçamento;
- quando um gasto foge do comportamento normal;
- onde existem chances concretas de economizar.

O BolsoRadar transforma lançamentos financeiros em insights práticos, ajudando o usuário a tomar decisões melhores.

## Funcionalidades principais
- Cadastro de receitas e despesas com persistência em SQLite.
- Resumo financeiro mensal com totais, saldo e ranking por categoria.
- Detecção de gastos atípicos com base no histórico da categoria.
- Geração de recomendações de economia a partir das categorias mais impactantes.
- Carga opcional de dados de demonstração para explorar o sistema rapidamente.

## Tecnologias usadas
- Python 3.10+
- SQLite
- unittest

## Estrutura do projeto
```text
bolso-radar/
├── src/
├── data/
├── tests/
├── requirements.txt
├── README.md
└── main.py
```

## Como instalar
1. Certifique-se de ter o Python 3.10 ou superior instalado.
2. Entre na pasta do projeto:

```bash
cd bolso-radar
```

3. Instale as dependências:

```bash
pip install -r requirements.txt
```

## Como executar
Na raiz do projeto, rode:

```bash
python main.py
```

## Exemplos de uso
Ao iniciar, o menu principal permite:

```text
1. Adicionar transação
2. Ver resumo mensal
3. Detectar gastos atípicos
4. Ver recomendações de economia
5. Carregar dados de demonstração
6. Listar transações recentes
0. Sair
```

### Exemplo 1: cadastrar uma despesa
```text
Tipo (receita/despesa): despesa
Descrição: Mercado do mês
Categoria: Alimentação
Valor: 389.90
Data (AAAA-MM-DD ou vazio para hoje):
```

### Exemplo 2: analisar o mês atual
```text
Informe o mês no formato AAAA-MM: 2026-04
```

O sistema exibe:
- total de receitas;
- total de despesas;
- saldo do período;
- ranking das categorias com maior gasto;
- quantidade de lançamentos.

### Exemplo 3: identificar anomalias
O sistema compara o gasto atual com o histórico da mesma categoria e sinaliza valores que estejam significativamente acima da média.

## Como os dados são armazenados
Os dados ficam em um banco SQLite local:

```text
data/bolso_radar.db
```

Isso facilita testes, execução local e futuras evoluções sem necessidade de configuração externa.

## Testes
Para executar os testes:

```bash
python -m unittest discover -s tests
```

## Possíveis melhorias futuras
- Importação de extratos CSV de bancos ou cartões.
- Dashboard web com gráficos.
- Definição de metas de orçamento por categoria.
- Classificação automática de gastos por palavras-chave.
- Exportação de relatórios em PDF ou Excel.
