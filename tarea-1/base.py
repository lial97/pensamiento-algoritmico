"""
- El impuesto vehicular se causa anualmente según los parámetros descritos en la imagen 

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


def motocicletas(cilindraje,avaluo_moto):

    try:

        if cilindraje  <= 125:

            tarifa = ( 0 * avaluo_moto ) / 100
            return tarifa

        elif cilindraje > 125:

            tarifa = ( avaluo_moto * 1.5 ) / 100
           return tarifa

    except:
        print("dato ingresado fuera del parametro!")
        return False



def  vehiculos_particular(avaluo_vehiculo):

    try:
    
        if avaluo_vehiculo <= 40000000:

            tarifa = ( avaluo_vehiculo * 1.5 ) / 100
            return tarifa

        #Aca lo he hecho tal como es en el la rubirca hay un pequeño error logico 
        #dice  Entre $ 41,000,000 y $ 100,000,000 2.5% pero la sentencia anterior dice
        #Hasta $ 40,000,000  
        #segun a guia no se contepla el ragon desde 40.000.001 hasya 40.999.999 
        #sin enbargo he decido hacerlo tal cual como esta el ejercicio.


        elif avaluo_vehiculo >= 41000000 and avaluo_vehiculo <= 100000000:
        
            tarifa = ( avaluo_vehiculo * 2.5 ) /100
            return tarifa

        elif avaluo_vehiculo > 100000000:

            tarifa = ( avaluo_vehiculo * 3.5 ) / 100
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


def fecha():
    print("Bienvenido para continuar ingrese la fecha\nPrimero ingrese el dia y luego el mes.\nDIA: 12\nMES: 5")
    
    while True:

        mes = int(input("Ingrese el mes: "))

        if mes > 0 and mes <= 12:

            dia = int(input("ingrese el dia: "))

            match mes:

                case 4 | 6 | 9 | 11:

                    if 1 <= dia <= 30:
                        return dia,mes
                    else:
                         print("los meses 4, 6, 9, 11 solo tienen 30 dias!")

                case 1 | 3 | 5 | 7 | 8 | 10 | 12:

                    if 1 <= dia <= 31:
                        return dia,mes
                    else:
                        print("dia ingresado no valido!")
                        print("los meses  1, 3, 5, 7, 8, 10, 12 solo tienen de 31 dias!")

                case 2:

                    if 1 <= dia <= 29:
                        return dia,mes
                    else:
                        print("dia ingresado no valido!")
                        print("Febrero solo tiene de 28 a 29 dias!")

                case _:
                    print("fecha no valida!")
        
        else:
            print("mes ingresado invalido!")
            print("ingrese un numero entero del 1 al 12 ")



def menu():
    
    while True:
    
        print("1. MOTOCICLETAS.\n 2. VEHUCULOS PARTICULARES.\n3. VEHUCULOS PUBLICOS")    
        opcion = int(input("Escoja una de las opciones: "))
        
        match opcion:

            case 1:

                cilindraje_moto = int(input("Ingrese el cilinaje de la motocicleta: "))
                valor = float(input("Ingrese el valor de la motocicleta"))

                valor = motocicletas(cilindraje_moto, valor)
                return valor


            case 2:

                valor_vehiculo = float(input("Ingrese el valor del Vehiculo: "))

                valor = vehiculos_particular(valor_vehiculo)
                return valor

            case 3:

                valor_vehiculo = float(input("Ingrese el valor del Vehiculo: "))

                valor = vehiculos_publicos(valor_vehiculo)
                return valor

            case _:
                print("Opción no válida. Ingrese 1, 2 o 3.")
                continue




print("------------------------ GOBERNACION DE ANTIOQUIA ---------------------------------")
print("\n")

dia,mes = fecha()

if mes < 3:

    if mes == 3 and dia <=20:
        
        valor = menu()
        descuento = ( valor * 7 ) / 100

        print(f"Por haber heco el pago el { dia } - { mes } has obtenido un descuento del 7%\nequivalente a { descuento } ")

        pago = valor - descuento
        
        print(f"El pago es de ${ pago } ")

    else:
        valor = menu()
        print(f"El pago es de ${ valor } ")

elif mes > 3 and mes <= 7:

    if mes == 7 and dia <= 17:

        valor = menu()
        print(f"El pago es de ${ valor } ")

    else:

        valor = menu()
        sancion = (valor * 50) / 100
        total = valor + sancion

        print(f"Por haber heco el pago el { dia } - { mes }.\npor pagar fuera de termino has optenido una multa,\ndel 50% equivalente a { sancion } ")

        print(f"El pago es de ${ total } ")
else : 

    valor = menu()
    sancion = (valor * 50) / 100
    total = valor + sancion

    print(f"Por haber heco el pago el { dia } - { mes }.\npor pagar fuera de termino has optenido una multa,\ndel 50% equivalente a { sancion } ")

    print(f"El pago es de ${ total } ")

    







