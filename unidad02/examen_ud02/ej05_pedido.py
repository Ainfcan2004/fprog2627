precio = int(input("Precio del producto (€): "))
unidades = int(input("Unidades: "))
codigopostal =int(input("Código postal: "))

if precio <= 0 or unidades >= 6 or unidades <=0:
    print("Error: precio o unidades no válidos (máximo 5 unidades)")
else:
    subtotal = precio * unidades
    if subtotal >= 100:
        envio = 0
    else:
        if codigopostal.startwith("35" or "38"):
            envio = 15
        elif codigopostal.startwith("07"):
            envio = 10
        else:
            envio= 5

print(f"Subtotal: {subtotal} € - Envío: {envio} € - Total: {subtotal + envio} €")