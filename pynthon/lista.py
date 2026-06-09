vendas = [22, 100, 12, 260, 1070]
print(vendas[1])

quantidade = len(vendas)
print(quantidade)

total_vendas = sum(vendas)
print(total_vendas)

#max min media

print(max(vendas))
print(min(vendas))
print(total_vendas / quantidade)

camisas = ["santos", "arsenal", "psg", "barcelona", "betis"]
print("santos" in camisas)

posição_camisa = camisas.index("santos")
print(posição_camisa)

posição_outra = camisas[posição_camisa:]
print(posição_outra)

lista_preços = [300 , 200, 500, 600, 50]
print(lista_preços)

#o "pop" vai remover um item de acordo com a posição
camisa_removida = camisas.pop(2)
print(camisas)

camisas.append("psg")
print(camisas)

#adicionar outra lista
lista2 = ["flamengo", "vitória", "cruzeiro"]
camisas.extend(lista2)
print(camisas)

#vai inserir um item na lista de acordo com a posição
camisas.insert(1, "betis")
print(camisas)

#conta quantas vezes um item aparece na lista
print(camisas.count("betis"))

#ordena uma lista
camisas.sort()
print(camisas)

#ordena uma lista ao contrario
lista_preços.sort(reverse=True)
print(lista_preços)