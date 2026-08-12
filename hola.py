# ============================================
# GUÍA DE ESTUDIO - Listas en Python
# ============================================

# --------------------------------------------
# QUÉ ES UNA LISTA
# Una lista guarda varios datos juntos, en orden,
# y se puede modificar (agregar, quitar, cambiar)
# --------------------------------------------
frutas = ["manzana", "pera", "uva"]
print(frutas)


# --------------------------------------------
# ACCEDER A UN ELEMENTO
# Cada elemento tiene una posición (índice), 
# empezando desde 0
# --------------------------------------------
print(frutas[0])  # "manzana"
print(frutas[1])  # "pera"


# --------------------------------------------
# AGREGAR UN ELEMENTO
# .append() agrega al final de la lista
# --------------------------------------------
frutas.append("sandia")
print(frutas)


# --------------------------------------------
# RECORRER TODA LA LISTA
# --------------------------------------------
for fruta in frutas:
    print(fruta)


# --------------------------------------------
# FUNCIONES ÚTILES CON LISTAS DE NÚMEROS
# --------------------------------------------
numeros = [10, 20, 30, 40]
print(sum(numeros))    # Suma todos: 100
print(len(numeros))    # Cuenta cuántos hay: 4
print(sum(numeros) / len(numeros))  # Promedio: 25.0


# --------------------------------------------
# EJEMPLO RESUELTO: registro de notas
# --------------------------------------------
notas = []
continuar = "s"

while continuar == "s":
    nota = float(input("Ingresa una nota: "))
    notas.append(nota)
    continuar = input("¿Agregar otra nota? (s/n): ")

promedio = sum(notas) / len(notas)
print(f"Tu promedio es: {promedio}")


# --------------------------------------------
# PARA QUIEN QUIERA IR MÁS ALLÁ (opcional)
# List comprehension - forma corta de crear listas
# --------------------------------------------
numeros = [1, 2, 3, 4, 5]
cuadrados = [n**2 for n in numeros]  # Eleva cada número al cuadrado
print(cuadrados)  # [1, 4, 9, 16, 25]

# Es una forma más corta de escribir:
# cuadrados = []
# for n in numeros:
#     cuadrados.append(n**2)