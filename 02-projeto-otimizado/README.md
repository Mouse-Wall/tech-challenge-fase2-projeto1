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
    E --> H[Random Forest do Experimento 2]
    D --> I[Avaliação no teste]
    H --> I
    C -->|teste| I
    H --> V[3 variáveis mais importantes]
    C -->|treino| S[Estatísticas por classe]
    V --> S
    S --> J[LLM na Groq: análise global]
    I -->|matriz de confusão| J
    H --> K[Previsão de uma amostra]
    S --> L[LLM na Groq: análise individual]
    K --> L
    J --> M[Avaliação manual]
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
| LLM | `openai/gpt-oss-120b` via API da Groq, temperatura 0,2 | Análises em português, com pouca variação |

## Experimentos

| Experimento | População | Gerações | Mutação | Fitness (validação cruzada) |
|---|---|---|---|---|
| 1 | 10 | 10 | 0,10 | 0,9544 |
| 2 | 20 | 15 | 0,20 | 0,9555 |
| 3 | 30 | 20 | 0,30 | 0,9555 |

O Experimento 2 foi selecionado. No conjunto de teste, ele empatou com o modelo original: acurácia 97,37%, precisão 100%, recall 92,86% e F1 96,30%.

Os valores de fitness podem variar conforme as versões das bibliotecas.

## Como executar

O notebook foi feito para o **Google Colab**.

1. Envie o notebook `.ipynb`, o arquivo `operadores_geneticos.py` e o `data.csv` para o Colab.
2. Em *Secrets*, crie `GROQ_API_KEY` e libere o acesso ao notebook. Nunca grave a chave no repositório.
3. Use *Reiniciar e executar tudo*.

Bibliotecas: pandas, numpy, matplotlib, seaborn, scikit-learn e groq.

## Testes automatizados

Na raiz do repositório:

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest
```

Os testes cobrem a criação de indivíduos, a seleção, o cruzamento e a mutação.

## Monitoramento

O arquivo `monitoramento_projeto.log` registra o resultado dos experimentos, as métricas dos modelos e as chamadas à LLM.

## Limitações e pendências

- O teste tem apenas 114 amostras e não há validação em dados externos.
- A fitness dos modelos otimizados tende a ser otimista, pois foi a medida maximizada.
- As pontuações do Random Forest não foram calibradas.
- A escalabilidade automática ainda não foi implementada.
- Os testes automatizados ainda não cobrem a fitness nem a integração com a LLM.
