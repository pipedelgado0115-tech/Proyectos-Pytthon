#===================================================
# Nombre del estudiante: Luis Felipe Ramos Delgado
# Grupo: 213022_592
# Programa: Fundamentos de programación
# ===================================================

# Problema 4 -Videoteca digital
# Conteo de titulos populares y actuales

#1 Matriz con los 7 titulos
catalogo = [
    ["Matrix", 1999, 9, "Ciencia ficción"],
    ["Interstellar", 2014, 8, "Ciencia ficción"],
    ["Toy story", 1995, 9, "Animación"],
    ["Joker", 2019, 8, "Drama"],
    ["Cars", 2006, 7, "Animación"],
    ["Rapido y furioso", 2001, 8, "Acción"],
    ["Son como niños", 2010, 6, "Comedia"],

]

#2 Función que cuenta los titulos

umbral = 8
año_limite = 2015

def contar_titulos(matriz, umbral, año_limite): 
    contador = 0
    for fila in matriz:
        año = fila[1]
        calificación = fila[2]

# calificación >= umbral y año >= limite
        if calificación >= umbral and año >= año_limite:
             contador += 1
    return contador

#3 Los criterios definidos

umbral = 8
año_limite = 2015

#4 Mostrar resultado

total= contar_titulos(catalogo, umbral, año_limite)
print("Total de titulos que cumplen con ambos criterio:", total)
