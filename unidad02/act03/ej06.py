# Este script solicita al usuario su edad y comprueba que el dato introducido sea un número
# entero. Si no lo es, muestra un mensaje de error. Si el dato es correcto, convierte el texto
# en un número entero y comprueba que la edad no supere los 120 años. Después, clasifica la edad
# en diferentes etapas de la vida: infancia (hasta 11 años), adolescencia (de 12 a 17 años),
# edad adulta (de 18 a 64 años) y jubilación (65 años o más). Finalmente, muestra la etapa
# correspondiente o un mensaje de error si la edad no es válida.
edad_texto = input("Edad: ").strip()

if not edad_texto.isdigit():
    print(f"Error: escribe un número entero")
else:
    edad = int(edad_texto)

    if edad > 120:
        print(f"Error: edad no válida")
    elif edad <= 11:
        print(f"Infancia")
    elif edad <= 17:
        print(f"Adolescencia")
    elif edad <= 64:
        print(f"Edad adulta")
    else:
        print(f"Jubilación")