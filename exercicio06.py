"""
6) Verificando palíndromos

Conceitos: normalização (minúsculas, remover espaços), fatiamento para inverter: texto[::-1].
Passos: 1) Ler a palavra/frase. 2) Normalizar (ex.: lower() e remover espaços). 3) Inverter. 4) Comparar original normalizado com o invertido. 5) Imprimir se é palíndromo.
Úteis: lower, replace, strip, slicing [::-1].
Armadilhas: espaços, acentos e pontuação (decida se vai ignorar só espaços ou também sinais).
Teste rápido:

“arara” → palíndromo.

“ovo” → palíndromo.

“Python” → não é.
"""

palavra = input("Digite a palavra: ").lower().strip().replace(" ", "")
invertida = palavra[::-1]
eh_polindromo = (palavra == invertida)

if eh_polindromo:
    print("É polindromo")
else:
    print("Não é polindromo")