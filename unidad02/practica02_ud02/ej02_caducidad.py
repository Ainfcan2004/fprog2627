dias = int(input("Dias desde el último cambio: ").strip())
lista = input("¿Aparece en una lista de contraseñas robadas? (s/n): ")

if lista == "s" or lista == "S":
    print(f"Aviso: cambia la contraseña ya")
elif lista == "n" or lista == "N":
    if dias > 90:
        print(f"Aviso: cambia la contraseña ya")
    else:
        dias_restantes= 90 - dias
        print(f"Contraseña válida. Días para que caduque: {dias_restantes}")
else:
    print(f"Error:solo vale s o n")