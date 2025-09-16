
import re


# Solicitar al usuario que ingrese el código
print("Ingrese el fragmento de código a analizar (escriba 'salir' para terminar):")
while True:
    codigo = input()
    if codigo.lower() == 'salir':
        break

    # Expresiones regulares
    patron_identificador = r'\b[a-zA-Z_][a-zA-Z0-9_]*\b'
    patron_numero = r'\b\d+\b'
    patron_operador = r'(==|!=|<=|>=|[=+\-*/><])'
    palabras_reservadas = {'let', 'if', 'return'}

    # Buscar y clasificar
    for palabra in re.findall(patron_identificador, codigo):
        if palabra in palabras_reservadas:
            print(f"{palabra}: palabra reservada")
        else:
            print(f"{palabra}: identificador")
    for numero in re.findall(patron_numero, codigo):
        print(f"{numero}: número")
    for operador in re.findall(patron_operador, codigo):
        print(f"{operador}: operador")

# Expresiones regulares
patron_identificador = r'\b[a-zA-Z_][a-zA-Z0-9_]*\b'
patron_numero = r'\b\d+\b'
patron_operador = r'(==|!=|<=|>=|[=+\-*/><])'
palabras_reservadas = {'let', 'if', 'return'}

# Buscar y clasificar
for linea in codigo.splitlines():
    for palabra in re.findall(patron_identificador, linea):
        if palabra in palabras_reservadas:
            print(f"{palabra}: palabra reservada")
        else:
            print(f"{palabra}: identificador")
    for numero in re.findall(patron_numero, linea):
        print(f"{numero}: número")
    for operador in re.findall(patron_operador, linea):
        print(f"{operador}: operador")
