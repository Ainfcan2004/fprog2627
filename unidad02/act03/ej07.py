# Este script clasifica automáticamente una incidencia informática según la descripción
# del problema introducida por el usuario. Primero, elimina los espacios sobrantes y
# convierte la descripción a minúsculas para facilitar la búsqueda de palabras clave.
# Según las palabras encontradas, asigna la incidencia a un departamento: Cuentas de usuario,
# Periféricos, Redes o Soporte general si no coincide con ninguna categoría.
# Después, determina la prioridad de la incidencia: será ALTA si contiene la palabra
# "urgente" o si toda la descripción está escrita en mayúsculas; en caso contrario,
# tendrá prioridad normal. Finalmente, muestra por pantalla el departamento asignado
# y la prioridad de la incidencia.
descripcion = input("Describe el problema: ").strip()

descripcion_minusculas = descripcion.lower()

if "contraseña" in descripcion_minusculas or "usuario" in descripcion_minusculas:
    departamento = "Cuentas de usuario"
elif "impresora" in descripcion_minusculas or "tóner" in descripcion_minusculas:
    departamento = "Periféricos"
elif "internet" in descripcion_minusculas or "wifi" in descripcion_minusculas or "conexión" in descripcion_minusculas:
    departamento = "Redes"
else:
    departamento = "Soporte general"

if "urgente" in descripcion_minusculas or descripcion.isupper():
    prioridad = "ALTA"
else:
    prioridad = "normal"

print(f"Departamento: {departamento}")
print(f"Prioridad: {prioridad}")
