importe = int(input("Importe del pedido: "))
premium = (input("¿Eres cliente premium? (s/n): "))

if importe <= 0:
    print("Error: El importe no es válido, introduzca un valor numerico adecuado")
else:
    if premium == "s" or premium == "S":
        print(f"Envio gratis. Total: {importe} €")
    elif premium == "n" or premium == "N":
        if importe >= 50:
            print(f"Envio gratis. Total: {importe} €")
        else:
            print(f"Gastos de envio: 5 €. Total: {importe + 5} €")
    else:
        print(f"Error dato no válido, debe responder con s o n")