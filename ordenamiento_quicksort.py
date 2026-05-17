"""
Ordenamiento Rapido (Quicksort)
Entradas:  lista (list)
Salidas:   lista ordenada ascendentemente (list)
"""

# Libreria para medir el tiempo de ejecucion
import time
# Libreria para generar numeros aleatorios
import random

# ── Recursivo ────────────────────────────────────────────────────────────────

# Funcion que ordena dividiendo la lista en menores, iguales y mayores al pivote
def quicksort_recursivo(lista):
    # Caso base: una lista de 0 o 1 elementos ya esta ordenada
    if len(lista) <= 1:
        return lista

    # Elige el elemento del centro como pivote
    pivote = lista[len(lista) // 2]

    # Listas para separar los elementos segun su relacion con el pivote
    menores = []
    iguales = []
    mayores = []

    # Recorre cada elemento y lo coloca en la lista correspondiente
    for x in lista:
        if x < pivote:
            menores.append(x)
        elif x == pivote:
            iguales.append(x)
        else:
            mayores.append(x)

    # Caso recursivo: ordena menores y mayores, luego los une con los iguales en el centro
    return quicksort_recursivo(menores) + iguales + quicksort_recursivo(mayores)

# ── Iterativo ────────────────────────────────────────────────────────────────

# Funcion que ordena usando una pila para simular la recursion sin llamarse a si misma
def quicksort_iterativo(lista):
    # Crea una copia para no modificar la lista original
    arr = lista[:]
    # La pila guarda los rangos (izquierda, derecha) que faltan por ordenar
    pila = []
    # Agrega el rango inicial: toda la lista
    pila.append(0)
    pila.append(len(arr) - 1)

    # Repite mientras haya rangos pendientes en la pila
    while len(pila) > 0:
        # Saca el rango actual de la pila (primero la derecha, luego la izquierda)
        der = pila.pop()
        izq = pila.pop()

        # Si el rango tiene 1 o menos elementos, ya esta ordenado
        if izq >= der:
            continue

        # Usa el elemento del extremo derecho como pivote
        pivote = arr[der]
        # i marca donde termina la zona de elementos menores al pivote
        i = izq - 1

        # Recorre el rango y mueve los elementos menores al pivote hacia la izquierda
        for j in range(izq, der):
            if arr[j] <= pivote:
                i = i + 1
                arr[i], arr[j] = arr[j], arr[i]

        # Coloca el pivote en su posicion correcta
        arr[i + 1], arr[der] = arr[der], arr[i + 1]
        # p es la posicion final del pivote
        p = i + 1

        # Agrega a la pila los dos sub-rangos que quedan pendientes
        pila.append(izq)
        pila.append(p - 1)
        pila.append(p + 1)
        pila.append(der)

    return arr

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
    quicksort_iterativo(lista_ordenada)
    fin = time.perf_counter()
    t_iter_ord = fin - inicio

    # Mide el tiempo del iterativo con lista desordenada
    inicio = time.perf_counter()
    quicksort_iterativo(lista_desordenada)
    fin = time.perf_counter()
    t_iter_des = fin - inicio

    # Mide el tiempo del iterativo con lista invertida
    inicio = time.perf_counter()
    quicksort_iterativo(lista_invertida)
    fin = time.perf_counter()
    t_iter_inv = fin - inicio

    # Mide el tiempo del recursivo con lista ordenada
    inicio = time.perf_counter()
    quicksort_recursivo(lista_ordenada)
    fin = time.perf_counter()
    t_rec_ord = fin - inicio

    # Mide el tiempo del recursivo con lista desordenada
    inicio = time.perf_counter()
    quicksort_recursivo(lista_desordenada)
    fin = time.perf_counter()
    t_rec_des = fin - inicio

    # Mide el tiempo del recursivo con lista invertida
    inicio = time.perf_counter()
    quicksort_recursivo(lista_invertida)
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
