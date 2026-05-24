"""Se considera que un IMC menor de 18,5 no es bueno, corresponde a una
persona muy delgada. Un IMC mayor de 25 significa que la persona está en
sobrepeso. Un IMC de más de 30 implica obesidad. Entre 18,5 y 25 es un IMC
saludable.
Diseñemos un programa que indique el IMC y el estado de su peso. Para n
cantidad de personas.
El programa debe mostrar un mensaje que diga si está muy delgado, si el peso
es saludable, si esta en sobrepeso o en obesidad"""


def imc(peso,altura):

    indice = peso / ( altura ** 2 )

    if indice < 18.5:

        estado = "Bajo peso"
        return indice, estado

    elif indice > 18.5 and indice <= 24.9:
        
        estado = "Peso normal"
        return indice,estado
    
    elif indice > 24.9 and indice <= 29.9:


        estado = "sobrepeso"
        return indice,estado

    else:
        estado = "obesidad"
        return indice,estado 



print("Bienvendio vamos a calcular el idice de masa corporal")
n = int(input("Cuantas personas se van calcular: "))

for i in range(n):
    
    altura = float(input(f"Ingrese la altura de la persona en metros #{i+1}: ")) 
    peso = float(input(f"Ingrese el peso de la persona #{i+1} en kilogramos: "))
    
    indice, estado = imc(peso,altura)
    print(f"la persona #{i+1}. mide {altura} y pesa {peso}. lo que indica que su IMC es: {indice:.2f} y su estado es: {estado} ")







