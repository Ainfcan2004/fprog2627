# Este script solicita al usuario el nombre de un fichero y comprueba su extensión para
# identificar de qué tipo de archivo se trata. Primero, elimina los espacios al principio
# y al final del nombre y convierte el texto a minúsculas para facilitar la comparación.
# Después, comprueba si el fichero tiene extensión y, según esta, lo clasifica como script
# de Python (.py), imagen (.jpg o .png) o documento (.pdf o .docx). Si no coincide con
# ninguna de las extensiones reconocidas, muestra un mensaje indicando que el tipo es
# desconocido.
nombre_fichero = input("Nombre del fichero: ").strip()

fichero = nombre_fichero.lower()

if "." not in fichero:
    print(f"El fichero no tiene extensión")
elif fichero.endswith(".py"):
    print(f"Script de Python")
elif fichero.endswith((".jpg", ".png")):
    print(f"Imagen")
elif fichero.endswith((".pdf", ".docx")):
    print(f"Documento")
else:
    print(f"Tipo desconocido")