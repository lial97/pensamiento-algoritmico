"""Una empresa ha decidido, realizar aumentos de salario a sus trabajadores de
acuerdo con las siguientes categorías.
∙ Sindicalizado 20%
∙ De confianza 10%
∙ Alto directivo 5%
∙ Ejecutivo 1%"""


print("Bienvenido vamos a cacular los salarios de los trabajadores")
opcion = int(input("1.) Sindicalizado\n2.) De confianza\n3.) Alto directivo\n4.) Ejecutivo.\n. "))

match opcion:
    case 1:

        salario = float(input("Ingrese el salirio del trabajador. "))

        incremento = ( salario * 20 ) /100
        nuevo_salario = incremento + salario
        porcientaje = 20



    case 2:

        salario = float(input("Ingrese el salirio del trabajador. "))

        incremento = ( salario * 10 ) /100
        nuevo_salario = incremento + salario
        porcientaje = 10


    case 3:

        salario = float(input("Ingrese el salirio del trabajador. "))

        incremento = ( salario * 5 ) /100
        nuevo_salario = incremento + salario
        porcientaje = 5

    case 4:

        salario = float(input("Ingrese el salirio del trabajador. "))

        incremento = ( salario * 1 ) /100
        nuevo_salario = incremento + salario
        porcientaje = 1


    case _:

         print("Opcion ingresada no valida! ")


print(f"El salario actual del trabajador es de {salario}. mas un incremeto del {porcientaje}%\nel nuevo salario es de {nuevo_salario} ")
