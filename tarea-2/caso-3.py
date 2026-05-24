'''
Una ama de casa requiere comprar 15 productos, para ello se necesita que usted 
como programador realice un algoritmo que capture el precio de cada producto 
y  que  indique  cuantos  productos  costaron  menos  de  10000  y  10000  o  más. 
Además, debe de indicar el total de la compra
'''

#import random

comprando = True
contador_1000 = 0
contador = 0
valor = 0
presio_productos = []

while comprando == True:

    try:
        ingreso_presio = float(input("Ingrese el valor del producto: "))

        #ingreso_presio = random.randint(1000, 100000)
        presio_productos.append(ingreso_presio)

        if ingreso_presio <= 10000:

            contador_1000 += 1

        else:

            contador += 1


        if len(presio_productos) == 15:

            comprando = False

    except ValueError:

        print("Valor ingresado no valido!")
        print("Ingrese nuevamente el presio")

for i in range(len(presio_productos)):

    print(f"Producto #{i} ${presio_productos[i]}")
    valor += presio_productos[i]

print(f"Valor total de la compra: {valor:,.2f}")
print(f"Hay {contador_1000} que costaron menos o $10.000 y {contador} que costaron mas de $10.000")


