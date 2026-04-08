# ETL de Passagens Aéreas

Base inicial de um projeto em Python para montar um histórico diário de preços de passagens aéreas.

## Objetivo

Capturar ofertas de voos diariamente, normalizar os dados e armazenar um histórico que permita análises como:

- evolução de preço por rota
- comparação por companhia aérea
- comportamento por antecedência da viagem
- identificação de janelas de compra

## Estrutura

```text
.
|-- data/
|   |-- processed/
|   `-- raw/
|-- src/
|   `-- airfare_etl/
|       |-- cli.py
|       |-- config.py
|       |-- extract.py
|       |-- load.py
|       |-- models.py
|       |-- pipeline.py
|       `-- transform.py
`-- tests/
```

## Como funciona

O pipeline atual possui 3 etapas:

1. `extract`: lê um arquivo JSON com ofertas ou usa uma amostra interna.
2. `transform`: padroniza os campos e enriquece com datas de coleta.
3. `load`: salva o histórico em SQLite e armazena o payload bruto em `data/raw/`.

## Executando

Crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Instale o projeto em modo editável:

```powershell
pip install -e .
```

Execute o ETL com dados de exemplo:

```powershell
airfare-etl run
```

Ou informe um arquivo JSON de entrada:

```powershell
airfare-etl run --input .\exemplos\ofertas.json
```

## Formato esperado do JSON

O arquivo deve conter uma lista de objetos como este:

```json
[
  {
    "origin": "GRU",
    "destination": "LIS",
    "departure_date": "2026-06-10",
    "return_date": "2026-06-20",
    "airline": "TAP",
    "price": 4120.55,
    "currency": "BRL",
    "stops": 0,
    "flight_number": "TP88",
    "source": "api-parceira"
  }
]
```

## Banco gerado

O histórico fica em:

`data/processed/airfare_history.db`

Tabela principal:

- `fare_quotes`

Campos principais:

- rota
- data de ida e volta
- companhia
- preço
- moeda
- quantidade de escalas
- origem da coleta
- data e timestamp da captura

## Próximos passos sugeridos

- integrar uma fonte real de busca de passagens
- adicionar deduplicação mais sofisticada
- criar camada analítica com pandas ou duckdb
- agendar execução diária com GitHub Actions, Task Scheduler ou cron
- adicionar testes para conectores e regras de negócio
