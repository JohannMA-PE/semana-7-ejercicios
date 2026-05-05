secreto = "1234"
intento = ""

while intento != secreto:
    intento = input(" introduce la contraseña ")
    if intento != secreto:
        print("Contraseña incorrecta. Intentalo de nuevo.")


print("Bienvenido al sistema")