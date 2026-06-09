# faturamento = 1000
# custo = 1400

# lucro = faturamento - custo

# if lucro >=0:
#     print("Deu lucro", lucro)
# else:
#     print("Não deu lucro", lucro)

# #exercícios

# lista_produtos = ["city", "santos", "palmeiras", "liverpool", "real"]
# print(lista_produtos)

# escreva_produto = input("Digite alguma camisa que você queria: ")

# if escreva_produto in lista_produtos:
#     print("A camisa já está separada!")
# else:
#     print(f"A camisa do {escreva_produto} vai ser separada!")
#     lista_produtos.append(escreva_produto)

# print(lista_produtos)

#exercícios

# vendas = input("Quantas vendas você fez nesse mês? ")
# vendas = int(vendas)

# if vendas >= 15000:
#     print("Você vai ganhar 500 bônus, pois suas vendas foi de", vendas)
# elif vendas >= 5000:
#     print("Você vai ganhar 100 bônus, pois suas vendas foi de", vendas)
# else:
#     print("Você não vai receber bônus, pois suas vendas foi de", vendas)

# exercícios

# vendinha = input("Quantas vendas você fez nesse mês? ")
# vendinha = int(vendinha)

# if vendinha >= 15000:
#     bonus = 500
# elif vendinha >= 5000:
#     bonus = 100
# else:
#     bonus = 0   

# print(f"O bônus do funcionario vai ser de {bonus}")

# exercícios

venda_empresa = input("Qual foi as vendas totais da empresa? ")
venda_empresa = int(venda_empresa)

if venda_empresa >= 100_000:

    venda_funcionario = input("Quantas vendas você fez? ")
    venda_funcionario = int(venda_funcionario)

    if venda_funcionario >= 15_000:
        bonus = 500
    elif venda_funcionario >= 5_000:
        bonus = 100
    else:
        bonus = 0

    print(f"O funcionário ganhou {bonus} de bônus!")

else:
    print("Não receberam bônus! ")