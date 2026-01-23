def Salvar_Mapa_Com_Caminho(Mapa, prev, s, t, colunas, nome_arquivo):

    mapa_saida = []
    for linha in Mapa:
        mapa_saida.append(list(linha))
    u = prev[t]

    while u is not None and u != s:

        linha = u // colunas
        coluna = u % colunas

        if mapa_saida[linha][coluna] != 'I' and mapa_saida[linha][coluna] != 'F':
            mapa_saida[linha][coluna] = '*'

        u = prev[u]

    arquivo = open(nome_arquivo, 'w')

    for linha_lista in mapa_saida:
        arquivo.write("".join(linha_lista) + "\n")

    arquivo.close()

    print("Mapa salvo com sucesso em:", nome_arquivo)
