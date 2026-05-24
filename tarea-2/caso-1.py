'''
Desarrolle una función que calcule el valor de las cuotas a pagar por la compra 
de televisores en (Flamingo), esta se calcula dividiendo el valor del televisor por 
el número de cuotas seleccionado y se agrega el valor porcentual (del valor total) 
establecido de acuerdo con la siguiente tabla:

Valor Televisor                  | 1 a 6 | 7 a 10 | 11 a 18 | 19 a 24 | 25 a 48 |
----------------------------------------------------------------------------------
Entre $ 500.000 y $ 1.000.000    |   02% |    04% |     06% |     08% |     10% |
Entre $ 1.000.001 y $ 1.500.000  |   03% |    05% |     07% |     09% |     11% |
Entre $ 1.500.001 y $ 2.000.000  |   04% |    06% |     08% |     10% |     12% |
Entre $ 2.000.001 y $ 3.000.000  |   05% |    07% |     09% |     11% |     13% |
Más de $ 3.000.000               |   06% |    08% |     10% |     12% |     14% | 

'''
#Diccionario con los valores de las cuotas y su porcientaje
porcientaje = {

    "1 a 6": [2, 3, 4, 5, 6],
    "7 a 10": [4, 5, 6, 7, 8],
    "11 a 18": [6, 7, 8, 9, 10],           
    "19 a 24": [8, 9, 10, 11, 12],
    "25 a 48": [10, 11, 12, 13, 14]
}

#primer menu del usuario para el ingreso de los datos
def menu_usuario():
    try:
        marca = input("Ingrese la marca del televisor: ")
        pulgadas = input("Ingrese cuantas pulgadas es: ")
        presio = float(input("Ingrese el valor del Televisor: "))
        cuotas = int(input("Ingrese las cuotas: "))
        calculadora(presio, cuotas, marca, pulgadas)

    except ValueError:
        print("El dato ingresado no es valido!")


# un metodo calculadora para determinal cual sera el porcientaje 
def calculadora(presio, cuotas, marca, pulgadas):
    # El índice indica la fila de la tabla según el precio
    if 500000 <= presio <= 1000000:
        indice = 0
    elif presio <= 1500000:
        indice = 1
    elif presio <= 2000000:
        indice = 2
    elif presio <= 3000000:
        indice = 3
    else:
        indice = 4

    financiacion_cuotas(cuotas, presio, indice, marca, pulgadas)


#se crea un metodo para calcular el valor del finaciamiento
def financiacion_cuotas(cuotas, presio, indice, marca, pulgadas):

    # Determinar qué columna usar
    # Usando un diccionaro con la logica de un matrix
    if 1 <= cuotas <= 6:
        clave = "1 a 6"
    elif cuotas <= 10:
        clave = "7 a 10"
    elif cuotas <= 18:
        clave = "11 a 18"
    elif cuotas <= 24:
        clave = "19 a 24"
    elif cuotas <= 48:
        clave = "25 a 48"
    else:
        print("Número de cuotas no válido (máximo 48)")
        return
    
    #se hace el calculo de el valor de la financiacion
    #valor de cuotas y cuanto es el interes y se imprime un lista con todas la cuotas
    porcentaje_decimal = porcientaje[clave][indice] / 100
    valor_interes = presio * porcentaje_decimal
    valor_cuota = (presio + valor_interes) / cuotas

    # lista_pagos 
    lista_pagos = []

    for i in range(cuotas):
        lista_pagos.append(valor_cuota)


    print(f"TELEVISOR: {marca}\nTAMAÑO: {pulgadas}\"")

    for i, pago in enumerate(lista_pagos, start=1):
        print(f"cuota #{i:<10} ${pago:,.0f}")

    # Resumen al final
    print(f"\nValor: ${presio:,.0f}")
    print(f"Valor financiado: ${presio + valor_interes:,.0f}")
    print(f"Tasa de interés: {porcientaje[clave][indice]}%")

print("--- FLAMINGO ")
menu_usuario()

#para finalizar no si es un error de logica mia pero si una persona
#paga en una sola cuota no deberia pagar los intereses
#se puede corregir creando un nueva clave en el diccionario
#donde aloje el valor 0 para que no se le cobre interese a el comprador
#pero solo es algo que puede mejorase porque no tiene sentido que si alguien
#paga de contado debe pagar en una sola cuota
#tambien puede ser que el uso del software este solo disponiblee
#para cuando lleven a credito, ejemplo el pago de una 1 sola cuota 
#30 dias despues de haber llevadose el producto, en ese caso todo estaria perfecto

