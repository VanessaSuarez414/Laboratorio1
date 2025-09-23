# Se le pide al usuario el monto total de la compra
compra = int(input("Digite el monto de su compra: "))

# Variables de las respuestas
rta = "Si"
rtaa = "No"

# Se asigna la variable al código especial
codespecial = 123456789

#VIP o código especial?
vip = str(input("¿Usted es miembro VIP? (Si o No): "))
cod = str(input("¿Usted tiene algún código especial? (Si o No): "))

# Inicializar descuento
total = compra

# Se aplican las condiciones
if compra >= 100 and vip == rta and cod == rta: #Si cumple con las tres condiciones
    ver = int(input("Digite el código especial: "))
    if ver == codespecial:
        total = (compra-(compra * 0.35))  #Desxcuento acumulado: 35%
    else:
        print("El código es incorrecto.") #Si el codigo ingresado es incorrecto, entonces el descuento acumulado es de 30%
        total = (compra-(compra*0.30))   

elif compra >= 100 and vip == rta:  #Si cumple con la compra y el vip, su descuento acumulado es de:30%
    total = (compra -(compra* 0.30))   

elif compra >= 100 and cod == rta:
    ver = int(input("Digite el código especial: "))
    if ver == codespecial:
        total = (compra-(compra * 0.25))   #Descuento acumulado: 25%
    else:
        print("El código es incorrecto.")
        total = (compra-(compra * 0.20))   # Si el codigo es incorrecto, solo aplica el de la compra>=100

elif vip == rta and cod == rta:
    ver = int(input("Digite el código especial: "))
    if ver == codespecial:
        total = (compra-(compra * 0.15))  
    else:
        print("El código es incorrecto.")
        total = (compra-(compra * 0.10))   

elif compra >= 100:
    total = (compra-(compra * 0.20))   

elif vip == rta:
    total = (compra-(compra * 0.10))

elif cod == rta:
    ver = int(input("Digite el código especial: "))
    if ver == codespecial:
        total = (compra-(compra * 0.05))
    else:
        print("El código es incorrecto.")

# Mostrar resultado final
print(f"El total a pagar de su compra es: {total}")