# grafo.py
import math
import heapq
from typing import Dict, List, Tuple, Optional

# Nodos: 16 puntos de interés de Cuenca
CUENCA_NODES: Dict[str, Dict[str, float]] = {
    "Catedral Nueva": {"lat": -2.8975, "lon": -79.005, "descripcion": "Centro histórico"},
    "Parque Calderón": {"lat": -2.89741, "lon": -79.00438, "descripcion": "Corazón de Cuenca"},
    "Puente Roto": {"lat": -2.90423, "lon": -79.00142, "descripcion": "Monumento histórico"},
    "Museo Pumapungo": {"lat": -2.90607, "lon": -78.99681, "descripcion": "Museo de antropología"},
    "Terminal Terrestre": {"lat": -2.89222, "lon": -78.99277, "descripcion": "Terminal de autobuses"},
    "Mirador de Turi": {"lat": -2.92583, "lon": -79.0040, "descripcion": "Mirador panorámico"},
    "Universidad Cuenca": {"lat": -2.8995, "lon": -79.003, "descripcion": "Institución educativa"},
    "Hospital Vicente Corral": {"lat": -2.8960, "lon": -79.006, "descripcion": "Hospital principal"},
    "Parque de la Madre": {"lat": -2.9001, "lon": -79.002, "descripcion": "Parque recreativo"},
    "Parque El Vergel": {"lat": -2.9030, "lon": -79.010, "descripcion": "Parque urbano"},
    "Plaza Abdon Calderon": {"lat": -2.8970, "lon": -79.0055, "descripcion": "Plaza histórica"},
    "Parque Simón Bolívar": {"lat": -2.9025, "lon": -79.0045, "descripcion": "Parque céntrico"},
    "Estadio Alejandro Serrano": {"lat": -2.9140, "lon": -79.012, "descripcion": "Estadio deportivo"},
    "Biblioteca Municipal": {"lat": -2.8985, "lon": -79.0035, "descripcion": "Biblioteca pública"},
    "Centro Comercial Mall del Río": {"lat": -2.9010, "lon": -79.007, "descripcion": "Centro comercial"},
    "Hospital del IESS": {"lat": -2.8950, "lon": -79.002, "descripcion": "Hospital secundario"},
}

# Aristas: conexiones viables
GRAPH_EDGES: Dict[str, List[str]] = {
    "Catedral Nueva": ["Parque Calderón", "Puente Roto", "Museo Pumapungo"],
    "Parque Calderón": ["Catedral Nueva", "Terminal Terrestre", "Plaza Abdon Calderon"],
    "Puente Roto": ["Catedral Nueva", "Parque Calderón", "Museo Pumapungo", "Mirador de Turi"],
    "Museo Pumapungo": ["Catedral Nueva", "Puente Roto", "Terminal Terrestre"],
    "Terminal Terrestre": ["Parque Calderón", "Museo Pumapungo", "Mirador de Turi"],
    "Mirador de Turi": ["Puente Roto", "Terminal Terrestre", "Estadio Alejandro Serrano"],
    "Universidad Cuenca": ["Parque Calderón", "Hospital Vicente Corral", "Biblioteca Municipal"],
    "Hospital Vicente Corral": ["Universidad Cuenca", "Plaza Abdon Calderon", "Centro Comercial Mall del Río"],
    "Parque de la Madre": ["Parque El Vergel", "Parque Simón Bolívar"],
    "Parque El Vergel": ["Parque de la Madre", "Plaza Abdon Calderon"],
    "Plaza Abdon Calderon": ["Parque Calderón", "Parque El Vergel", "Hospital Vicente Corral"],
    "Parque Simón Bolívar": ["Parque de la Madre", "Biblioteca Municipal"],
    "Estadio Alejandro Serrano": ["Mirador de Turi", "Centro Comercial Mall del Río"],
    "Biblioteca Municipal": ["Universidad Cuenca", "Parque Simón Bolívar"],
    "Centro Comercial Mall del Río": ["Hospital Vicente Corral", "Estadio Alejandro Serrano"],
    "Hospital del IESS": ["Terminal Terrestre", "Museo Pumapungo"],
}

# Función Haversine
def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    R = 6371.0
    lat1_rad, lat2_rad = math.radians(lat1), math.radians(lat2)
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1_rad) * math.cos(lat2_rad) * math.sin(dlon / 2) ** 2
    c = 2 * math.asin(math.sqrt(a))
    return R * c

# Distancia Euclidiana aproximada
def euclidean_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    return math.sqrt((lat2 - lat1)**2 + (lon2 - lon1)**2) * 111.0

# Clase A*
class AStarPathFinder:
    def __init__(self, nodes: Dict, edges: Dict):
        self.nodes = nodes
        self.edges = edges
        self.explored: List[str] = []
        self.frontier: List[Tuple[float, int, str, List[str], float]] = []

    def heuristic(self, node: str, goal: str) -> float:
        n, g = self.nodes[node], self.nodes[goal]
        return euclidean_distance(n["lat"], n["lon"], g["lat"], g["lon"])

    def get_distance(self, node1: str, node2: str) -> float:
        n1, n2 = self.nodes[node1], self.nodes[node2]
        return haversine_distance(n1["lat"], n1["lon"], n2["lat"], n2["lon"])

    def find_path(self, start: str, goal: str) -> Tuple[Optional[List[str]], float, int]:
        self.explored = []
        self.frontier = []
        counter = 0
        heapq.heappush(self.frontier, (0.0, counter, start, [start], 0.0))
        visited = set()
        while self.frontier:
            f_score, _, current, path, g_score = heapq.heappop(self.frontier)
            if current in visited:
                continue
            visited.add(current)
            self.explored.append(current)
            if current == goal:
                return path, g_score, len(self.explored)
            for neighbor in self.edges.get(current, []):
                if neighbor in visited:
                    continue
                edge_cost = self.get_distance(current, neighbor)
                new_g = g_score + edge_cost
                h = self.heuristic(neighbor, goal)
                counter += 1
                heapq.heappush(self.frontier, (new_g + h, counter, neighbor, path + [neighbor], new_g))
        return None, float("inf"), len(self.explored)

# Instancia global
pathfinder = AStarPathFinder(CUENCA_NODES, GRAPH_EDGES)
