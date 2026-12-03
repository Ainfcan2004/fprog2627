# Este script solicita al usuario una dirección web y comprueba si cumple una serie de condiciones básicas de formato. Verifica que no contenga espacios, que comience por http:// o https:// y que incluya un dominio. Después, indica si la conexión es segura (HTTPS) o no cifrada (HTTP) y comprueba si la dirección pertenece al dominio español (.es).
url = input("Dirección web: ").strip().lower()

if " " in url:
    print("Error: no puede tener espacios")
elif not url.startswith("https://") or not url.startswith("http://"):
    print("Error: la dirección tiene que empezar por http:// o https://")
elif "." not in url:
    print("Error: la dirección le falta el dominio")
else:
    if url.startswith("https://"):
        print("Dirección correcta: conexión segura (HTTPS)")
    else:
        print("Dirección correcta. Aviso: la conexión no va cifrada (HTTP)")

    if url.endswith(".es"):
        print("Es un dominio español")