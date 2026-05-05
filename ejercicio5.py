while True:
    num = int(input("ingrese un numero: "))

    if 1<= num <=100:
        break
    else:
        print("Numero no valido. Intente otra vez")
print("numero valido:", num)