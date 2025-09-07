"""
4) Verificando par/ímpar

Conceitos: operador módulo %; números pares têm n % 2 == 0.
Passos: 1) Ler um inteiro. 2) Usar if para checar % 2. 3) Imprimir “par” ou “ímpar”.
Úteis: int, %, if/else.
Armadilhas: converter para int; números negativos também funcionam com %.
Dica de IA (Copilot): peça sugestões de nomes de variáveis claros e um bloco if/else limpo.
Teste rápido:

8 → par.

13 → ímpar.

-4 → par.
"""
num = int(input("Digite um numero: "))
par = num % 2

if par == 0:
    print("Numero e par.")
else:
    print("Numero e impar")