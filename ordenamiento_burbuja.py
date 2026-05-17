"""
Ordenamiento de Burbuja:
Entradas:  lista (list)
Salidas:   lista ordenada ascendentemente (list)
"""

# Libreria para medir el tiempo de ejecucion
import time
# Libreria para generar numeros aleatorios
import random
#por el problema de el limite de recursion
import sys
sys.setrecursionlimit(20000)

# ── Iterativo ────────────────────────────────────────────────────────────────#

# Funcion que ordena la lista comparando pares de elementos con dos ciclos
def burbuja_iterativo(lista):
    # Crea una copia para no modificar la lista original
    arr = lista[:]
    n = len(arr)
    # Ciclo exterior: cada pasada coloca el elemento mas grande al final
    for i in range(n - 1):
        # Ciclo interior: compara pares adyacentes, se reduce con cada pasada
        for j in range(n - 1 - i):
            # Si el elemento de la izquierda es mayor, los intercambia
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

# ── Recursivo ────────────────────────────────────────────────────────────────

# Funcion que ordena llamandose a si misma reduciendo el tamaño en 1 cada vez
def burbuja_recursivo(lista, n):
    # Caso base: si queda 1 solo elemento, ya esta ordenado
    if n <= 1:
        return lista
    # Hace una pasada completa comparando pares adyacentes
    for j in range(n - 1):
        # Si el elemento de la izquierda es mayor, los intercambia
        if lista[j] > lista[j + 1]:
            lista[j], lista[j + 1] = lista[j + 1], lista[j]
    # Caso recursivo: repite el proceso ignorando el ultimo elemento (ya ordenado)
    return burbuja_recursivo(lista, n - 1)

# ── Pruebas ──────────────────────────────────────────────────────────────────

# Lista con los distintos tamaños de prueba
tamaños = [10, 100, 1000, 10000]

# Repite las pruebas para cada tamaño
for n in tamaños:
    # Crea una lista ordenada del 0 al n-1
    lista_ordenada    = list(range(n))
    # Crea una lista con n numeros aleatorios sin repetir
    lista_desordenada = random.sample(range(n * 10), n)
    # Crea una lista del n-1 al 0 (completamente al reves)
    lista_invertida   = list(range(n - 1, -1, -1))

    # Mide el tiempo del iterativo con lista ordenada
    inicio = time.perf_counter()
    burbuja_iterativo(lista_ordenada)
    fin = time.perf_counter()
    t_iter_ord = fin - inicio

    # Mide el tiempo del iterativo con lista desordenada
    inicio = time.perf_counter()
    burbuja_iterativo(lista_desordenada)
    fin = time.perf_counter()
    t_iter_des = fin - inicio

    # Mide el tiempo del iterativo con lista invertida
    inicio = time.perf_counter()
    burbuja_iterativo(lista_invertida)
    fin = time.perf_counter()
    t_iter_inv = fin - inicio

    # Mide el tiempo del recursivo con lista ordenada (se pasa una copia para no alterar la original)
    inicio = time.perf_counter()
    burbuja_recursivo(lista_ordenada[:], n)
    fin = time.perf_counter()
    t_rec_ord = fin - inicio

    # Mide el tiempo del recursivo con lista desordenada
    inicio = time.perf_counter()
    burbuja_recursivo(lista_desordenada[:], n)
    fin = time.perf_counter()
    t_rec_des = fin - inicio

    # Mide el tiempo del recursivo con lista invertida
    inicio = time.perf_counter()
    burbuja_recursivo(lista_invertida[:], n)
    fin = time.perf_counter()
    t_rec_inv = fin - inicio

    # Imprimir los resultados del tamaño actual
    print("n =", n)
    print("  Iterativo - Ordenada:   ", t_iter_ord, "s")
    print("  Iterativo - Desordenada:", t_iter_des, "s")
    print("  Iterativo - Invertida:  ", t_iter_inv, "s")
    print("  Recursivo - Ordenada:   ", t_rec_ord, "s")
    print("  Recursivo - Desordenada:", t_rec_des, "s")
    print("  Recursivo - Invertida:  ", t_rec_inv, "s")
    print()
