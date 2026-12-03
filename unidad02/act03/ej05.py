# Este script solicita al usuario una dirección IP y realiza una comprobación básica de su formato.
# Primero, verifica que la dirección contenga exactamente tres puntos y que no tenga espacios.
# Si el formato es correcto, comprueba si la IP pertenece al rango de loopback (127.0.0.0),
# que identifica al propio equipo, o si pertenece a alguno de los rangos privados indicados
# (10.x.x.x, 192.168.x.x o 172.16.x.x). Si no pertenece a ninguno de estos rangos,
# la clasifica como una dirección IP pública. Finalmente, muestra el resultado por pantalla.
ip = input("Dirección IP: ").strip()

if ip.count(".") != 3 or " " in ip:
    print(f"Formato no válido")
elif ip.startswith("127."):
    print(f"{ip} es una IP de loopback (el propio equipo)")
elif ip.startswith("10.") or ip.startswith("192.168.") or ip.startswith("172.16."):
    print(f"{ip} es una IP privada")
else:
    print(f"{ip} es una IP pública")