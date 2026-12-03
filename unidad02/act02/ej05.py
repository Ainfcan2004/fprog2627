# Este script compara la versión instalada de un programa con la última versión disponible.
# Para ello, solicita al usuario los números mayor y menor de ambas versiones y muestra
# las dos versiones por pantalla. Después, comprueba si existe una actualización:
# si el número mayor disponible es superior, indica que hay una actualización importante
# y recomienda realizar una copia de seguridad. Si el número mayor es igual, compara
# los números menores para determinar si hay una actualización menor o si el programa
# ya está actualizado. Si la versión instalada es superior a la disponible, informa
# de que ya se dispone de una versión más reciente.
mayor_instalada = int(input("Versión instalada - número mayor: "))
menor_instalada = int(input("Versión instalada - número menor: "))

mayor_disponible = int(input("Versión disponible - número mayor: "))
menor_disponible = int(input("Versión disponible - número menor: "))

print(f"Instalada: {mayor_instalada}.{menor_instalada} | Disponible: {mayor_disponible}.{menor_disponible}")

if mayor_disponible > mayor_instalada:
    print("Actualización IMPORTANTE disponible: haz una copia de seguridad antes.")
else:
    if mayor_disponible == mayor_instalada:
        if menor_disponible > menor_instalada:
            print("Actualización menor disponible")
        elif menor_disponible == menor_instalada:
            print("El programa está actualizado")
        else:
            print("La versión instalada es más reciente que la publicada")
    else:
        print("La versión instalada es más reciente que la publicada")