# astar.py
import heapq
import math
from grafo import nodos, aristas

def heuristica(nodo, objetivo):
    """
    Calcula la distancia euclidiana entre dos nodos como heurística.
    """
    x1, y1 = nodos[nodo]
    x2, y2 = nodos[objetivo]
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def a_star(inicio, objetivo):
    """
    Implementación del algoritmo A* para encontrar la ruta más corta.
    """
    abierto = []
    heapq.heappush(abierto, (0, inicio))
    padres = {inicio: None}
    g_score = {n: float('inf') for n in nodos}
    g_score[inicio] = 0

    while abierto:
        _, actual = heapq.heappop(abierto)

        if actual == objetivo:
            # Reconstruir ruta
            ruta = []
            while actual:
                ruta.append(actual)
                actual = padres[actual]
            return ruta[::-1]  # invertir ruta

        for vecino, peso in aristas.get(actual, {}).items():
            tentative_g = g_score[actual] + peso
            if tentative_g < g_score[vecino]:
                padres[vecino] = actual
                g_score[vecino] = tentative_g
                f_score = tentative_g + heuristica(vecino, objetivo)
                heapq.heappush(abierto, (f_score, vecino))

    return None  # no se encontró ruta
