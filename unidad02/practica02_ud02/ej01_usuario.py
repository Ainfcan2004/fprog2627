LONGITUD_MINIMA = 4
LONGITUD_FUERTE = 12

usuario = input("Nombre de usuario: ").strip()

if any(letra.isupper() for letra in usuario):
    print(f"Nombre no válido: usa de 4 a 12 letras en minúscula1")
elif any(letra.isupper() for letra in usuario):
    print(f"Nombre no válido: usa de 4 a 12 letras en minúscula2")
elif not usuario.isalpha():
    print(f"Nombre no válido: usa de 4 a 12 letras en minúscula3")
elif len(usuario) >= LONGITUD_FUERTE:
    print(f"Nombre no válido: usa de 4 a 12 letras en minúscula4")
else:
    print(f"Nombre de usuario válido: {usuario}")