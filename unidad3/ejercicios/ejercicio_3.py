#Definir texto base con {}
plantilla="{}|Subtotal|{:.2f}"
cliente="Luis"
subtotal=300.60
exprecion=plantilla.format(cliente,subtotal)
print(exprecion)