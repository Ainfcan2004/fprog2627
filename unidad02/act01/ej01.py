mayor = input("Versión mayor: ")
menor = input("Versión menor: ")
parche = input("Parche: ")

version = mayor + "." + menor + "." + parche
etiqueta = "v" + version
largo = "versión " + mayor + ", revisión " + menor + ", parche " + parche

print("Versión:", version)
print("Etiqueta de Git:", etiqueta)
print("Formato largo:", largo)