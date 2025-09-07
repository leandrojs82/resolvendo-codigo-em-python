
"""1) Concatenando dados

Conceitos: input() retorna str; concatenação com + ou f-strings; strip() remove espaços extras nas pontas.
Passos:

Ler dois textos. 2) (Opcional) aplicar strip(). 3) Juntar: com espaço, sem espaço ou com um separador (você escolhe). 4) Imprimir.
Úteis: input, str, strip, f-string, operador +.
Armadilhas: duplicar espaços; esquecer que números vindos do input() são str.
Teste rápido:

Entradas: “Leandro”, “Silva” → Saída: “Leandro Silva” (se usar espaço).

Entradas: “A”, “B” → “AB” (sem espaço)."""

texto1 = input("Digite o primeiro texto: ")
texto2 = input("Digite o segundo texto: ")
t1 = texto1.strip()
t2 = texto2.strip()
print(t1 + t2)