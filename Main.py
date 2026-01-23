from Ler_Mapa import Ler_Mapa
from dijkstra import dijkstra
from bellmanFord import bellmanFord
from floydWarshall import floydWarshall
from Salvar_Mapa_Com_Caminho import Salvar_Mapa_Com_Caminho
import time

def main():

    nome_do_arquivo = "map_50x50.txt"
    print("Lendo arquivo:", nome_do_arquivo)

    grafo, inicio, fim, linhas, colunas, mapa = Ler_Mapa(nome_do_arquivo)

    if inicio == -1 or fim == -1:
        print("Erro: O mapa não possui ponto de Início (I) ou Fim (F).")
    else:
        print(f"Grafo criado com {grafo.numVertices} vértices e {grafo.numArestas} arestas.")
        print("-" * 30)

        print("Executando Dijkstra...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = dijkstra(grafo, inicio)
        fim_tempo = time.perf_counter()
        Salvar_Mapa_Com_Caminho(
            mapa, predecessores, inicio, fim, colunas, "saida_dijkstra.txt"
        )
        print(f"Tempo Dijkstra: {fim_tempo - inicio_tempo:.6f} segundos")
        print("-" * 30)

        print("Executando Bellman-Ford...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = bellmanFord(grafo, inicio)
        fim_tempo = time.perf_counter()
        Salvar_Mapa_Com_Caminho(
            mapa, predecessores, inicio, fim, colunas, "saida_bellman_ford.txt"
        )
        print(f"Tempo Bellman-Ford: {fim_tempo - inicio_tempo:.6f} segundos")
        print("-" * 30)

        print("Executando Floyd-Warshall...")
        inicio_tempo = time.perf_counter()
        distancias, predecessores = floydWarshall(grafo)
        fim_tempo = time.perf_counter()

        prev_floyd_inicio = predecessores[inicio]
        Salvar_Mapa_Com_Caminho(
            mapa, prev_floyd_inicio, inicio, fim, colunas, "saida_floyd.txt"
        )

        print(f"Tempo Floyd-Warshall: {fim_tempo - inicio_tempo:.6f} segundos")
        print("-" * 30)

        print("Processamento concluído.")

if __name__ == "__main__":
    main()
