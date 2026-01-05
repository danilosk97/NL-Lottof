def pontuar_jogo(jogo, resultado_oficial):
    """
    Conta quantos números do jogo acertam o resultado oficial
    """
    return len(set(jogo) & set(resultado_oficial))


def pontuar_varios_jogos(jogos, resultado_oficial):
    """
    Pontua vários jogos
    """
    pontuacoes = []
    for jogo in jogos:
        pontos = pontuar_jogo(jogo, resultado_oficial)
        pontuacoes.append(pontos)
    return pontuacoes
