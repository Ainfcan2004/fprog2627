# Este script comprueba si hay espacio suficiente en un pendrive para guardar una copia de seguridad de 10 GB. Solicita al usuario la capacidad total del pendrive y el espacio ocupado, valida los datos introducidos y calcula el espacio libre. Finalmente, indica si la copia de seguridad cabe o si falta espacio.
copia_seguridad=10

capacidad_pendrive=int(input("Capacidad del pendrive (16, 32, 64 o 128 GB) : ").strip())
capacidad_usada=int(input("GB ocupados: ").strip())

if capacidad_pendrive != 8 and capacidad_pendrive != 16 and capacidad_pendrive != 32 and capacidad_pendrive != 64:
    print("Error: no hay pendrives de esa capacidad")
elif capacidad_usada < 0 or capacidad_usada > capacidad_pendrive:
    print("Error: el número de espacio ocupado no es válido")
else:
    capacidad_actual=capacidad_pendrive - capacidad_usada
    if capacidad_actual == 0:
        print("El pendrive está lleno: usa otro pendrive")
    elif capacidad_actual <= 10:
        faltan= 10 - capacidad_actual
        print("Quedan", capacidad_actual, "GB libres: la copia de seguridad (10 GB) no cabe, faltan", faltan, "GB")
    elif capacidad_actual >= 10:
        print("Quedan ", capacidad_actual, "libres: la copia (10 GB) cabe")