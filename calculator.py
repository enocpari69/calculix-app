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
def restar():
    entrada = input("Ingresa los números a restar separados por espacio: ")
    numeros = [float(n) for n in entrada.split()]
    resultado = numeros[0]
    for n in numeros[1:]:
        resultado -= n
    return resultado
#multiplicacion

def multiplicar():
    entrada = input("Ingresa los números a multiplicar separados por espacio: ")
    numeros = [float(n) for n in entrada.split()]
    resultado = 1
    for n in numeros:
        resultado *= n
    return resultado

#division

def dividir():
    entrada = input("Ingresa los números a dividir separados por espacio: ")
    numeros = [float(n) for n in entrada.split()]
    resultado = numeros[0]
    for n in numeros[1:]:
        if n == 0:
            return "Error: división entre 0"
        resultado /= n
    return resultado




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
        print("elejiste la opcion de resta")
        # Ejecutar la función
        
        a = restar()
        print("La resta es:", a)

      
    case 3:
        print("elejiste la opcion de  multiplicacion")
        # Ejecutar la función
        b=multiplicar()
        print("la multiplicacion es ",b)
    case _:
        print("elejiste la opcion de division")
        # Ejecutar la función
        c=dividir()
        print("la division es ",c)
        