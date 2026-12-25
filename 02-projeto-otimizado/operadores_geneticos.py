"""Operadores do Algoritmo Genético usados no notebook."""
import random


def criar_individuo():
    return {
        "n_estimators": random.randint(50, 300),
        "max_depth": random.choice([None, 5, 10, 15, 20, 30]),
        "min_samples_split": random.randint(2, 10),
        "min_samples_leaf": random.randint(1, 5),
        "max_features": random.choice(["sqrt", "log2"]),
        "class_weight": random.choice([None, "balanced"])
    }


def selecao_torneio(populacao_avaliada, tamanho_torneio=3):
    participantes = random.sample(
        populacao_avaliada,
        tamanho_torneio
    )

    vencedor = max(
        participantes,
        key=lambda x: x["fitness"]
    )

    return vencedor["individuo"].copy()


def crossover(pai1, pai2):
    filho1 = {}
    filho2 = {}

    for parametro in pai1:
        if random.random() < 0.5:
            filho1[parametro] = pai1[parametro]
            filho2[parametro] = pai2[parametro]
        else:
            filho1[parametro] = pai2[parametro]
            filho2[parametro] = pai1[parametro]

    return filho1, filho2


def mutacao(individuo, taxa_mutacao=0.10):

    individuo = individuo.copy()

    if random.random() < taxa_mutacao:
        individuo["n_estimators"] = random.randint(50, 300)

    if random.random() < taxa_mutacao:
        individuo["max_depth"] = random.choice(
            [None, 5, 10, 15, 20, 30]
        )

    if random.random() < taxa_mutacao:
        individuo["min_samples_split"] = random.randint(2, 10)

    if random.random() < taxa_mutacao:
        individuo["min_samples_leaf"] = random.randint(1, 5)

    if random.random() < taxa_mutacao:
        individuo["max_features"] = random.choice(
            ["sqrt", "log2"]
        )

    if random.random() < taxa_mutacao:
        individuo["class_weight"] = random.choice(
            [None, "balanced"]
        )

    return individuo
