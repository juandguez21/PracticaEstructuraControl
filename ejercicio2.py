#Condicional múltiple y anidada

#elif (else if) - agrega rams intermedias

#Clasificacor de calificaciones 

nota = float(input("Calificación (0-10): "))

if nota < 0 or nota >10:
    print("Calificación inválida")
elif nota >=9.0:
    letra = "A - Excelente"
elif nota >=8.0:
    letra = "B - Bien"
elif nota >=7.0:
    letra = "C - Suficiente"
elif nota >=6.0:
    letra = "D - Aprobado mínimo"
else:
    letra ="F - Reprobado"

if 0 <= nota <=10:
    print(f"Nota: {nota:.1f} -> {letra}")

#Tu turno: Agrega  un mensaje que diga cuántos puntos le faltan para subir de letra. 
# Por ejemplo, si obtuvo 7.2 (letra C), necesita 0.8 puntos para llegar a la B.

#Ejercicio
#Condicional anidada: Sistema de acceso
#Usuario correcto Y contraseña correcta. Si el usuario falla, ni siquiera revisa #la contraseña.

# ── Ejercicio 5: if anidado — sistema de acceso ───────────────
USUARIO_CORRECTO    = "admin"
CONTRASENA_CORRECTA = "1234"

usuario    = input("Usuario: ")
contrasena = input("Contraseña: ")

if usuario == USUARIO_CORRECTO:
    # Solo llegamos aquí si el usuario es correcto
    if contrasena == CONTRASENA_CORRECTA:
        print("Acceso concedido. Bienvenido.")
    else:
        print("Usuario correcto pero contraseña incorrecta.")
else:
    print("Usuario no reconocido.")

#Tu turno: Reescribe el Ejercicio  usando una sola condición con and en lugar del if anidado. Luego compara las dos versiones: 
# ¿cuál da mensajes de error más específicos y por qué?
