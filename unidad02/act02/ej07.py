# Este script solicita tres lecturas de temperatura de un equipo en grados Celsius y calcula
# la temperatura máxima, mínima y media de las tres mediciones. A continuación, muestra los
# resultados por pantalla y comprueba el estado del equipo según la temperatura máxima:
# si alcanza los 90 °C o más, indica un estado crítico y recomienda apagar el equipo;
# si alcanza los 75 °C o más, advierte de que la temperatura es alta y recomienda revisar
# la ventilación; en caso contrario, indica que la temperatura es normal. Por último,
# comprueba la diferencia entre la temperatura máxima y mínima y muestra un aviso si supera
# los 15 °C, indicando que las lecturas pueden ser inestables y que se debe revisar el sensor.
temperatura1 = float(input("Lectura 1 (°C): "))
temperatura2 = float(input("Lectura 2 (°C): "))
temperatura3 = float(input("Lectura 3 (°C): "))

maxima = max(temperatura1, temperatura2, temperatura3)
minima = min(temperatura1, temperatura2, temperatura3)
media = (temperatura1 + temperatura2 + temperatura3) / 3

print(f"Máxima: {maxima} °C | Mínima: {minima} °C | Media: {media:.1f} °C")

if maxima >= 90:
    print("Estado: CRÍTICO - apagando el equipo")
elif maxima >= 75:
    print("Estado: ALTO - revisa la ventilación")
else:
    print("Estado: normal")

if maxima - minima > 15:
    print("Aviso: lecturas inestables, revisa el sensor")