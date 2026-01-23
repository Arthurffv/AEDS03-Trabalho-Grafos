import math

def floydWarshall(grafo):
    dist = [[math.inf] * grafo.numVertices for _ in range(grafo.numVertices)]
    prev = [[None] * grafo.numVertices for _ in range(grafo.numVertices)]


    for i in range(grafo.numVertices):
        dist[i][i] = 0
        prev[i][i] = i
        for v, peso in grafo.vizinhos(i):
            dist[i][v] = peso
            prev[i][v] = i

    for k in range(grafo.numVertices):
        for i in range(grafo.numVertices):
            for j in range(grafo.numVertices):
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
                    prev[i][j] = prev[k][j]

    return dist, prev