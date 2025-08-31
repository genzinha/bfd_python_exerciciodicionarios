"""
Verificando existência de uma chave

Verifique se a chave "telefone" existe no dicionário:

contato = {"nome": "Ana", "email": "ana@email.com"}
Contando frequência de palavras

Escreva uma função que receba uma lista de palavras e retorne um dicionário com a contagem de cada palavra.

palavras = ["maçã", "banana", "maçã", "laranja", "banana", "maçã"]
Invertendo um dicionário

Dado o dicionário:

d = {"a": 1, "b": 2, "c": 3}
Crie um novo dicionário invertendo as chaves e os valores: {1: "a", 2: "b", 3: "c"}.

Dicionário com listas

Crie um dicionário onde cada chave é o nome de um aluno e o valor é uma lista com 3 notas. Depois, imprima a média de cada aluno.
Mesclando dois dicionários

Escreva uma função que recebe dois dicionários e retorna um novo dicionário contendo todos os pares chave-valor. Se houver chaves repetidas, o valor do segundo dicionário deve prevalecer.
Ordenando dicionário por valor

Dado o dicionário:

pontuacoes = {"João": 50, "Maria": 80, "Pedro": 70}
Imprima os itens do dicionário ordenados pela pontuação (valor), do maior para o menor.
"""

#1. Crie um dicionário simples: 
#   Crie um dicionário chamado aluno com as chaves: "nome", "idade" e "nota", e preencha com valores fictícios.

aluno = {
    "nome":"Zé",
    "idade":12,
    "nota": 10
}

#2. Acessando valores /Dado o dicionário:
# produto = {"nome": "Caneta", "preço": 2.5, "estoque": 100}
# Imprima o nome do produto e a quantidade em estoque.

produto = {"nome": "Caneta", "preço": 2.5, "estoque": 100}
nome_produto = produto["nome"]
qtd_estoque_produto = produto["estoque"]

print(f"O nome do produto é {nome_produto}, e temos {qtd_estoque_produto} no estoque!")

#3. Adicionando novos pares chave-valor / Dado o dicionário:
# pessoa = {"nome": "Carlos", "idade": 30}
# Adicione uma nova chave "cidade" com valor "São Paulo".

pessoa = {"nome": "Carlos", "idade": 30}
pessoa["cidade"] = "São Paulo"

# 4. Removendo elementos / Dado o dicionário:
# carro = {"marca": "Ford", "modelo": "Fiesta", "ano": 2010}
# Remova a chave "ano" do dicionário.

carro = {"marca": "Ford", "modelo": "Fiesta", "ano": 2010}
del carro["ano"]
print(carro)

#5. Verificando existência de uma chave
# Verifique se a chave "telefone" existe no dicionário:
# contato = {"nome": "Ana", "email": "ana@email.com"}

contato = {"nome": "Ana", "email": "ana@email.com"}

if "telefone" in contato:
    print(f"O telefone de {contato['nome']} é {contato['telefone']}.")
else:
    print("Não tem nenhum telefone cadastrado no sistema")

#ou

telefone = contato.get("telefone", "Não cadastrado")
print(f"Telefone: {telefone}")

#6. Contando frequência de palavras
# Escreva uma função que receba uma lista de palavras e retorne um dicionário com a contagem de cada palavra.
# palavras = ["maçã", "banana", "maçã", "laranja", "banana", "maçã"]

palavras = ["maçã", "banana", "maçã", "laranja", "banana", "maçã"]

frequencia = {}
for palavra in palavras:
    if palavra in frequencia:
        frequencia[palavra] += 1
    else:
        frequencia[palavra] = 1

print(frequencia)

# 7. Invertendo um dicionário / Dado o dicionário:
# d = {"a": 1, "b": 2, "c": 3}
# Crie um novo dicionário invertendo as chaves e os valores: {1: "a", 2: "b", 3: "c"}.

d = {"a": 1, "b": 2, "c": 3}
d_invertido = {}

for chave, valor in d.items():
    d_invertido[valor] = chave

print(d_invertido)

# 8. Dicionário com listas
# Crie um dicionário onde cada chave é o nome de um aluno e o valor é uma lista com 3 notas. Depois, imprima a média de cada aluno.

notas_alunos = {
    "Fred": [3, 6, 9.1, 6],
    "Rico": [9, 7.5, 10, 8],
    "Ocir": [1, 0, 2, 3.1],
    "Derf": [10, 10, 10, 9.9]
}

print("Média das notas dos alunos:")

for nome, notas in notas_alunos.items():
    media = sum(notas) / len(notas)
    print(f"{nome}: {media:.2f}")

print(notas_alunos)

# 9. Mesclando dois dicionários
# Escreva uma função que recebe dois dicionários e retorna um novo dicionário contendo todos os pares chave-valor. Se houver chaves repetidas, o valor do segundo dicionário deve prevalecer.

d1 = {"a": 1, "b": 2}
d2 = {"c": 3, "d": 4, "a": 5}

d_mesclado = {**d1, **d2}

print(d_mesclado)

# 10. Ordenando dicionário por valor / Dado o dicionário:
# pontuacoes = {"João": 50, "Maria": 80, "Pedro": 70}
# Imprima os itens do dicionário ordenados pela pontuação (valor), do maior para o menor.

pontuacoes = {"João": 50, "Maria": 80, "Pedro": 70}

valores_ordenados = sorted(pontuacoes.values(), reverse=True)
pontuacoes_ordenadas = {}

for valor in valores_ordenados:
    for chave, item_valor in pontuacoes.items():
        if item_valor == valor:
            pontuacoes_ordenadas[chave] = valor
            del pontuacoes[chave]
            break

print("Pontuações ordenadas:")
for nome, pontuacao in pontuacoes_ordenadas.items():
    print(f"{nome}: {pontuacao}")