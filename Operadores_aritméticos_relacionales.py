
import re

# Expresión regular para operadores aritméticos
patron_aritmetico = r'^[+\-*/%]$'


# Bucle para ingresar operadores
while True:
	operador = input("Digite un operador (+, -, *, /, %, ==, !=, <, >, <=, >=) o 'salir' para terminar: ")
	if operador.lower() == 'salir':
		break
	if re.match(patron_aritmetico, operador):
		print(f"{operador} es un operador aritmético")
	elif re.match(patron_relacional, operador):
		print(f"{operador} es un operador relacional")

# Expresión regular para operadores relacionales
patron_relacional = r'^(==|!=|<=|>=|<|>)$'

