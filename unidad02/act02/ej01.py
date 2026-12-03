# Este script calcula el porcentaje de espacio ocupado en un disco a partir de su capacidad total y
# la capacidad utilizada, ambas introducidas por el usuario. Compara el porcentaje obtenido con dos
# límites establecidos: uno de aviso (90 %) y otro de capacidad completa (100 %). Finalmente, muestra
# el porcentaje de ocupación y un mensaje indicando si el disco está casi lleno o si tiene espacio suficiente.
LIMITE_AVISO=90
LIMITE_COMPLETO=100

capacidad_disco=float(input("Capacidad total (GB):"))
capacidad_usada=float(input("Capacidad usada (GB):"))

disco_ocupado = capacidad_usada / capacidad_disco * 100

print(f"Disco ocupado: {disco_ocupado:.1f} %")

if disco_ocupado == LIMITE_COMPLETO:
    print("Espacio suficiente")
elif disco_ocupado >= LIMITE_AVISO:
    print("¡Aviso El disco esta casi lleno!")
else:
    print("Espacio suficiente")