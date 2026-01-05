import pandas as pd
import random

def carregar_dados_mega():
    df = pd.read_csv("dados/mega.csv", header=None)
    return df

def gerar_mega_inteligente(df):
    numeros = df.values.flatten()
    freq = pd.Series(numeros).value_counts()

    quentes = freq.head(15).index.tolist()
    frios = freq.tail(15).index.tolist()

    jogo = []
    jogo += random.sample(quentes, min(4, len(quentes)))
    jogo += random.sample(frios, min(2, len(frios)))

    while len(jogo) < 6:
        n = random.randint(1, 60)
        if n not in jogo:
            jogo.append(n)

    return sorted(jogo)
