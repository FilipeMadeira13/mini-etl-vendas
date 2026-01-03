# 🛒 Mini ETL de Vendas – Análise e Tratamento de Dados

## 📌 Descrição do projeto
Este projeto tem como objetivo realizar um **processo ETL (Extract, Transform, Load)** sobre um conjunto de dados de vendas, seguido de análises exploratórias para responder perguntas de negócio como:

- total de faturamento
- categorias com maior volume de vendas
- ticket médio
- número de transações por mês
- classificação de clientes por valor gasto

O foco é praticar **Python + Pandas** em um fluxo simples e prático, simulando um cenário real de análise de dados.

---

## ⚙️ ETL – Extract, Transform, Load

### 🟡 1) Extract — Extração
- leitura de arquivo `.zip`
- extração de arquivo `.csv`
- carregamento para pandas DataFrame
- tratamento de erros:
  - zip vazio
  - arquivo não encontrado
  - csv ausente dentro do zip

### 🔵 2) Transform — Transformação
Foram aplicados os seguintes tratamentos:

- conversão de coluna de data
- criação da coluna de mês (`Transaction_Month`)
- tratamento de valores nulos
- remoção de duplicatas
- criação de classificação por ticket médio:
  - `Alto valor` > 1000  
  - `Médio valor` entre 500 e 1000  
  - `Baixo valor` < 500  
- criação de métricas agregadas:
  - faturamento total
  - vendas por categoria
  - vendas por mês

### 🟢 3) Load — Carregamento
Os dados tratados foram salvos em:

```

/output/vendas_tratadas.csv

```

---

## 🛠️ Tecnologias utilizadas

- Python 3.10+
- Pandas
- Zipfile
- Jupyter Notebook
- VS Code / WSL (opcional)

---

## 🗂️ Estrutura do projeto

```

MINI-ETL-VENDAS
├── data/
│   └── vendas.zip
├── notebooks/
│   └── analysis.ipynb
├── output/
│   └── vendas_tratadas.csv
├── src/
│   └── main.py
├── requirements.txt
└── README.md

````

---

## ▶️ Como executar o projeto

### 1️⃣ Criar ambiente virtual (opcional, recomendado)

```bash
python -m venv .venv
source .venv/bin/activate   # Linux/Mac
.\.venv\Scripts\activate    # Windows
````

### 2️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

### 3️⃣ Garantir arquivo na pasta correta

Coloque o arquivo:

```
data/vendas.zip
```

### 4️⃣ Executar o ETL

```bash
python src/main.py
```

O arquivo tratado será gerado em:

```
output/vendas_tratadas.csv
```

---

## 📊 Principais análises realizadas

* soma do faturamento total
* vendas por mês
* vendas por categoria
* contagem de transações
* ticket médio
* detecção e tratamento de:

  * nulos
  * duplicatas
  * tipos incorretos

---

## ✅ Conclusão

Este projeto demonstrou um pipeline completo de ETL aplicado a um conjunto de dados de vendas, passando por:

✔️ extração segura de dados
✔️ limpeza e padronização
✔️ criação de métricas de negócio
✔️ geração de dataset final pronto para análise

Ele pode ser expandido para:

* dashboards Power BI / Tableau
* integração com bancos de dados
* automação via cron
* API para servir resultados

---

## 📎 Próximos passos

* adicionar visualizações com Matplotlib/Seaborn/Plotly
* salvar métricas em JSON
* criar testes automatizados

---

✉️ Autor: **Filipe Madeira**
