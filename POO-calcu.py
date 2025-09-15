from abc import ABC, abstractmethod
import math

# 1. INTERFAZ/CLASE ABSTRACTA para operaciones
class Operacion(ABC):
    @abstractmethod
    def calcular(self, a, b=None):
        pass

# 2. CLASES CONCRETAS que implementan operaciones
class Suma(Operacion):
    def calcular(self, a, b=None):
        return a + b

class Resta(Operacion):
    def calcular(self, a, b=None):
        return a - b

class Multiplicacion(Operacion):
    def calcular(self, a, b=None):
        return a * b

class Division(Operacion):
    def calcular(self, a, b=None):
        if b == 0:
            raise ValueError("Error: División por cero")
        return a / b

class Potencia(Operacion):
    def calcular(self, a, b=None):
        return a ** b

class RaizCuadrada(Operacion):
    def calcular(self, a, b=None):
        if a < 0:
            raise ValueError("Error: No se puede calcular raíz de número negativo")
        return math.sqrt(a)

class Porcentaje(Operacion):
    def calcular(self, a, b=None):
        return (a * b) / 100

# 3. FÁBRICA de operaciones (crea instancias de operaciones)
class FabricaOperaciones:
    @staticmethod
    def crear_operacion(operador):
        operaciones = {
            '+': Suma(),
            '-': Resta(),
            '*': Multiplicacion(),
            '/': Division(),
            '^': Potencia(),
            '√': RaizCuadrada(),
            '%': Porcentaje()
        }
        return operaciones.get(operador)

# 4. CLASE CALCULADORA principal
class Calculadora:
    def __init__(self):
        self.historial = []
        self.fabrica = FabricaOperaciones()
    
    def ejecutar_operacion(self, operador, num1, num2=None):
        try:
            operacion = self.fabrica.crear_operacion(operador)
            
            if not operacion:
                raise ValueError("Operador no válido")
            
            if operador == '√':  # Operación unaria
                resultado = operacion.calcular(num1)
                operacion_str = f"√{num1} = {resultado}"
            else:  # Operación binaria
                resultado = operacion.calcular(num1, num2)
                operacion_str = f"{num1} {operador} {num2} = {resultado}"
            
            # Guardar en historial
            self.agregar_al_historial(operacion_str)
            
            return resultado
            
        except ValueError as e:
            return str(e)
        except Exception as e:
            return f"Error: {str(e)}"
    
    def agregar_al_historial(self, operacion):
        self.historial.append(operacion)
        # Mantener solo los últimos 10 cálculos
        if len(self.historial) > 10:
            self.historial.pop(0)
    
    def mostrar_historial(self):
        if not self.historial:
            print("Historial vacío")
            return
        
        print("\n--- HISTORIAL DE OPERACIONES ---")
        for i, operacion in enumerate(self.historial, 1):
            print(f"{i}. {operacion}")
    
    def limpiar_historial(self):
        self.historial = []
        print("Historial limpiado")

# 5. CLASE para la interfaz de usuario
class InterfazCalculadora:
    def __init__(self):
        self.calculadora = Calculadora()
    
    def mostrar_menu(self):
        print("\n" + "="*40)
        print("          CALCULADORA POO")
        print("="*40)
        print("Operaciones disponibles:")
        print("+ : Suma")
        print("- : Resta")
        print("* : Multiplicación")
        print("/ : División")
        print("^ : Potencia")
        print("√ : Raíz cuadrada (solo un número)")
        print("% : Porcentaje (ej: 100 % 10 = 10)")
        print("h : Ver historial")
        print("c : Limpiar historial")
        print("s : Salir")
        print("="*40)
    
    def iniciar(self):
        print("¡Bienvenido a la Calculadora POO!")
        
        while True:
            self.mostrar_menu()
            opcion = input("\nSelecciona una opción: ").strip().lower()
            
            if opcion == 's':
                print("¡Hasta luego!")
                break
            elif opcion == 'h':
                self.calculadora.mostrar_historial()
            elif opcion == 'c':
                self.calculadora.limpiar_historial()
            else:
                self.procesar_operacion(opcion)
    
    def procesar_operacion(self, operador):
        try:
            if operador == '√':
                num1 = float(input("Ingresa el número: "))
                resultado = self.calculadora.ejecutar_operacion(operador, num1)
            else:
                num1 = float(input("Ingresa el primer número: "))
                num2 = float(input("Ingresa el segundo número: "))
                resultado = self.calculadora.ejecutar_operacion(operador, num1, num2)
            
            print(f"\nResultado: {resultado}")
            
        except ValueError:
            print("Error: Ingresa números válidos")
        except Exception as e:
            print(f"Error: {str(e)}")

# 6. EJECUCIÓN del programa
if __name__ == "__main__":
    interfaz = InterfazCalculadora()
    interfaz.iniciar()