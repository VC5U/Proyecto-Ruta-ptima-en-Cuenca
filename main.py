# main.py
from astar import a_star

inicio = "Parque Calderón"
objetivo = "Estación Terminal"

ruta = a_star(inicio, objetivo)
if ruta:
    print("Ruta óptima encontrada:")
    print(" -> ".join(ruta))
else:
    print("No se encontró ninguna ruta")
