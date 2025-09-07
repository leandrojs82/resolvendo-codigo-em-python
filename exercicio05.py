"""
5) Calculando média de notas

Conceitos: soma e divisão; média = (n1 + n2 + n3) / 3.
Passos: 1) Ler três números (notas). 2) Calcular a média. 3) (Opcional) arredondar. 4) Imprimir.
Úteis: float, round(valor, 2) (se quiser 2 casas).
Armadilhas: usar float; garantir três entradas válidas.
Teste rápido:

7, 8, 9 → 8.0.

5.5, 6.0, 6.5 → 6.0 (ou 6.00 se arredondar).
"""

numero1 = float(input("Digite o primeiro numero: "))
numero2 = float(input("Digite o segundo numero: "))
numero3 = float(input("Digite o terceiro numero: "))

media = (numero1 + numero2 + numero3) / 3

print("A media é: ", media)