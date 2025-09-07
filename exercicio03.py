"""
3) Operações matemáticas simples

Conceitos: conversão numérica (int ou float), operadores + - * /.
Passos: 1) Ler dois números. 2) Ler a operação desejada (+, -, *, /). 3) Calcular. 4) Imprimir resultado. 5) (Opcional) tratar divisão por zero.
Úteis: float (ou int), input, condicionais if/elif/else.
Armadilhas: input() sempre é str; / com zero; escolha entre int e float (decide se aceita decimais).
Teste rápido:

10 e 3 com + → 13.

7 e 0 com / → tratar erro/mensagem.

2.5 e 4 com * → 10.0 (se usar float).
"""
numero1 = int(input("Digite o primeiro numero: "))
numero2 = int(input("Digite o segundo numero: "))
operacao = input("Escolha um operação (+ - * /)").strip()
resultado = None

if operacao == '+':
    resultado = numero1 + numero2
elif operacao == '-':
    resultado = numero1 - numero2
elif operacao == '*':
    resultado = numero1 * numero2
elif operacao == '/':
    if numero2 == 0:
        print("Não é possível dividir por zero.")
    else:
        resultado = numero1 / numero2
else: 
    print("Operacao invalida")
if resultado is not None:
    print(resultado)
