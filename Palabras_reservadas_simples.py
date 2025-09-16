import re

# Expresión regular para palabras reservadas
patron_reservadas = r'^(if|else|while|for|return)$'

while True:
	palabra = input("Digite una palabra (if, else, while, for, return) o 'salir' para terminar: ")
	if palabra.lower() == 'salir':
		break
	if re.match(patron_reservadas, palabra):
		print(f"{palabra} es una palabra reservada")
