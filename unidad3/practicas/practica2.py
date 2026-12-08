import sys
if len (sys.argv) !=3:
    sys.exit("Uso: python suma.py NUMERO1 NUMERO2 NUMERO")
numero1= float(sys.argv[1])
numero2= float(sys.argv[2])
resultado=numero1+numero2
print(f"La suma de {resultado}")