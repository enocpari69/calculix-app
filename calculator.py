#bienvenda
print("bienvenido a calculix app")

# variable de usuario y funcion  de entrada
nombre=0
nombre=input("ingrese su nombre:")

print("hola bienvenido " + nombre)

#funciones del programa de calculix

#suma
 def suma 

#resta 


#multiplicacion 


#division



#uso de match para funcionalidad de elejir funciones 
print("=== MENÚ ===")

print("escoge una ocion ")
print("")

print('suma          0 ','resta         1','multipicacion 2', 'division      3' ,sep='\n')
print()

opcion = int(input("Elige una opción: "))

match opcion:
    case 1:
        print("opcion1")
    case 2:
        print("opcion 2")
    case 3:
        print("opcion3")
    case _:
        print("Opcion4")