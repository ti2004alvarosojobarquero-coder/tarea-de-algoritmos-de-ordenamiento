"""
Ordenamiento por Seleccion
Tarea 02 - CE1101 Introduccion a la programacion, Grupo 05, I-2026

Funcionamiento: en cada pasada busca el elemento minimo del resto
                de la lista y lo coloca en su posicion correcta.
Entradas:  lista (list)
Salidas:   lista ordenada ascendentemente (list)
"""

# Libreria para medir el tiempo de ejecucion
import time
# Libreria para generar numeros aleatorios
import random
import sys
sys.setrecursionlimit(20000)

# ── Iterativo ────────────────────────────────────────────────────────────────

# Funcion que ordena buscando el minimo en cada pasada con dos ciclos
def seleccion_iterativo(lista):
    # Crea una copia para no modificar la lista original
    arr = lista[:]
    n = len(arr)
    # Ciclo exterior: posicion donde se va a colocar el minimo encontrado
    for i in range(n - 1):
        # Asume que el minimo esta en la posicion actual
        idx_min = i
        # Ciclo interior: busca si hay un elemento menor en el resto de la lista
        for j in range(i + 1, n):
            if arr[j] < arr[idx_min]:
                # Actualiza la posicion del minimo encontrado
                idx_min = j
        # Intercambia el elemento de la posicion i con el minimo encontrado
        arr[i], arr[idx_min] = arr[idx_min], arr[i]
    return arr

# ── Recursivo ────────────────────────────────────────────────────────────────

# Funcion que ordena llamandose a si misma avanzando la posicion de inicio
def seleccion_recursivo(lista, inicio):
    n = len(lista)
    # Caso base: si inicio llego al final, la lista ya esta ordenada
    if inicio >= n - 1:
        return lista
    # Asume que el minimo esta en la posicion de inicio
    idx_min = inicio
    # Busca si hay un elemento menor en el resto de la lista
    for j in range(inicio + 1, n):
        if lista[j] < lista[idx_min]:
            # Actualiza la posicion del minimo encontrado
            idx_min = j
    # Intercambia el elemento de inicio con el minimo encontrado
    lista[inicio], lista[idx_min] = lista[idx_min], lista[inicio]
    # Caso recursivo: repite el proceso desde la siguiente posicion
    return seleccion_recursivo(lista, inicio + 1)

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
    seleccion_iterativo(lista_ordenada)
    fin = time.perf_counter()
    t_iter_ord = fin - inicio

    # Mide el tiempo del iterativo con lista desordenada
    inicio = time.perf_counter()
    seleccion_iterativo(lista_desordenada)
    fin = time.perf_counter()
    t_iter_des = fin - inicio

    # Mide el tiempo del iterativo con lista invertida
    inicio = time.perf_counter()
    seleccion_iterativo(lista_invertida)
    fin = time.perf_counter()
    t_iter_inv = fin - inicio

    # Mide el tiempo del recursivo con lista ordenada (se pasa una copia para no alterar la original)
    inicio = time.perf_counter()
    seleccion_recursivo(lista_ordenada[:], 0)
    fin = time.perf_counter()
    t_rec_ord = fin - inicio

    # Mide el tiempo del recursivo con lista desordenada
    inicio = time.perf_counter()
    seleccion_recursivo(lista_desordenada[:], 0)
    fin = time.perf_counter()
    t_rec_des = fin - inicio

    # Mide el tiempo del recursivo con lista invertida
    inicio = time.perf_counter()
    seleccion_recursivo(lista_invertida[:], 0)
    fin = time.perf_counter()
    t_rec_inv = fin - inicio

    # Imprime los resultados del tamaño actual
    print("n =", n)
    print("  Iterativo - Ordenada:   ", t_iter_ord, "s")
    print("  Iterativo - Desordenada:", t_iter_des, "s")
    print("  Iterativo - Invertida:  ", t_iter_inv, "s")
    print("  Recursivo - Ordenada:   ", t_rec_ord, "s")
    print("  Recursivo - Desordenada:", t_rec_des, "s")
    print("  Recursivo - Invertida:  ", t_rec_inv, "s")
    print()
