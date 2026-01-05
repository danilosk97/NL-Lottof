import pandas as pd
import random

def carregar_dados_quina():
    df = pd.read_csv("dados/quina.csv", header=None)
    return df

def gerar_quina_inteligente(df):
    numeros = df.values.flatten()
    freq = pd.Series(numeros).value_counts()

    quentes = freq.head(10).index.tolist()
    frios = freq.tail(10).index.tolist()

    jogo = []
    jogo += random.sample(quentes, min(3, len(quentes)))
    jogo += random.sample(frios, min(2, len(frios)))

    while len(jogo) < 5:
        n = random.randint(1, 80)
        if n not in jogo:
            jogo.append(n)

    return sorted(jogo)
