num1 = int(input("Digite o primeiro número: "))
operador = input("Digite o operador: ")
num2 = int(input("Digite o segundo número: "))

match operador:
    case "+":
        resultado = num1 + num2
    case "-":
        resultado = num1 - num2
    case "*":
        resultado = num1 * num2
    case "/":
        resultado = num1 / num2

print(f"O resultado é igual a {resultado}")