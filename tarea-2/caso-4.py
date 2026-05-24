'''
Un  profesor  desea  registrar  las  notas  obtenidas  por  20  de  sus  estudiantes, 
discriminando si son hombres o mujeres. Se requiere un programa que capture 
la nota y el sexo (1: para hombres y 2: para mujeres) y realice un promedio para 
cada uno de los tipos. Al final debe indicar cuál de los dos (hombres o mujeres) 
tuvo un mejor desempeño
'''

import os
import random

lista_hombres = []
lista_mujeres = list()
iterador = 1

promedio_hombres = 0
promedio_mujeres = 0



'''
se crear las variables y 2 listas tambien hago uso de la libreria os para hacer un clear en la terminal y tener menos ruido
hago uso de la libreria ramdon para eviatar llenar las notas a mano y hacer mas rapido y facil la correpcion de la logica del codigo.
las dejate comentadas por si quier hacer uso de ellas.


he metido todo el un ciclo while para que mientas el iterador sea menor que 20 se ejecute el programa he agreado un else donde se contenplan los errores del usuario
selecion = input("Ingrese el sexo del estudiante: ")) origianlmente esta lina la estaba usando como un string y en el if usaba un == '1' pero de esa manera no puedo usar la librea ramdon
asi que como no genera diferancia si el dato ingresado lo trabajo como str o un int 
'''


while iterador <= 20:

    print(f"Estudiante {iterador}")
    print("1: para hombres y 2: para mujeres")
    #selecion = int(input("Ingrese el sexo del estudiante: "))
    selecion = random.randint(1,2)

    iterador += 1

    if selecion == 2:

        nota = random.randint(1,1000) 
        #nota = float(input("Ingrese la nota: "))
        lista_mujeres.append(nota)

        os.system('clear' or 'cls')

    elif selecion == 1:

        #nota = float(input("Ingrese la nota: "))
        nota = random.randint(1,1000)
        lista_hombres.append(nota)
        os.system('clear' or 'cls')
    
    else: 
        print("Seleccion invalida intente nuevamente!")
        iterador -= 1

for i in range(len(lista_mujeres)):

    promedio_mujeres += lista_mujeres[i]

for i in range(len(lista_hombres)):

    promedio_hombres += lista_hombres[i]

puntaje_mujeres = promedio_mujeres / len(lista_mujeres)
puntaje_hombres = promedio_hombres / len(lista_hombres)


print(f"         HOMBRES --------------- MUJERES")
print(f"Promedios: {puntaje_hombres:.2f} ---------------- {puntaje_mujeres:.2f}")
