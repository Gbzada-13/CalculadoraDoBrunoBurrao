num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))
operador = input("Digite a operação desejada: ")
resultado = 0


while operador != "+" and operador != "-" and operador != "*" and operador != "/"  :
    operador = input("A operação nao existe. Digite novamente: ")
    

if operador == "+" :
    resultado = num1 + num2
elif operador == "-" :
    resultado = num1 - num2
elif operador == "*" :
    resultado = num1 * num2
else :
    resultado = num1 / num2


print("O resultado da operação é:", (resultado))





