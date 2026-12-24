import random

import pytest

from operadores_geneticos import criar_individuo, crossover, mutacao, selecao_torneio


@pytest.fixture(autouse=True)
def semente():
    random.seed(42)


def validar(individuo):
    assert 50 <= individuo["n_estimators"] <= 300
    assert individuo["max_depth"] in [None, 5, 10, 15, 20, 30]
    assert 2 <= individuo["min_samples_split"] <= 10
    assert 1 <= individuo["min_samples_leaf"] <= 5
    assert individuo["max_features"] in ["sqrt", "log2"]
    assert individuo["class_weight"] in [None, "balanced"]


def test_individuos_respeitam_os_limites():
    for _ in range(200):
        validar(criar_individuo())


def test_torneio_com_todos_escolhe_o_melhor():
    populacao = [{"individuo": {"id": i}, "fitness": i / 10} for i in range(3)]
    assert selecao_torneio(populacao, tamanho_torneio=3) == {"id": 2}


def test_torneio_devolve_uma_copia():
    populacao = [{"individuo": {"id": 1}, "fitness": 1.0}]
    escolhido = selecao_torneio(populacao, tamanho_torneio=1)
    escolhido["id"] = 99
    assert populacao[0]["individuo"]["id"] == 1


def test_cruzamento_conserva_os_genes_dos_pais():
    pai1, pai2 = criar_individuo(), criar_individuo()
    filho1, filho2 = crossover(pai1, pai2)
    for gene in pai1:
        assert (filho1[gene], filho2[gene]) in [
            (pai1[gene], pai2[gene]),
            (pai2[gene], pai1[gene]),
        ]


def test_mutacao_com_taxa_zero_nao_altera():
    individuo = criar_individuo()
    assert mutacao(individuo, taxa_mutacao=0) == individuo


def test_mutacao_total_e_valida_e_preserva_o_original():
    individuo = criar_individuo()
    copia = individuo.copy()
    validar(mutacao(individuo, taxa_mutacao=1))
    assert individuo == copia
