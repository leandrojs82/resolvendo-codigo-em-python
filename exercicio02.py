"""
2) Repetindo textos

Conceitos: multiplicação de string por inteiro: "abc" * 3 → "abcabcabc".
Passos: 1) Ler uma str. 2) Ler um int. 3) Repetir a str pelo inteiro. 4) Imprimir.
Úteis: input, int, multiplicação de strings.
Armadilhas: converter o número com int(); tratar número ≤ 0 (decida: mostrar vazio? mensagem?).
Teste rápido:

Texto: “Oi”; Número: 3 → “OiOiOi”.

Texto: “X”; Número: 0 → “” (vazio) ou aviso (você decide).
"""
texto = input("Digite o seu texto: ")
multiplicarTexto = int(input("Digite quantas vezes que deseja que seu texto repita: "))
resultado = texto * multiplicarTexto
print(resultado)