from Ler_Mapa import Ler_Mapa
from dijkstra import dijkstra
from bellmanFord import bellmanFord
from floydWarshall import floydWarshall
from Salvar_Mapa_Com_Caminho import Salvar_Mapa_Com_Caminho
import time

def main():
    #Execução do Mapa 10x10,onde vamos medir o tempo de execução e seu custo/distancia

    nome_do_arquivo = "map_10x10.txt"
    print("Lendo arquivo:", nome_do_arquivo)

    grafo, inicio, fim, linhas, colunas, mapa = Ler_Mapa(nome_do_arquivo)

    if inicio == -1 or fim == -1:
        print("Erro: O mapa não possui ponto de Início (I) ou Fim (F).")
    else:
        print(f"Grafo criado com {grafo.numVertices} vértices e {grafo.numArestas} arestas.")
    print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Dijkstra...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = dijkstra(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_dijkstra = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_dijkstra_10x10.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Dijkstra: {tempo_dijkstra:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Bellman-Ford...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = bellmanFord(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_bellman = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_bellman_ford_10x10.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Bellman-Ford: {tempo_bellman:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Floyd-Warshall...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = floydWarshall(grafo)
        fim_tempo = time.perf_counter()
        tempo_floyd = fim_tempo - inicio_tempo
        prev_floyd_inicio = predecessores[inicio]
        Salvar_Mapa_Com_Caminho(mapa, prev_floyd_inicio, inicio, fim, colunas, "saida_floyd_10x10.txt")
        if distancias[inicio][fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[inicio][fim]}")
        print(f"Tempo Floyd-Warshall: {tempo_floyd:.6f} segundos")
        print("-" * 30)


    print("Processamento concluído.")

    #Execução do Mapa 10x20,onde vamos medir o tempo de execução e seu custo/distancia

    nome_do_arquivo = "map_10x20.txt"
    print("Lendo arquivo:", nome_do_arquivo)

    grafo, inicio, fim, linhas, colunas, mapa = Ler_Mapa(nome_do_arquivo)

    if inicio == -1 or fim == -1:
        print("Erro: O mapa não possui ponto de Início (I) ou Fim (F).")
    else:
        print(f"Grafo criado com {grafo.numVertices} vértices e {grafo.numArestas} arestas.")
    print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Dijkstra...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = dijkstra(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_dijkstra = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_dijkstra_10x20.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Dijkstra: {tempo_dijkstra:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Bellman-Ford...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = bellmanFord(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_bellman = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_bellman_ford_10x20.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Bellman-Ford: {tempo_bellman:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Floyd-Warshall...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = floydWarshall(grafo)
        fim_tempo = time.perf_counter()
        tempo_floyd = fim_tempo - inicio_tempo
        prev_floyd_inicio = predecessores[inicio]
        Salvar_Mapa_Com_Caminho(mapa, prev_floyd_inicio, inicio, fim, colunas, "saida_floyd_10x20.txt")
        if distancias[inicio][fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[inicio][fim]}")
        print(f"Tempo Floyd-Warshall: {tempo_floyd:.6f} segundos")
        print("-" * 30)


    print("Processamento concluído.")

    #Execução do Mapa 20x10,onde vamos medir o tempo de execução e seu custo/distancia

    nome_do_arquivo = "map_20x10.txt"
    print("Lendo arquivo:", nome_do_arquivo)

    grafo, inicio, fim, linhas, colunas, mapa = Ler_Mapa(nome_do_arquivo)

    if inicio == -1 or fim == -1:
        print("Erro: O mapa não possui ponto de Início (I) ou Fim (F).")
    else:
        print(f"Grafo criado com {grafo.numVertices} vértices e {grafo.numArestas} arestas.")
    print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Dijkstra...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = dijkstra(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_dijkstra = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_dijkstra_20x10.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Dijkstra: {tempo_dijkstra:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Bellman-Ford...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = bellmanFord(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_bellman = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_bellman_ford_20x10.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Bellman-Ford: {tempo_bellman:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Floyd-Warshall...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = floydWarshall(grafo)
        fim_tempo = time.perf_counter()
        tempo_floyd = fim_tempo - inicio_tempo
        prev_floyd_inicio = predecessores[inicio]
        Salvar_Mapa_Com_Caminho(mapa, prev_floyd_inicio, inicio, fim, colunas, "saida_floyd_20x10.txt")
        if distancias[inicio][fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[inicio][fim]}")
        print(f"Tempo Floyd-Warshall: {tempo_floyd:.6f} segundos")
        print("-" * 30)


    print("Processamento concluído.")

    #Execução do Mapa 20x20,onde vamos medir o tempo de execução e seu custo/distancia

    nome_do_arquivo = "map_20x20.txt"
    print("Lendo arquivo:", nome_do_arquivo)

    grafo, inicio, fim, linhas, colunas, mapa = Ler_Mapa(nome_do_arquivo)

    if inicio == -1 or fim == -1:
        print("Erro: O mapa não possui ponto de Início (I) ou Fim (F).")
    else:
        print(f"Grafo criado com {grafo.numVertices} vértices e {grafo.numArestas} arestas.")
    print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Dijkstra...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = dijkstra(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_dijkstra = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_dijkstra_20x20.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Dijkstra: {tempo_dijkstra:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Bellman-Ford...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = bellmanFord(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_bellman = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_bellman_ford_20x20.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Bellman-Ford: {tempo_bellman:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Floyd-Warshall...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = floydWarshall(grafo)
        fim_tempo = time.perf_counter()
        tempo_floyd = fim_tempo - inicio_tempo
        prev_floyd_inicio = predecessores[inicio]
        Salvar_Mapa_Com_Caminho(mapa, prev_floyd_inicio, inicio, fim, colunas, "saida_floyd_20x20.txt")
        if distancias[inicio][fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[inicio][fim]}")
        print(f"Tempo Floyd-Warshall: {tempo_floyd:.6f} segundos")
        print("-" * 30)


    print("Processamento concluído.")

    #Execução do Mapa 50x30,onde vamos medir o tempo de execução e seu custo/distancia

    nome_do_arquivo = "map_50x30.txt"
    print("Lendo arquivo:", nome_do_arquivo)

    grafo, inicio, fim, linhas, colunas, mapa = Ler_Mapa(nome_do_arquivo)

    if inicio == -1 or fim == -1:
        print("Erro: O mapa não possui ponto de Início (I) ou Fim (F).")
    else:
        print(f"Grafo criado com {grafo.numVertices} vértices e {grafo.numArestas} arestas.")
    print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Dijkstra...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = dijkstra(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_dijkstra = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_dijkstra_50x30.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Dijkstra: {tempo_dijkstra:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Bellman-Ford...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = bellmanFord(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_bellman = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_bellman_ford_50x30.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Bellman-Ford: {tempo_bellman:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Floyd-Warshall...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = floydWarshall(grafo)
        fim_tempo = time.perf_counter()
        tempo_floyd = fim_tempo - inicio_tempo
        prev_floyd_inicio = predecessores[inicio]
        Salvar_Mapa_Com_Caminho(mapa, prev_floyd_inicio, inicio, fim, colunas, "saida_floyd_50x30.txt")
        if distancias[inicio][fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[inicio][fim]}")
        print(f"Tempo Floyd-Warshall: {tempo_floyd:.6f} segundos")
        print("-" * 30)

    print("Processamento concluído.")

    #Execução do Mapa 50x50,onde vamos medir o tempo de execução e seu custo/distancia

    nome_do_arquivo = "map_50x50.txt"
    print("Lendo arquivo:", nome_do_arquivo)

    grafo, inicio, fim, linhas, colunas, mapa = Ler_Mapa(nome_do_arquivo)

    if inicio == -1 or fim == -1:
        print("Erro: O mapa não possui ponto de Início (I) ou Fim (F).")
    else:
        print(f"Grafo criado com {grafo.numVertices} vértices e {grafo.numArestas} arestas.")
    print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Dijkstra...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = dijkstra(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_dijkstra = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_dijkstra_50x50.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Dijkstra: {tempo_dijkstra:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Bellman-Ford...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = bellmanFord(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_bellman = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_bellman_ford_50x50.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Bellman-Ford: {tempo_bellman:.6f} segundos")
        print("-" * 30)

    print("-------------------------------------")
    print("Executando Floyd-Warshall...")
    inicio_tempo = time.perf_counter()
    distancias, predecessores = floydWarshall(grafo)
    fim_tempo = time.perf_counter()
    tempo_floyd = fim_tempo - inicio_tempo
    prev_floyd_inicio = predecessores[inicio]
    Salvar_Mapa_Com_Caminho(mapa, prev_floyd_inicio, inicio, fim, colunas, "saida_floyd_50x50.txt")
    if distancias[inicio][fim] != float('inf'):
        print(f"Custo do menor caminho: {distancias[inicio][fim]}")
    print(f"Tempo Floyd-Warshall: {tempo_floyd:.6f} segundos")
    print("-" * 30)

    print("Processamento concluído.")

    #Execução do Mapa 100x50,onde vamos medir o tempo de execução e seu custo/distancia

    nome_do_arquivo = "map_100x50.txt"
    print("Lendo arquivo:", nome_do_arquivo)

    grafo, inicio, fim, linhas, colunas, mapa = Ler_Mapa(nome_do_arquivo)

    if inicio == -1 or fim == -1:
        print("Erro: O mapa não possui ponto de Início (I) ou Fim (F).")
    else:
        print(f"Grafo criado com {grafo.numVertices} vértices e {grafo.numArestas} arestas.")
    print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Dijkstra...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = dijkstra(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_dijkstra = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_dijkstra_100x50.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Dijkstra: {tempo_dijkstra:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Bellman-Ford...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = bellmanFord(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_bellman = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_bellman_ford_100x50.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Bellman-Ford: {tempo_bellman:.6f} segundos")
        print("-" * 30)

    print("-------------------------------------")
    print("Executando Floyd-Warshall...")
    inicio_tempo = time.perf_counter()
    distancias, predecessores = floydWarshall(grafo)
    fim_tempo = time.perf_counter()
    tempo_floyd = fim_tempo - inicio_tempo
    prev_floyd_inicio = predecessores[inicio]
    Salvar_Mapa_Com_Caminho(mapa, prev_floyd_inicio, inicio, fim, colunas, "saida_floyd_100x50.txt")
    if distancias[inicio][fim] != float('inf'):
        print(f"Custo do menor caminho: {distancias[inicio][fim]}")
    print(f"Tempo Floyd-Warshall: {tempo_floyd:.6f} segundos")
    print("-" * 30)

    print("Processamento concluído.")

    #Execução do Mapa 100x100,onde vamos medir o tempo de execução e seu custo/distancia

    nome_do_arquivo = "map_100x100.txt"
    print("Lendo arquivo:", nome_do_arquivo)

    grafo, inicio, fim, linhas, colunas, mapa = Ler_Mapa(nome_do_arquivo)

    if inicio == -1 or fim == -1:
        print("Erro: O mapa não possui ponto de Início (I) ou Fim (F).")
    else:
        print(f"Grafo criado com {grafo.numVertices} vértices e {grafo.numArestas} arestas.")
    print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Dijkstra...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = dijkstra(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_dijkstra = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_dijkstra_100x100.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Dijkstra: {tempo_dijkstra:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Bellman-Ford...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = bellmanFord(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_bellman = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_bellman_ford_100x100.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Bellman-Ford: {tempo_bellman:.6f} segundos")
        print("-" * 30)

    print("-------------------------------------")
    print("Executando Floyd-Warshall...")
    inicio_tempo = time.perf_counter()
    distancias, predecessores = floydWarshall(grafo)
    fim_tempo = time.perf_counter()
    tempo_floyd = fim_tempo - inicio_tempo
    prev_floyd_inicio = predecessores[inicio]
    Salvar_Mapa_Com_Caminho(mapa, prev_floyd_inicio, inicio, fim, colunas, "saida_floyd_100x100.txt")
    if distancias[inicio][fim] != float('inf'):
        print(f"Custo do menor caminho: {distancias[inicio][fim]}")
    print(f"Tempo Floyd-Warshall: {tempo_floyd:.6f} segundos")
    print("-" * 30)

    print("Processamento concluído.")

    #Execução do Mapa 300x100,onde vamos medir o tempo de execução e seu custo/distancia

    nome_do_arquivo = "map_300x100.txt"
    print("Lendo arquivo:", nome_do_arquivo)

    grafo, inicio, fim, linhas, colunas, mapa = Ler_Mapa(nome_do_arquivo)

    if inicio == -1 or fim == -1:
        print("Erro: O mapa não possui ponto de Início (I) ou Fim (F).")
    else:
        print(f"Grafo criado com {grafo.numVertices} vértices e {grafo.numArestas} arestas.")
    print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Dijkstra...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = dijkstra(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_dijkstra = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_dijkstra_300x100.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Dijkstra: {tempo_dijkstra:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Bellman-Ford...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = bellmanFord(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_bellman = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_bellman_ford_300x100.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Bellman-Ford: {tempo_bellman:.6f} segundos")
        print("-" * 30)


    print("-------------------------------------")
    print("Executando Floyd-Warshall...")
    inicio_tempo = time.perf_counter()
    distancias, predecessores = floydWarshall(grafo)
    fim_tempo = time.perf_counter()
    tempo_floyd = fim_tempo - inicio_tempo
    prev_floyd_inicio = predecessores[inicio]
    Salvar_Mapa_Com_Caminho(mapa, prev_floyd_inicio, inicio, fim, colunas, "saida_floyd_300x100.txt")
    if distancias[inicio][fim] != float('inf'):
        print(f"Custo do menor caminho: {distancias[inicio][fim]}")
    print(f"Tempo Floyd-Warshall: {tempo_floyd:.6f} segundos")
    print("-" * 30)


    print("Processamento concluído.")

    #Execução do Mapa 300x300,onde vamos medir o tempo de execução e seu custo/distancia

    nome_do_arquivo = "map_300x300.txt"
    print("Lendo arquivo:", nome_do_arquivo)

    grafo, inicio, fim, linhas, colunas, mapa = Ler_Mapa(nome_do_arquivo)

    if inicio == -1 or fim == -1:
        print("Erro: O mapa não possui ponto de Início (I) ou Fim (F).")
    else:
        print(f"Grafo criado com {grafo.numVertices} vértices e {grafo.numArestas} arestas.")
    print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Dijkstra...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = dijkstra(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_dijkstra = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_dijkstra_300x300.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Dijkstra: {tempo_dijkstra:.6f} segundos")
        print("-" * 30)

    for i in range (10):
        print("-------------------------------------")
        print("Executando Bellman-Ford...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = bellmanFord(grafo, inicio)
        fim_tempo = time.perf_counter()
        tempo_bellman = fim_tempo - inicio_tempo
        Salvar_Mapa_Com_Caminho(mapa, predecessores, inicio, fim, colunas, "saida_bellman_ford_300x300.txt")
        if distancias[fim] != float('inf'):
            print(f"Custo do menor caminho: {distancias[fim]}")
        print(f"Tempo Bellman-Ford: {tempo_bellman:.6f} segundos")
        print("-" * 30)


    print("-------------------------------------")
    print("Executando Floyd-Warshall...")
    inicio_tempo = time.perf_counter()
    distancias, predecessores = floydWarshall(grafo)
    fim_tempo = time.perf_counter()
    tempo_floyd = fim_tempo - inicio_tempo
    prev_floyd_inicio = predecessores[inicio]
    Salvar_Mapa_Com_Caminho(mapa, prev_floyd_inicio, inicio, fim, colunas, "saida_floyd_300x300.txt")
    if distancias[inicio][fim] != float('inf'):
        print(f"Custo do menor caminho: {distancias[inicio][fim]}")
    print(f"Tempo Floyd-Warshall: {tempo_floyd:.6f} segundos")
    print("-" * 30)


    print("Processamento concluído.")

if __name__ == "__main__":
    main()
