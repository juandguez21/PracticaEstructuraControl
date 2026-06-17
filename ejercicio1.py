# Python usa la sangría (espacios al inicio de la línea) para delimitar bloques de código.{}, Python usa 4 espacios por nivel. 
# Esta es la diferencia visual más importante entre python y otros lenguajes.

#if condicion:
#   instruccion1
#else:
#    instruccion2

#Toda estructura de control termina su primera línea con dos puntos ":". Los dos puntos le dicen Python: el bloque de 
# esta estructura comienza en la siguiente línea. Si se omiten, Python genera SyntaxError: expected ':'

#= asignar un valor
#== comparar dos valores Igual que
#!= Diferente de
#> Mayor que / >= Mayor o igual
#< Menor que / <= Menor o igual
# and Ambas condiciones True / or Al menos una es true / not Negación lógica

#IF ejecuta un bloque únicamente si la condición es True. Si la condición es False, el bloque se salta por completo 
# y el programa continúa. Solo tiene una rama posible.

#SI condicion ENTONCES
#   Instrucción
#FIN SI
    #SI FALSE -> Se omite el bloque

#CONDICIÓN SIMPLE

nota = 8.5

if nota >=6.0:
    print("El alumno aprobó")

print("Fin del programa")

#CONDICIONAL DOBLE - IF/ELSE
#El else garantiza que SIEMPRE se ejecuta algo. Sin importar si la condición es True o False, 
# el programa toma uno de los dos caminos. Nunca quedan casos sin respuesta.

#Ejercicio 2

CALIFICACION_MINIMA = 7.0

nota = float(input("Ingresa tu calificación"))

if nota >= CALIFICACION_MINIMA:
    print(f"Aprobado con {nota:.1f}")
else:
    print(f"Reprobado con {nota:.1f}")
    faltaron = CALIFICACION_MINIMA - nota
    print(f"Te faltaron {faltaron:.1f} puntos para aprobar")
    

#Condiciones compuestas: and / or en acción

edad = int(input("Tu edad: "))
tiene_ine = input("¿Tienes INE (si/no): ")

if edad >= 18 and tiene_ine == "si":
    print("Puedes votar")
else:
    print("No puedes votar aún")


#Validación de rango con 'and' y 'or'
calificacion = float(input("Calificación (0-10) "))

if calificacion <0 or calificacion >10:
    print("Calificación fuera de rango")
else:
    print(f"calificacion registrada: {calificacion:.1f}")

#Tu turno: Crea una condición que verifique si un año es bisiesto. Un año es bisiesto si es divisible entre 4, 
# Y si es divisible entre 100, también debe ser divisible entre 400. Pista: usa el operador % (módulo).
