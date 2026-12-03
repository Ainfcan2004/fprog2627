rol = (input("Rol (invitado, alumno, profesor o administrador): "))
accion = (input("Acción (ver, editar, borrar o instalar): "))

match rol:
    case "invitado":
        if accion == "ver":
            print(f"Permitido: un {rol} puede {accion}")
        elif accion == "editar":
            print(f"Denegado: un {rol} no puede {accion}")
        elif accion == "borrar":
            print(f"Denegado: un {rol} no puede {accion}")
        elif accion == "instalar":
            print(f"Denegado: un {rol} no puede {accion}")
    case "alumno":
        if accion == "ver":
            print(f"Permitido: un {rol} puede {accion}")
        elif accion == "editar":
            print(f"Permitido: un {rol} puede {accion}")
        elif accion == "borrar":
            print(f"Denegado: un {rol} no puede {accion}")
        elif accion == "instalar":
            print(f"Denegado: un {rol} no puede {accion}")
    case "profesor":
        if accion == "ver":
            print(f"Permitido: un {rol} puede {accion}")
        elif accion == "editar":
            print(f"Permitido: un {rol} puede {accion}")
        elif accion == "borrar":
            print(f"Permitido: un {rol} puede {accion}")
        elif accion == "instalar":
            print(f"Denegado: un {rol} no puede {accion}")
    case "administrador":
        if accion == "ver":
            print(f"Permitido: un {rol} puede {accion}")
        elif accion == "editar":
            print(f"Permitido: un {rol} puede {accion}")
        elif accion == "borrar":
            print(f"Permitido: un {rol} puede {accion}")
        elif accion == "instalar":
            print(f"Permitido: un {rol} puede {accion}")
    case _:
        print("Error: rol no válido")
