import re

# Expresión regular para identificadores válidos
identificador_regex = r'^[a-zA-Z_][a-zA-Z0-9_]*$'

# Ejemplos de prueba
ejemplos = ['nombre', '_var1', 'user123', '2num', '#var']

for ejemplo in ejemplos:
    if re.match(identificador_regex, ejemplo):
        print(f'"{ejemplo}" es válido')
    else:
        print(f'"{ejemplo}" es inválido')