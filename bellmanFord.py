import math

def bellmanFord(self, s):
  dist = [math.inf] * self.numVertices
  prev = [None] * self.numVertices
  dist[s] = 0
  prev[s] = s

  for k in range(self.numVertices - 1):
    atualizou = False
    for u in range(self.numVertices):
      for (v, peso) in self.vizinhos(u):
        if dist[v] > dist[u] + peso:
          dist[v] = dist[u] + peso
          prev[v] = u
          atualizou = True
    if not atualizou:
        break

  return dist, prev
