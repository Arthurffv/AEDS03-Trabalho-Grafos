import ListaAdjacencias
import MatrizAdjacencias
from ListaAdjacencias import ListaAdjacencias
from MatrizAdjacencias import MatrizAdjacencias


def Obter_custo(Terreno):
    if Terreno == 'G': return 1
    elif Terreno == 'S': return 3
    elif Terreno == 'W': return 5
    elif Terreno == 'I': return 0
    elif Terreno == 'F': return 0
    else: return 1

def Ler_Mapa(nomeArquivo):
    arquivo = open(nomeArquivo, 'r')
    Mapa = []

    linha = arquivo.readline()
    while linha:
        linha = linha.strip()
        if len(linha) > 0:
            Mapa.append(linha)
        linha = arquivo.readline()

    arquivo.close()

    linhas = len(Mapa)
    colunas = len(Mapa[0])
    Total_Vertices = linhas * colunas

    cont_vertices = 0
    cont_arestas = 0

    for i in range(linhas):
        for j in range(colunas):
            if Mapa[i][j] != '#':
                cont_vertices += 1

                if i > 0 and Mapa[i-1][j] != '#': cont_arestas += 1
                if i < linhas-1 and Mapa[i+1][j] != '#': cont_arestas += 1
                if j > 0 and Mapa[i][j-1] != '#': cont_arestas += 1
                if j < colunas-1 and Mapa[i][j+1] != '#': cont_arestas += 1

    if cont_vertices > 1:
        max_arestas = cont_vertices * (cont_vertices - 1)
        densidade = cont_arestas / max_arestas
    else:
        densidade = 0

    print(f"Densidade calculada: {densidade:.5f}")

    if densidade >= 0.6:
        print("Usando Matriz de Adjacências")
        grafo = MatrizAdjacencias(Total_Vertices)
    else:
        print("Usando Lista de Adjacências")
        grafo = ListaAdjacencias(Total_Vertices)

    inicio = -1
    fim = -1

    for i in range(linhas):
        for j in range(colunas):

            terreno_atual = Mapa[i][j]
            if terreno_atual == "#":
                continue

            u = (i * colunas) + j

            if terreno_atual == 'I':
                inicio = u
            elif terreno_atual == 'F':
                fim = u

            if (i - 1) >= 0:
                terreno_vizinho = Mapa[i-1][j]
                if terreno_vizinho != "#":
                    v = ((i-1) * colunas) + j
                    peso = Obter_custo(terreno_vizinho)
                    grafo.addAresta(u, v, peso)

            if (i+1) < linhas:
                terreno_vizinho = Mapa[i+1][j]
                if terreno_vizinho != "#":
                    v = ((i+1) * colunas) + j
                    peso = Obter_custo(terreno_vizinho)
                    grafo.addAresta(u, v, peso)

            if (j-1) >= 0:
                terreno_vizinho = Mapa[i][j-1]
                if terreno_vizinho != "#":
                    v = (i * colunas) + (j - 1)
                    peso = Obter_custo(terreno_vizinho)
                    grafo.addAresta(u, v, peso)

            if (j+1) < colunas:
                terreno_vizinho = Mapa[i][j+1]
                if terreno_vizinho != "#":
                    v = (i * colunas) + (j + 1)
                    peso = Obter_custo(terreno_vizinho)
                    grafo.addAresta(u, v, peso)

    return grafo, inicio, fim, linhas, colunas, Mapa