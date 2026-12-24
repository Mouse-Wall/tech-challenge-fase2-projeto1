# Tech Challenge – Fase 2 (Projeto 1)

Otimização, com Algoritmo Genético, dos hiperparâmetros de um Random Forest que classifica tumores de mama como benignos ou malignos, com explicações geradas por uma LLM.

> Projeto acadêmico e experimental. Não foi validado para uso clínico.

## Arquitetura

```mermaid
flowchart TD
    A[data.csv] --> B[Limpeza e codificação<br>B = 0, M = 1]
    B --> C[Divisão estratificada<br>455 treino / 114 teste]
    C -->|treino| D[Random Forest original]
    C -->|treino| E[Algoritmo Genético]
    E <-->|fitness, validação cruzada 5 partes| F[Random Forest candidato]
    E --> G[Melhores hiperparâmetros]
    G --> H[Random Forest otimizado]
    D --> I[Avaliação no teste]
    H --> I
    C -->|teste| I
    I --> J[LLM na Groq: explicação global]
    H --> K[Previsão individual]
    K --> L[LLM na Groq: explicação individual]
    J --> M[Avaliação manual das respostas]
    L --> M
    E -.resultados.-> N[(monitoramento_projeto.log)]
    I -.métricas.-> N
    J -.chamadas.-> N
    L -.chamadas.-> N
```

## Decisões de implementação

| Tema | Decisão | Motivo |
|---|---|---|
| Genes | `n_estimators`, `max_depth`, `min_samples_split`, `min_samples_leaf`, `max_features`, `class_weight` | Controlam o tamanho das árvores e o peso das classes |
| Fitness | 0,6 × recall + 0,4 × F1 | Prioriza a detecção de casos malignos sem ignorar a precisão |
| Seleção | Torneio de 3 | Favorece os melhores e mantém diversidade |
| Cruzamento | Uniforme | Cada gene vem de um dos dois pais |
| Mutação | Por gene, com taxa configurável | Explora novas combinações |
| Substituição | Geracional com elitismo de 1 | Preserva a melhor solução |
| LLM | `openai/gpt-oss-20b` via API da Groq, temperatura 0,2 | Explicações em português, com pouca variação |

## Experimentos

| Modelo | População | Gerações | Mutação | Fitness (validação cruzada) |
|---|---|---|---|---|
| Original | – | – | – | 0,9455 |
| Experimento 1 | 10 | 10 | 0,10 | 0,9544 |
| Experimento 2 | 20 | 15 | 0,20 | 0,9555 |
| Experimento 3 | 30 | 20 | 0,30 | 0,9555 |

No conjunto de teste, o modelo do Experimento 2 empatou com o original: acurácia 97,37%, precisão 100%, recall 92,86% e F1 96,30%.

## Como executar

## Como executar

O projeto pode ser executado no Google Colab ou localmente pelo Visual Studio Code.

### Google Colab

1. Envie o notebook `.ipynb`, `operadores_geneticos.py` e `data.csv` para o Colab.
2. Em *Secrets*, configure a variável `GROQ_API_KEY` e autorize seu acesso ao notebook.
3. Execute as células na ordem apresentada.

### Visual Studio Code

1. Instale o Python e o Visual Studio Code.
2. Instale as extensões Python e Jupyter.
3. Abra a pasta do projeto no VS Code.
4. Crie um ambiente virtual:

```powershell
python -m venv .venv
```

5. Ative o ambiente virtual no Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

6. Atualize o pip:

```powershell
python -m pip install --upgrade pip
```

7. Instale as dependências:

```powershell
python -m pip install -r requirements.txt
```

8. Abra o notebook `.ipynb` e selecione o ambiente virtual `.venv` como kernel.
9. Configure a variável de ambiente `GROQ_API_KEY` ou informe a chave quando solicitada pelo notebook.
10. Execute as células na ordem apresentada.

### Arquivos necessários

- Notebook `.ipynb`;
- `operadores_geneticos.py`;
- `data.csv`;
- `requirements.txt`;
- `test_operadores_geneticos.py` (para executar os testes).


## Testes automatizados

O projeto possui testes automatizados para verificar o funcionamento dos operadores do algoritmo genético, incluindo:

- Criação e validação de indivíduos;
- Seleção de indivíduos;
- Cruzamento (*crossover*);
- Mutação.

Para executar os testes, abra o terminal na pasta principal do projeto e utilize:

**Windows (PowerShell):**

```powershell
.venv\Scripts\python.exe -m pytest -v
```

O comando `-v` apresenta os resultados de cada teste, facilitando a identificação de possíveis erros.

## Monitoramento

O projeto utiliza o módulo `logging` do Python para registrar informações importantes durante a execução.

O arquivo `monitoramento_projeto.log` armazena registros como:

- Resultados dos experimentos com o algoritmo genético;
- Métricas de avaliação dos modelos;
- Chamadas realizadas à API da Groq;
- Informações que auxiliam no acompanhamento da execução.

Esse monitoramento permite acompanhar o comportamento do projeto e facilita a identificação de possíveis problemas.

O arquivo de log é gerado automaticamente durante a execução e não é necessário criá-lo manualmente.

## Dados utilizados

O projeto utiliza o conjunto de dados **Breast Cancer Wisconsin (Diagnostic) Data Set**, disponibilizado no Kaggle pelo usuário `uciml`.

- **Fonte:** [Kaggle – Breast Cancer Wisconsin Data](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data)
- **Licença:** [Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International (CC BY-NC-SA 4.0)](https://creativecommons.org/licenses/by-nc-sa/4.0/)

O uso e a redistribuição dos dados devem respeitar as condições da licença, incluindo atribuição da fonte, uso não comercial e compartilhamento de adaptações sob a mesma licença.

## Limitações do projeto

- **Tamanho da base de dados:** a avaliação foi realizada com uma divisão de treino e teste, utilizando 114 amostras no conjunto de teste.
- **Validação externa:** o modelo não foi avaliado em uma base de dados independente.
- **Otimização:** os resultados dependem dos parâmetros e das configurações utilizadas nos experimentos do algoritmo genético.
- **Pontuações do modelo:** os valores apresentados pelo Random Forest são pontuações estimadas e não devem ser interpretados como probabilidades clínicas ou diagnósticos.
- **Explicações com LLM:** as respostas geradas pela Groq são auxiliares e podem apresentar imprecisões, exigindo avaliação crítica.

O projeto possui finalidade exclusivamente acadêmica e experimental. Seus resultados não substituem a avaliação de profissionais de saúde.
