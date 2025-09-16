import re

# Expresión regular para enteros (incluye negativos)
patron_entero = r'^-?\d+$'

# Expresión regular para decimales (incluye negativos)
patron_decimal = r'^-?\d+\.\d+$'



# Bucle para ingresar varios números seguidos
while True:
    numero = input("Digite un número (o escriba 'salir' para terminar): ")
    if numero.lower() == 'salir':
        break
    if re.match(patron_entero, numero):
        print(f"{numero} es un número entero")
    elif re.match(patron_decimal, numero):
        print(f"{numero} es un número decimal")
