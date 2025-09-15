#bienvenda
print("bienvenido a calculix app")

# variable de usuario y funcion  de entrada
nombre=0
nombre=input("ingrese su nombre:")

print("hola bienvenido " + nombre +" al menu principal")

#funciones del programa de calculix

#funciones de calculadora 

#clase 

class aritmetica:
#suma
    def sumar():
        try:
            # Pide varios números separados por espacio
            entrada = input("Ingresa los números separados por espacio: ")

            # Convierte la entrada en una lista de floats
            numeros = [float(n) for n in entrada.split()]

            # Suma los números de la lista
            total = sum(numeros)

            # Si la suma es un número entero (ej. 15.0), lo muestra como entero
            if total.is_integer():
                print(f"La suma es: {int(total)}")
                return int(total)
            else:
                print(f"La suma es: {total}")
                return total

        except ValueError:
            print("Error: Debes ingresar números válidos (enteros o decimales)")
            return None





    #resta 

    def restar():
        try:
            #entrada de datos 
            entrada = input("Ingresa los números separados por espacio: ")
            #condicional para entrada de datos
            if not entrada.strip():
                print("No ingresaste ningún número.")
                return 0
            #agregado variable lista de numeros  asignando a entrada y 
            # convirtiendo en lista con .split()
            lista_numeros = entrada.split()
            #convertir en float cada numero que esta lista_numeros y agregar a  numeros
            numeros = [float(n) for n in lista_numeros]
            #operacon y logica  de resta 
            resultado = numeros[0]
            for n in numeros[1:]:
                resultado -= n
            #si la suma es entero lo muestra como entero 
            if resultado.is_integer():
                resultado = int(resultado)
            print(f"La resta es: {resultado}")
            return resultado
        except ValueError:
            print("Error: Debes ingresar números válidos (enteros o decimales)")
            return None



    #multiplicacion 
    def multiplicar():
        try:
        #entrada de datos 
            entrada = input("Ingresa los números separados por espacio: ")
            #condicional para entrada de datos
            if not entrada.strip():
                print("No ingresaste ningún número.")
                return 0
            #agregado variable lista de numeros  asignando a entrada y 
            # convirtiendo en lista con .split()
            lista_numeros = entrada.split()
            #convertir en float cada numero que esta lista_numeros y agregar a  numeros
            numeros = [float(n) for n in lista_numeros]
            #operacon y logica  de multiplicacion 
            resultado = numeros[0]
            for n in numeros[1:]:
                resultado *= n
            #si la suma es entero lo muestra como entero 
            if resultado.is_integer():
                resultado = int(resultado)
            print(f"La multiplicacion es : {resultado}")
            return resultado
        except ValueError:
            print("Error: Debes ingresar números válidos (enteros o decimales)")
            return None

    #divsion
    def dividir ():
        try:
        #entrada de datos 
            entrada = input("Ingresa los números separados por espacio: ")
            #condicional para entrada de datos
            if not entrada.strip():
                print("No ingresaste ningún número.")
                return 0
            #agregado variable lista de numeros  asignando a entrada y 
            # convirtiendo en lista con .split()
            lista_numeros = entrada.split()
            #convertir en float cada numero que esta lista_numeros y agregar a  numeros
            numeros = [float(n) for n in lista_numeros]
            #operacon y logica  de division
            resultado = numeros[0]
            for n in numeros[1:]:
                resultado //=n
            #si la suma es entero lo muestra como entero 
            if resultado.is_integer():
                resultado = int(resultado)
            print(f"la division es  : {resultado}")
            return resultado
        except ValueError:
            print("Error: Debes ingresar números válidos (enteros o decimales)")
            return None
    
#funciones para calcular Areas de figuras geometricas

#funcion area de un cuadrado 
class figuras_geometricas:

    def cuadrado(a):
        return a*a



    #funcion area de un circulo 

    def circulo(r):
        return 3.1416*r*r



    #funcion area de un triangulo
    def triangulo(l):
        return l*l*l



    #funcion area de un rectangulo
    def rectangulo (b,h):
        return b*h



print("")   
# menu principal de la aplicacion
print("======MENU-PRINCIPAL========")

print("escoge una opcion")   
print("")
print('calculadora generica: x','calculadora de areas de figuras geometricas : z',sep='\n') 


try:
        opcion_pricipal= input("opcion:_")
        print("")
        
        match opcion_pricipal:
            
            case "x":

                print("")
                print("escogiste la opcion de calculadora generica")
                #uso de match para funcionalidad de elejir funciones 
                print("=== MENÚ ===")

                print("escoge una opcion ")
                print("")

                print('suma          1 ','resta         2','multipicacion 3', 'division      4' ,sep='\n')
                print()

                try:

                    opcion = int(input("opción: _ "))


                    match opcion:

                        case 1:
                            print(" elejiste la opcion de suma ")
                            # Ejecutar la función
                            aritmetica.sumar()
                            

                        case 2:
                            print("elejiste la opcion de resta")
                            #ejecutar la funcion
                            aritmetica.restar()

                        case 3:
                            print("elejiste la opcion de multiplicacion ")
                            #ejecutar la funcion
                            aritmetica.multiplicar()
                        case 4:
                            print("elejiste la opcion de  division")
                            #ejecutar la funcion
                            aritmetica.dividir()

                        case _:
                            print("losiento debes elejir un numero asignado en menu de opciones")
                            #ejecutar la funcion

                except ValueError:
                    print("error debes poner un numero asignado a cada opcion")


            case "z":
                print("esgogiste la opcion de calculo de Areas de figuras geometricas")
                print("escoge  el numero asignado de la figura geometrica que quiera calcular su area")
                print("")

                print('cuadrado     0 ','triangulo    1','rectangulo   2', 'circulo      3' ,sep='\n')
                print()

                opciones=int(input("elijo: "))

                if opciones==0:
                    entrada=int(input("ingrese el lado del cuadrado  "))
                    print("el area del cuadrado es "+str(figuras_geometricas.cuadrado(entrada)) )

                elif opciones==1:
                    entrada=int(input("ingrese el lado del triangulo: "))
                    print("el area del triangulo es "+ str(figuras_geometricas.triangulo(entrada)))

                elif opciones==2:
                
                    # Pedir base y altura por separado
                    base = int(input("Ingrese la base del rectángulo: "))
                    altura = int(input("Ingrese la altura del rectángulo: "))

                    # Llamar a la función con los dos argumentos
                    area = figuras_geometricas.rectangulo(base, altura)
                    print(f"El área del rectángulo es: {area}")
                    
                elif opciones==3:
                    entrada=int(input("ingrese el radio del circulo:"))
                    print("el area del circulo es:"+str(figuras_geometricas.circulo(entrada)))
            case _:
                print("losiento debe elejir solo x o   y ")
                
except ValueError:
    print("error debes poner una letra no un numero")
