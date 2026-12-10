pedidas = int(input("Unidades pedidas: "))
enalmacen = int(input("Unidades en el almacén: "))
confirmado = (input("¿Está confirmado el pago? (s/n): "))

if pedidas <= 0:
    print("Error: las unidades pedidas deben ser al menos 1 o más")
else:
    if confirmado == "s" or confirmado == "S" or confirmado == "n" or confirmado == "N":
        if pedidas <= enalmacen:
            if confirmado == "s" or confirmado == "S":
                print("Pedido listo para enviar")
            elif confirmado == "n" or confirmado == "N":
                print("Pedido parado: esperando pago")
        elif pedidas >= enalmacen:
            print(f"Faltan {pedidas - enalmacen} unidades en el almacén")
    else:
        print(f"Error: dato no válido, debe responder con s o n")
