# Tech Challenge — Fase 2 | Projeto 1

Este repositório apresenta o desenvolvimento de um projeto de otimização de modelos de diagnóstico utilizando **Machine Learning** e **Algoritmo Genético**.

O repositório está organizado em duas versões complementares: um modelo introdutório, com abordagem mais didática, e o projeto otimizado, desenvolvido para atender aos requisitos da entrega.

## Organização do repositório

### 1. Modelo introdutório

Notebook didático, com explicações e implementação mais simples, sem necessariamente atender a todos os critérios da entrega.

**Conteúdo:**
- Notebook: `Tech_Challenge_Fase2_basico.ipynb`
- Base de dados: `data.csv`

Acesse a pasta: [01-modelo-introdutorio](./01-modelo-introdutorio/)

### 2. Projeto otimizado

Versão completa do projeto, desenvolvida para atender aos critérios do Projeto 1 — Otimização de Modelos de Diagnóstico.

**Principais recursos:**
- Modelo de classificação Random Forest.
- Otimização de hiperparâmetros por Algoritmo Genético.
- Experimentos com diferentes configurações de população, gerações e mutação.
- Avaliação de desempenho por métricas de classificação.
- Integração com modelo de linguagem Groq para explicações dos resultados.
- Monitoramento e registro da execução.
- Testes automatizados dos operadores genéticos.

**Notebook principal:** `Tech_Challenge_Fase2_v5.ipynb`

Acesse a pasta: [02-projeto-otimizado](./02-projeto-otimizado/)

Para conhecer os detalhes técnicos, resultados e instruções de execução, consulte o [README do projeto otimizado](./02-projeto-otimizado/README.md).

## Tecnologias utilizadas

- Python
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Algoritmo Genético
- Groq API
- Jupyter Notebook / Google Colab
- Pytest

## Base de dados

Foi utilizado o conjunto de dados **Breast Cancer Wisconsin Diagnostic**, destinado à classificação de tumores mamários em benignos e malignos.

Fonte: [Breast Cancer Wisconsin Diagnostic — Kaggle](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data).

## Observação sobre a API Groq

A chave de API não está incluída neste repositório. Para executar as funcionalidades que utilizam a Groq, configure sua própria chave de forma segura, utilizando os Secrets do Google Colab ou uma variável de ambiente local.
