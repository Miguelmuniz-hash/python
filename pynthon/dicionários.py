lista_camisas = {"milan": 200, "arsenal": 300, "napoli": 100}
print(lista_camisas["milan"])

#adicionar um  item
#editar um item
#remover um item

lista_camisas["napoli"] = lista_camisas["napoli"] * 1.1
print(lista_camisas)

#adicionar um item
lista_camisas["santos"] = 500
print(lista_camisas)

quantidade = len(lista_camisas)
print(quantidade)

#remover um item
lista_camisas.pop("santos")
print(lista_camisas)

#Verificar um item no dicionário
print( 200 in lista_camisas.values())
print("milan" in lista_camisas.keys())

quantidade = len(lista_camisas)
print(quantidade)


filmes = {"rockybalboa": 200, "creed": 100, "vingadores": 300, "mazerunner": 50}

buscar_filme = input("Diga o nome do filme que você quer:")
buscar_filme = buscar_filme.strip()
buscar_filme = buscar_filme.lower()

if buscar_filme in filmes:

    escolhido = filmes[buscar_filme]

    print(f"O filme é {buscar_filme} com o preço de {escolhido}!")
else:
    print("Não temos o seu filme!")
