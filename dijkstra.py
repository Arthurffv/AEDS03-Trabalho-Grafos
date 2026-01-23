import math

def dijkstra(self, s):
    dist = [math.inf] * self.numVertices
    prev = [None] * self.numVertices
    dist[s] = 0
    prev[s] = s

    O = set(range(self.numVertices))
    C = set()

    while O:
        u = None
        menor = math.inf

        for v in O:
            if dist[v] < menor:
                menor = dist[v]
                u = v

        if u is None:
            break

        C.add(u)
        O.remove(u)

        for (v, peso) in self.vizinhos(u):
            if v not in C:
                if dist[v] > dist[u] + peso:
                    dist[v] = dist[u] + peso
                    prev[v] = u

    return dist, prev
