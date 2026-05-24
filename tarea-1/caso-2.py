'''Elabore un algoritmo que imprima los enteros desde N hasta 1 de la siguiente manera.
...55555, 4444, 333, 22, 1'''

print("¡Hola. bienvenido!. este programa que inprime desde 'N' numero hasta 1\ndebes ingresar un numero entero \n y este lo imprimira hasta el 1 ejemplo \n...55555, 4444, 333, 22, 1")


n = int(input("Ingresa un numero entero: "))

x = n 
numero = str(x)

for i in range(n):
    
    print( numero * x )

    x = x - 1
    numero = str(x)
       

input("Fin...")

#hay un propieda de python que te permite imprimir una cadena de texto n cantidad de veces 
"""ejemeplo si yo hago un print y multiplico esa cadena de texto esta se imprimira esa cantidad de veces. es una 
curiosidad nunca pense usarla realmente, print(" hola" * 10 ) te imprime el hola 10 veces. dicho esto 
es lo que usado le pido a el usuario el numero que y esto lo meto dentro de un ciclo for y convierto
el numero a un string para usar esta propiedad y cada vez que se repiete le resto 1 a el numero ingresado por el usuario 
y lo convierto nuevamente a una cadena de texto"""






