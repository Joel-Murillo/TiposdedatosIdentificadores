"""
Programa: Cálculo del área de un rectángulo
Descripción: Este programa solicita al usuario el ancho y el alto de un rectángulo,
calcula su área y determina si el área es mayor a un valor mínimo establecido.
Autor: Joel Murillo
"""

# Valor mínimo de área permitida
area_minima = 50.0

# Solicitud de datos al usuario
nombre_usuario = input("Ingrese su nombre: ")
ancho = float(input("Ingrese el ancho del rectángulo: "))
alto = float(input("Ingrese el alto del rectángulo: "))

# Cálculo del área
area_rectangulo = ancho * alto

# Evaluación lógica
es_area_valida = area_rectangulo >= area_minima

# Mostrar resultados
print("Resultados")
print(f"Usuario: {nombre_usuario}")
print(f"Área del rectángulo: {area_rectangulo:.2f}")

if es_area_valida:
    print("El área cumple con el valor mínimo requerido.")
else:
    print("El área NO cumple con el valor mínimo requerido.")
