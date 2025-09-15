#libreria de funciones para la calculadora

#funcion de suma---------------------- 

#codigo mal hecho


def sumar():
    try:
        numeros=float(input("ingresa los numeros por separado que quieres sumar"))
        sum(numeros)

        if numeros.is_integer():
            print(f"la suma es: {int(numeros)}")
            return int (numeros)
        else:
            print(f"la suma es :{numeros}")
            return numeros
    except ValueError:
        print("Error: Debes ingresar números válidos (enteros o decimales)")
        return None
        

sumar()


#codigo corregido bien hecho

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


# Ejecutar la función
sumar()

#funcion de resta--------------------

#codigo mal hecho 
#resta 
def restar():
    try :
        # Pide varios números separados por espacio
        entrada = input("Ingresa los números separados por espacio: ")


        if not  entrada:
            return 0
        resultado= entrada[0]
        for n in  entrada [:1]:
            resultado -=n
            return resultado
        if resultado.is_integer():
            print(f"la resta es :int{int(resultado)}")
            return int (resultado)
        else:
            print (f"la resta es : {resultado}")
            return resultado
    except ValueError:
        print("Error: Debes ingresar números válidos (enteros o decimales)")
        return None


#restar codigo  corregido

def restar():
    try:
        entrada = input("Ingresa los números separados por espacio: ")
        if not entrada.strip():
            print("No ingresaste ningún número.")
            return 0
        lista_numeros = entrada.split()
        numeros = [float(n) for n in lista_numeros]
        
        resultado = numeros[0]
        for n in numeros[1:]:
            resultado -= n
        
        if resultado.is_integer():
            resultado = int(resultado)
        print(f"La resta es: {resultado}")
        return resultado
    except ValueError:
        print("Error: Debes ingresar números válidos (enteros o decimales)")
        return None


