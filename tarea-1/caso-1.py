#Realizar un algotimo que calcule la media de N numeros ingresados por tecaldo. calculo de la media

numero = 0

print("¡Hola. bienvenido!. este programa calcula la media de 'N' numeros \ningresados por el usuario. \n primero debera ingresar cuantos numero ingresara \n luego ingrese los numero a calcular")

n = int(input("¿Cuantos numero va a calcular?: "))

for i in range(n):
    numero = float(input(f"Ingrese el numero { i + 1 }: ")) + numero

print(f"el promedio de #{ n } ingresados es de : { numero / n } ")
input("Fin...")

'''este algoritmo lo primero que hace es inicializar la variable numero en 0
porque si esta no se inicializa da error en ciclo ya que cuando las variables no se inicializan 
tienen a tener valor de null por eso puede generar problemas al hacer el calculo, luego hice un ciclo for
para que se repita n cantidad de veces y la variable numero se sume lo que valia mas el numero que ingresa el usuario
ayudando a que el codigo reutilize la varible y no genere colapso de memorio, se puede intentar hacer con un array o lista
pero si el usuario decide ingresar 1000 numero eso puede consumir la memoria. considero que las soluciones entre mas simples
mejores son '''




