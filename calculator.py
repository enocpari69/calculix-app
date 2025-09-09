#bienvenda
print("bienvenido a calculix app")

# variable de usuario y funcion  de entrada
nombre=0
nombre=input("ingrese su nombre:")

print("hola bienvenido " + nombre)

#funciones del programa de calculix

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


#multiplicacion 


#division



#uso de match para funcionalidad de elejir funciones 
print("=== MENÚ ===")

print("escoge una opcion ")
print("")

print('suma          1 ','resta         2','multipicacion 3', 'division      4' ,sep='\n')
print()

opcion = int(input("opción: _ "))

match opcion:
    case 1:
        print(" elejiste la opcion de suma ")
        # Ejecutar la función
        sumar()
        

    case 2:
        print("opcion 2")
    case 3:
        print("opcion3")
    case _:
        print("Opcion4")


#recordatorio sobre esta rama **********************
#  agregar funciones de resta multiplicacion y division- llamar la funcion como la funcion de suma 
#que complete
#
#mejor el codigo con buqles y manejo de errores 

# salida ,continuar   dar opciones dentro de opcion ejemplo calcular figuras geometricas  y operaciones basicas