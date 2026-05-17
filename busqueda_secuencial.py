"""
Busqueda Secuencial
Entradas:  lista (list), objetivo (int)
Salidas:   indice donde se encontro el objetivo, o -1 si no existe
"""

# Libreria para medir el tiempo de ejecucion
import time
# Libreria para generar numeros aleatorios
import random
#por el problema de el limite de recursion
import sys
sys.setrecursionlimit(20000)

# ── Iterativa ────────────────────────────────────────────────────────────────#

# Funcion que busca el objetivo recorriendo la lista con un ciclo
def busqueda_secuencial_iterativa(lista, objetivo):
    # Recorre cada posicion de la lista desde la primera hasta la ultima
    for i in range(len(lista)):
        # Si el elemento en la posicion i es igual al objetivo, retorna su posicion
        if lista[i] == objetivo:
            return i
    # Si recorrio toda la lista y no lo encontro, retorna -1
    return -1

# ── Recursiva ────────────────────────────────────────────────────────────────#-

# Funcion que busca el objetivo llamandose a si misma con el siguiente indice
def busqueda_secuencial_recursiva(lista, objetivo, indice):
    # Caso base: si el indice llego al final de la lista, no se encontro
    if indice >= len(lista):
        return -1
    # Si el elemento en la posicion actual es el objetivo, retorna su posicion
    if lista[indice] == objetivo:
        return indice
    # Caso recursivo: busca en el siguiente indice
    return busqueda_secuencial_recursiva(lista, objetivo, indice + 1)

# ── Pruebas ──────────────────────────────────────────────────────────────────

# Lista con los distintos tamaños de prueba
tamaños = [10, 100, 1000, 10000]

# Repite las pruebas para cada tamaño
for n in tamaños:
    # Crea una lista ordenada del 0 al n-1
    lista_ordenada    = list(range(n))
    # Crea una lista con n numeros aleatorios sin repetir
    lista_desordenada = random.sample(range(n * 10), n)
    # El objetivo es el ultimo elemento, esto representa el peor caso
    objetivo = n - 1

    # Mide el tiempo de la busqueda iterativa en lista ordenada
    inicio = time.perf_counter()
    busqueda_secuencial_iterativa(lista_ordenada, objetivo)
    fin = time.perf_counter()
    t_iter_ord = fin - inicio

    # Mide el tiempo de la busqueda iterativa en lista desordenada
    inicio = time.perf_counter()
    busqueda_secuencial_iterativa(lista_desordenada, objetivo)
    fin = time.perf_counter()
    t_iter_des = fin - inicio

    # Mide el tiempo de la busqueda recursiva en lista ordenada (empieza en indice 0)
    inicio = time.perf_counter()
    busqueda_secuencial_recursiva(lista_ordenada, objetivo, 0)
    fin = time.perf_counter()
    t_rec_ord = fin - inicio

    # Mide el tiempo de la busqueda recursiva en lista desordenada
    inicio = time.perf_counter()
    busqueda_secuencial_recursiva(lista_desordenada, objetivo, 0)
    fin = time.perf_counter()
    t_rec_des = fin - inicio

    # Imprime los resultados del tamaño actual
    print("n =", n)
    print("  Iterativa - Ordenada:   ", t_iter_ord, "s")
    print("  Iterativa - Desordenada:", t_iter_des, "s")
    print("  Recursiva - Ordenada:   ", t_rec_ord, "s")
    print("  Recursiva - Desordenada:", t_rec_des, "s")
    print()