# Este script funciona como una calculadora básica que solicita al usuario dos números
# y una operación matemática (+, -, *, /, **). Utiliza una estructura match-case para
# identificar la operación seleccionada y realizar el cálculo correspondiente: suma,
# resta, multiplicación, división o potencia. En el caso de la multiplicación también
# permite utilizar la letra "x". Antes de realizar una división, comprueba que el segundo
# número no sea cero para evitar un error. Finalmente, muestra el resultado de la operación
# o un mensaje de error si la operación introducida no es válida.
num1 = float(input("Primer número: "))
num2 = float(input("Segundo número: "))
operacion = input("Operación (+, -, *, /, **): ")

match operacion:
    case "+":
        resultado = num1 + num2
        print(f"{num1} + {num2} = {resultado}")

    case "-":
        resultado = num1 - num2
        print(f"{num1} - {num2} = {resultado}")

    case "*" | "x":
        resultado = num1 * num2
        print(f"{num1} * {num2} = {resultado}")

    case "/":
        if num2 == 0:
            print("Error: no se puede dividir entre 0")
        else:
            resultado = num1 / num2
            print(f"{num1} / {num2} = {resultado}")

    case "**":
        resultado = num1 ** num2
        print(f"{num1} ** {num2} = {resultado}")

    case _:
        print("Operación no válida")