"""El impuesto vehicular se causa anualmente según los parámetros descritos en la imagen 

Vehículos particulares                    Rangos de avalúo                     Tarifa
---------------------------------------------------------------------------------------
Todos los automóviles, camperos,
camionetas, station wagon,
vehículos de carga y de pasajeros        Hasta $ 40,000,000                  1.5%

                                          Entre $ 41,000,000 y $ 100,000,000 2.5%

                                          Más de $ 100,000,000               3.5%


Motocicletas                             Rangos de avalúo                     Tarifa
---------------------------------------------------------------------------------------
Menos de 125 cm3                         Todos los avalúos                   0%

De más de 125 cm3                        Todos los avalúos                   1.5%


Vehículos públicos                       Rangos de avalúo                     Tarifa
---------------------------------------------------------------------------------------
Todos los vehículos                      Todos los avalúos                   0.5%

Para el caso de Antioquia se presentan las siguientes condiciones para el pago
del impuesto vehicular:

- 7% de descuento en el impuesto de vehículo hasta el 20 de marzo.
- Entre el 21 de marzo y el 17 de julio, los contribuyentes no recibirán ningún
beneficio económico y tampoco recibirán sanción.

-Desde el 18 de julio en adelante se deberá pagar sanción por
extemporaneidad equivalente a un 50%.

- Realizar un algoritmo ingresando la fecha por teclado y dando solución a las
restricciones expresadas, capture la información necesaria para solucionar el
ejercicio."""



#se definie un metodo para cada caso posible 1 para motos, otro para carros normales y otro para carros del servicio publico 
def motocicletas(cilindraje, avaluo_moto):
    try:
        if cilindraje <= 125:
            tarifa = (0 * avaluo_moto) / 100
            return tarifa
        elif cilindraje > 125:
            tarifa = (avaluo_moto * 1.5) / 100
            return tarifa
    except:
        print("Dato ingresado fuera del parametro!")
        return False


def vehiculos_particular(avaluo_vehiculo):
    try:
        if avaluo_vehiculo <= 40000000:
            tarifa = (avaluo_vehiculo * 1.5) / 100
            return tarifa

            
        #Aca lo he hecho tal como es en el la rubirca hay un pequeño error logico 
        #dice  Entre $ 41,000,000 y $ 100,000,000 2.5% pero la sentencia anterior dice
        #Hasta $ 40,000,000  
        #segun a guia no se contepla el ragon desde 40.000.001 hasya 40.999.999 
        #sin enbargo he decido hacerlo tal cual como esta el ejercicio.


        elif avaluo_vehiculo >= 41000000 and avaluo_vehiculo <= 100000000:
            tarifa = (avaluo_vehiculo * 2.5) / 100
            return tarifa
        elif avaluo_vehiculo > 100000000:
            tarifa = (avaluo_vehiculo * 3.5) / 100
            return tarifa
    except:
        print("Dato ingresado fuera del parametro!")
        return False


def vehiculos_publicos(avaluo_vehiculo):
    try:
        tarifa = (avaluo_vehiculo * 0.5) / 100
        return tarifa
    except:
        print("Dato ingresado fuera de parametro!")
        return False

#de cra un meto para la cuando usuario ingrese una fecha esta sea valida
#no ocurran cosa como  57 del mes 87 
def fecha():
    print("Bienvenido, ingrese la fecha.\nPrimero el dia y luego el mes.\nEjemplo - DIA: 12  MES: 5") 

    while True:
        mes = int(input("Ingrese el mes: "))

        if mes > 0 and mes <= 12:
            dia = int(input("Ingrese el dia: "))

            match mes:
                case 4 | 6 | 9 | 11:
                    if 1 <= dia <= 30:
                        return dia, mes
                    else:
                        print("Los meses 4, 6, 9, 11 solo tienen 30 dias!")

                case 1 | 3 | 5 | 7 | 8 | 10 | 12:
                    if 1 <= dia <= 31:
                        return dia, mes
                    else:
                        print("Dia ingresado no valido!")
                        print("Los meses 1, 3, 5, 7, 8, 10, 12 tienen 31 dias!")

                case 2:
                    if 1 <= dia <= 29:
                        return dia, mes
                    else:
                        print("Dia ingresado no valido!")
                        print("Febrero solo tiene de 28 a 29 dias!")

                case _:
                    print("Fecha no valida!")
        else:
            print("Mes ingresado invalido!")
            print("Ingrese un numero entero del 1 al 12.")

#una funcion menu para redigir todo los prosesos a sus respectivas funciones 
def menu():
    while True:
        print("1. MOTOCICLETAS\n2. VEHICULOS PARTICULARES\n3. VEHICULOS PUBLICOS")
        opcion = int(input("Escoja una de las opciones: "))

        match opcion:
            case 1:
                cilindraje_moto = int(input("Ingrese el cilindraje de la motocicleta: "))
                avaluo_moto = float(input("Ingrese el valor de la motocicleta: "))
                valor = motocicletas(cilindraje_moto, avaluo_moto)
                return valor

            case 2:
                valor_vehiculo = float(input("Ingrese el valor del vehiculo: "))
                valor = vehiculos_particular(valor_vehiculo)
                return valor

            case 3:
                valor_vehiculo = float(input("Ingrese el valor del vehiculo: "))
                valor = vehiculos_publicos(valor_vehiculo)
                return valor

            case _:
                print("Opcion no valida. Ingrese 1, 2 o 3.")
                continue

print("------------------------ GOBERNACION DE ANTIOQUIA ---------------------------------")
print()

dia, mes = fecha()

valor = menu()

#descuento por pagar a tiempo antes de la fecha limite 
if mes < 3 or (mes == 3 and dia <= 20):

    descuento = (valor * 7) / 100
    pago = valor - descuento

    print(f"Por haber realizado el pago el {dia}-{mes} obtuvo un descuento del 7%")

    print(f"Descuento: ${descuento:,.0f}")
    print(f"Total a pagar: ${pago:,.0f}")


#pagp normal 
elif (mes == 3 and dia >= 21) or mes in [4, 5, 6] or (mes == 7 and dia <= 17):

    print(f"Total a pagar: ${valor:,.0f}")


#se aplica multa por fuera de terminos 
else:

    sancion = (valor * 50) / 100
    total = valor + sancion

    print(f"Por haber realizado el pago el {dia}-{mes} tiene una multa del 50%")

    print(f"Sancion: ${sancion:,.0f}")
    print(f"Total a pagar: ${total:,.0f}")
