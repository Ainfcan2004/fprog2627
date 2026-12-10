formapago = (input("Forma de pago (tarjeta, bizum, transferencia o contrarrembolso): "))

match formapago:
    case "tarjeta":
        print("Pago inmediato: el pedido sale hoy")
        caduca = (input("¿La tarjeta caduca este mes? (s/n): "))
        if caduca == "s" or caduca == "S":
            print("Aviso: actualiza la tarjeta en tu perfil")
        elif caduca == "n" or caduca == "N":
            print("Tarjeta correcta")
        else:
            print(f"Error dato no válido, debe responder con s o n")
    case "bizum":
        print("Pago inmediato: el pedido sale hoy")
    case "transferencia":
        print("El pedido sale cuandollegue el dinero (1 o 2 días)")
    case "contrarreembolso" | "contra reembolso":
        print("Recargo de 3€: pagas al recibir el pedido")
    case _:
        print("Error: forma de pago no válida")
