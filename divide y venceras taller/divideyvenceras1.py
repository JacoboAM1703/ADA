# Definnicion de la clase Tarea para mayor claridad
class Tarea:
    def __init__(self, nombre, prioridad, tiempo):
        self.nombre = nombre
        self.prioridad = prioridad  # 1 = más alta, 10 = más baja
        self.tiempo = tiempo        # en horas

    def __repr__(self):
        return f"{self.nombre} | Prioridad: {self.prioridad} | Tiempo: {self.tiempo}h"


# Función Merge Sort Divide y Venceras
def merge_sort(tareas):
    if len(tareas) <= 1:
        return tareas

    # Division
    medio = len(tareas) // 2
    izquierda = merge_sort(tareas[:medio])
    derecha = merge_sort(tareas[medio:])

    # Combinacion
    return merge(izquierda, derecha)


# Funcin merge para combinar listas ordenadas
def merge(izq, der):
    resultado = []
    i, j = 0, 0

    while i < len(izq) and j < len(der):
        t1 = izq[i]
        t2 = der[j]

        # Comparar por prrioridad primero
        if t1.prioridad < t2.prioridad:
            resultado.append(t1)
            i += 1
        elif t1.prioridad > t2.prioridad:
            resultado.append(t2)
            j += 1
        else:
            # Si la prioridad es igualcomparar por tiempo
            if t1.tiempo <= t2.tiempo:
                resultado.append(t1)
                i += 1
            else:
                resultado.append(t2)
                j += 1

    # Agregar los elementos restant
    resultado.extend(izq[i:])
    resultado.extend(der[j:])
    return resultado


# Programa principal 
if __name__ == "__main__":
    # Lista de ejemplo(puedes modificarla o pedr input al usuario)
    tareas = [
        Tarea("Diseñar interfaz", 2, 5),
        Tarea("Escribir documentación", 5, 2),
        Tarea("Revisar código", 2, 3),
        Tarea("Pruebas unitarias", 1, 4),
        Tarea("Implementar API", 1, 6)
    ]
    print("===Lista original de tareas:")
    for t in tareas:
        print(" -", t)
    ordenadas = merge_sort(tareas)
    print("===Lista ordenada por prioridad y tiempo:")
    for t in ordenadas:
        print(" -", t)
