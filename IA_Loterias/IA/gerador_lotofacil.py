import pandas as pd

def carregar_dados_lotofacil(caminho):
    df = pd.read_csv(caminho)
    numeros = []

    for _, row in df.iterrows():
        for n in row.values:
            numeros.append(int(n))

    return numeros


def gerar_lotofacil_inteligente(dados):
    import random
    from collections import Counter

    contagem = Counter(dados)

    quentes = [n for n, _ in contagem.most_common(10)]
    frios = [n for n, _ in contagem.most_common()[-10:]]

    meio = list(set(range(1, 26)) - set(quentes) - set(frios))

    jogo = []
    jogo += random.sample(quentes, 6)
    jogo += random.sample(meio, 5)
    jogo += random.sample(frios, 4)

    return sorted(jogo)
