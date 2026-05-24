'''
Crear una lista llamada `NumAleatorios = []` en la cual usando un ciclo `For` se 
registren mil numeros aleatorios entre `100` y `999`. Elabore una función que 
reciba la lista `NumAleatorios` y retorne una cadena de texto en donde detalle 
los siguientes procedimientos realizados: 
 
-Determinar el menor número de la lista. 
-Determinar el promedio de los números múltiplos de 3. 
-Determinar cuántos números terminan en 2 y 8 
-Determinar el promedio de todos los números.

'''
# se hace uso de la libreria random para generear los numeros
# se crean las variables y se inicializan en 0 ya que si estas no estan creadas no puedo usar el suma += 1 porque como no esa creada 
# su valor en null y generea un error
import random

num_aleatorio = list()
numero_3 = 0
numero_2 = 0
suma_3 = 0
suma = 0

#se usa un bucle for para metar los numeros generados a la lista 
for i in range(1000):

   numero = random.randint(100, 999)
   num_aleatorio.append(numero)

num_aleatorio.sort() # se una la funcion .sort para organizar la lista de menor a mayor 
 
for i in range(len(num_aleatorio)):

    suma += num_aleatorio[i] 
   
    if num_aleatorio[i] % 3 == 0:
        
        numero_3 += 1
        suma_3 += num_aleatorio[i]
      
    if num_aleatorio[i] % 10 in (2, 8):

        numero_2 += 1
        
# se usan 2 condicionales para determinar los numeros multiplos de 3 y los que terminan en 2 y 8
      


promedio_3 = suma_3 / numero_3
promedio = suma / len(num_aleatorio)


print(f"Numeros aleatorios Generados: {str(num_aleatorio)} ")
print(f"El numero menor de la lista es: {num_aleatorio[0]} ")
print(f"Numeros multiplos de 3: { numero_3 }")
print(f"Premedio de los numeros multiplos de 3:  {promedio_3:.2f}")
print(f"Hay {str(numero_2)} que terminan en 2 y 8")
print(f"El promedio de los numeros generados es: {promedio}")

#
