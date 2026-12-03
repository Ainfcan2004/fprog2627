# Este script comprueba si la reparación de un equipo está cubierta por la garantía.
# Solicita al usuario los años que tiene el equipo y la causa de la avería. Después,
# comprueba si el equipo tiene menos de 3 años y si la avería no ha sido causada por
# un golpe o por contacto con agua. Si se cumplen ambas condiciones, indica que la
# reparación está cubierta por la garantía. En caso contrario, informa de que la
# reparación no está cubierta y de que es necesario realizar un presupuesto al cliente.
ANIOS_GARANTIA = 3

anios = int(input("Años del equipo: "))
causa = input("Causa de la avería: ").strip().lower()

if anios < ANIOS_GARANTIA and not ("golpe" in causa or "agua" in causa):
    print(f"Reparación cubierta por la garantía")
else:
    print(f"Reparación no cubierta: hay que hacer un presupuesto al cliente")