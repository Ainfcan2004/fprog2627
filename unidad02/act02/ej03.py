# Este script solicita al usuario el porcentaje de batería de un dispositivo y comprueba si el valor
# introducido está dentro del rango válido (0-100 %). Según el nivel de batería, muestra un mensaje
# indicando su estado: batería alta (80 % o más), media (entre 20 % y 79 %), baja (entre 1 % y 19 %)
# o agotada (0 %). Si el valor introducido está fuera del rango permitido, muestra un mensaje de error.
MIN_BATERIA = 0
MAX_BATERIA = 100
LIMITE_ALTA = 80
LIMITE_MEDIA = 20

bateria = int(input("Batería (%): "))

if bateria < MIN_BATERIA:
    print("Valor no válido")
elif bateria > MAX_BATERIA:
    print("Valor no válido")
elif bateria >= LIMITE_ALTA:
    print("Batería alta")
elif bateria >= LIMITE_MEDIA:
    print("Batería media")
elif bateria > MIN_BATERIA:
    print("Batería baja: conecta el cargador")
else:
    print("Batería agotada: apagando el equipo")