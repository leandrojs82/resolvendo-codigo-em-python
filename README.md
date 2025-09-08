# Exercícios de Python — Enunciados e Guia

> **Ambiente**: Python 3.x • VS Code  
> **Objetivo**: praticar entradas/saídas, strings, condicionais e operadores da linguagem.

## Como executar localmente
1. Instale o **Python 3**.
2. Abra o projeto no **VS Code** e instale a extensão “Python” (Microsoft).
3. Crie um arquivo por exercício (ex.: `ex01.py`, `ex02.py`, …).
4. Rode no terminal integrado:
   - Windows: `python ex01.py` (ou `py ex01.py`)
   - macOS/Linux: `python3 ex01.py`

> Dica: se o programa usa `input()`, **sempre rode no terminal** (não no “Run Selection”).

---

## 📘 Estrutura sugerida
```
.
├─ exercicio01.py
├─ exercicio02.py
├─ exercicio03.py
├─ exercicio04.py
├─ exercicio5.py
└─ exercicio06.py
```

---

## ✅ Regras gerais
- **Não** entregar código pronto aqui; cada exercício deve ser implementado pelo aluno.
- Use `input()` para ler dados e `print()` para exibir resultados.
- Trate entradas inválidas quando fizer sentido (ex.: divisão por zero).
- Comente o código explicando **o porquê** das decisões principais.

---

## 1) Concatenando Dados
**Descrição:** Receba **dois textos** do usuário e **concatene-os** em uma única string.

**Objetivos de aprendizagem:** `input`, manipulação de `str`, `strip`, concatenação.

**Requisitos mínimos:**
- Ler dois valores textuais.
- Remover espaços das **pontas** (`strip`).
- Imprimir o resultado concatenado (defina o **separador**: nenhum, espaço, hífen, etc.).

**Validações/decisões:**
- O que fazer se o usuário digitar vazio? (mensagem ou aceitar)
- Separador será fixo ou perguntado ao usuário?

**Exemplos de I/O:**
- Entradas: `Leandro`, `Silva` → Saída (com espaço): `Leandro Silva`
- Entradas: `A`, `B` → Saída (sem separador): `AB`

**Checklist:**
- [ ] Lê 2 entradas
- [ ] Aplica `strip()`
- [ ] Concatena conforme regra definida
- [ ] Exibe resultado

---

## 2) Repetindo Textos
**Descrição:** Receba uma **string** e um **número inteiro** e retorne o texto repetido **n** vezes.

**Objetivos de aprendizagem:** conversão com `int`, multiplicação de strings (`str * int`).

**Requisitos mínimos:**
- Ler um texto e um número inteiro (`int(...)`).
- Exibir o texto repetido **sem** separador (ou defina um).

**Validações/decisões:**
- O que fazer para `n ≤ 0`? (string vazia ou mensagem)

**Exemplos de I/O:**
- `Oi`, `3` → `OiOiOi`
- `X`, `0` → ` ` (vazio)

**Checklist:**
- [ ] Converte a quantidade para `int`
- [ ] Usa repetição `str * int`
- [ ] Exibe o resultado

---

## 3) Operações Matemáticas Simples
**Descrição:** Solicite **dois números** e uma **operação** (`+`, `-`, `*`, `/`). Exiba o resultado.

**Objetivos de aprendizagem:** `if/elif/else`, operadores aritméticos, tratamento de erros.

**Requisitos mínimos:**
- Ler dois números (pode ser `int` ou `float`).
- Ler a operação como **texto**.
- Executar apenas a operação escolhida.
- Tratar **divisão por zero**.

**Validações/decisões:**
- O que fazer com operação inválida?
- Exibir resultado com formatação (ex.: 2 casas decimais)?

**Exemplos de I/O:**
- `10`, `3`, `+` → `13`
- `7`, `0`, `/` → mensagem: “Não é possível dividir por zero.”

**Checklist:**
- [ ] Lê 2 números
- [ ] Lê a operação (`str`)
- [ ] Aplica `if/elif/else`
- [ ] Trata divisão por zero
- [ ] Exibe resultado (apenas da operação escolhida)

---

## 4) Verificando Números Pares e Ímpares
**Descrição:** Receba um **inteiro** e informe se é **par** ou **ímpar**.

**Objetivos de aprendizagem:** operador módulo `%`, condicionais.

**Requisitos mínimos:**
- Calcular `n % 2`.
- Se `0` → “par”; senão → “ímpar”.

**Exemplos de I/O:**
- `8` → `Número é par.`
- `13` → `Número é ímpar.`
- `-4` → `Número é par.`

**Checklist:**
- [ ] Converte para `int`
- [ ] Usa `% 2`
- [ ] Exibe mensagem correta

---

## 5) Calculando Média de Notas
**Descrição:** Calcule a **média** de **três** notas fornecidas.

**Objetivos de aprendizagem:** `float`, soma e divisão, formatação de saída.

**Requisitos mínimos:**
- Ler 3 valores (use `float`).
- Média = `(n1 + n2 + n3) / 3`.
- Exibir a média (considere arredondar).

**Validações/decisões:**
- Notas serão 0–10? Validar intervalo?
- Formatar para **2 casas** (`round` ou f-string).

**Exemplos de I/O:**
- `7, 8, 9` → `8.0`
- `5.5, 6.0, 6.5` → `6.0`

**Checklist:**
- [ ] Lê 3 `float`
- [ ] Calcula média corretamente
- [ ] Formata saída (opcional)
- [ ] Exibe resultado

---

## 6) Verificando Palíndromos
**Descrição:** Verifique se uma palavra (ou frase) é **palíndromo**.

**Objetivos de aprendizagem:** manipulação de strings, normalização, slicing.

**Modo simples (mínimo):**
- Transformar em minúsculas.
- Remover espaços.
- Inverter e comparar.

**Modo completo (opcional):**
- Ignorar **espaços, pontuação e acentos**.
- Dicas: `str.isalnum`, `unicodedata.normalize('NFD', ...)` + filtrar categoria `'Mn'`.

**Exemplos de I/O:**
- `arara` → palíndromo
- `A r a r a` (ignora espaços) → palíndromo
- `Socorram-me, subi no ônibus em Marrocos!` (modo completo) → palíndromo
- `Python` → não é

**Checklist:**
- [ ] Normaliza (minúsculas; remover espaços internos no mínimo)
- [ ] (Opcional) remove pontuação/acentos
- [ ] Inverte com slicing `[::-1]`
- [ ] Compara e exibe mensagem

---

## 🧪 Dicas de testes manuais
- Varie entradas com **espaços**, **maiúsculas/minúsculas** e **acentos**.
- Tente entradas **inválidas** (ex.: letras onde deveria ser número) para ver comportamento.
- Para divisão, teste **0** no divisor.

---

## 💡 Boas práticas
- Comente **por quê** (não o óbvio “o quê”).
- Use nomes de variáveis claros.
- Mensagens ao usuário devem ser diretas e com acentuação correta.
- Faça `strip()` em entradas textuais para evitar espaços acidentais nas pontas.

---

## Licença
Escolha e adicione uma licença (ex.: MIT).

---

## Contribuições
Sugestões via Pull Request são bem-vindas. Mantenha os enunciados **sem soluções completas** neste README.
