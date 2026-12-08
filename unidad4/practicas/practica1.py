def suma(a, b):
    return a + b

def resta(a, b):
    return a - b

def multiplicacion(a, b):
    return a * b

def divicion(a,b):
    return a / b

try:
    num1 = float(input("escribe el primer numero: "))
    num2 = float(input("escribe el segundo numero: "))
    resultado_divicion = divicion(num1, num2)

except ValueError:
    print("Error: deves escribir solo numeros")

except ZeroDivisionError:
    print("Error: No se puede dividir entre 0")

else:
    print("Suma:", suma(num1, num2))
    print("Resta:", resta(num1, num2))
    print("Multiplicacion:", multiplicacion(num1, num2))
    print("Divicion:",(num1, num2))

finally:
    print("Programa terminado. Gracias Rosalia")