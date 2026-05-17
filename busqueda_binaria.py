"""
Busqueda Binaria
Entradas:  lista ordenada (list), objetivo (int)
Salidas:   indice donde se encontro el objetivo, o -1 si no existe
Restriccion: la lista debe estar ordenada ascendentemente
"""

# Libreria para medir el tiempo de ejecucion
import time

# ── Iterativa ────────────────────────────────────────────────────────────────

# Funcion que busca el objetivo dividiendo la lista a la mitad con un ciclo
def busqueda_binaria_iterativa(lista, objetivo):
    # Puntero al inicio de la lista
    izq = 0
    # Puntero al final de la lista
    der = len(lista) - 1

    # Repite mientras el espacio de busqueda no este vacio
    while izq <= der:
        # Calcula el indice del elemento del centro
        mid = (izq + der) // 2
        # Si el elemento del centro es el objetivo, retorna su posicion
        if lista[mid] == objetivo:
            return mid
        # Si el objetivo es mayor, descarta la mitad izquierda
        elif lista[mid] < objetivo:
            izq = mid + 1
        # Si el objetivo es menor, descarta la mitad derecha
        else:
            der = mid - 1

    # Si no se encontro, retorna -1
    return -1

# ── Recursiva ────────────────────────────────────────────────────────────────#

# Funcion que busca el objetivo llamandose a si misma con la mitad correspondiente
def busqueda_binaria_recursiva(lista, objetivo, izq, der):
    # Caso base: el espacio de busqueda se agoto, no se encontro el objetivo
    if izq > der:
        return -1

    # Calcula el indice del elemento del centro
    mid = (izq + der) // 2

    # Si el elemento del centro es el objetivo, retorna su posicion
    if lista[mid] == objetivo:
        return mid
    # Si el objetivo es mayor, busca en la mitad derecha
    elif lista[mid] < objetivo:
        return busqueda_binaria_recursiva(lista, objetivo, mid + 1, der)
    # Si el objetivo es menor, busca en la mitad izquierda
    else:
        return busqueda_binaria_recursiva(lista, objetivo, izq, mid - 1)

#  Pruebasssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss

# Lista con los distintos tamaños de prueba
tamaños = [10, 100, 1000, 10000]

# Repite las pruebas para cada tamaño
for n in tamaños:
    # Crea una lista ordenada del 0 al n-1 (la binaria solo funciona con lista ordenada)
    lista_ordenada = list(range(n))
    # El objetivo es el ultimo elemento, esto representa el peor caso
    objetivo = n - 1

    # Mide el tiempo de la busqueda iterativa
    inicio = time.perf_counter()
    busqueda_binaria_iterativa(lista_ordenada, objetivo)
    fin = time.perf_counter()
    t_iter = fin - inicio

    # Mide el tiempo de la busqueda recursiva (empieza con el rango completo)
    inicio = time.perf_counter()
    busqueda_binaria_recursiva(lista_ordenada, objetivo, 0, len(lista_ordenada) - 1)
    fin = time.perf_counter()
    t_rec = fin - inicio

    # Imprime los resultados del tamaño actual
    print("n =", n)
    print("  Iterativa - Ordenada:", t_iter, "s")
    print("  Recursiva - Ordenada:", t_rec, "s")
    print()
