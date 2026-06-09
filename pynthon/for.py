# for i in range(10):
#     print("Messi é melhor que o CR7!")

# numeros = [1500, 2000, 2550, 1000]

# imposto = 0.1

# for preco in numeros:
#     conta = preco * imposto
#     print(f"O preço do produto é {preco} e o imposto é {conta}")

dinheiro = [1200, 1000, 800, 2000, 1800]

imposto1 = 0.1
imposto2 = 0.15

for politica in dinheiro:

    if politica <= 1000:

        pagamento2 = politica * imposto2
        print(f"2 - O valor foi {politica}, sendo cobrado pelo o imposto {pagamento2}")

    else:
        pagamento = politica * imposto1
        print(f"1 - O valor foi {politica}, sendo cobrado pelo o imposto {pagamento}")

