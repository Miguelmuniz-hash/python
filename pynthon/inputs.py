faturamento = input("Escreva o faturamento da sua empresa neste mês:")
faturamento = faturamento.replace("R$", "").replace(",", ".")
faturamento = float(faturamento)

custo = 600

lucro = faturamento - custo
print(lucro)


venda_dia_1 = input("Quanto vc conseguiu no dia 1? ")
venda_dia_1 = venda_dia_1.replace("R$", "")
venda_dia_1 = float(venda_dia_1)

venda_dia_2 = input("Quanto vc conseguiu no dia 2? ")
venda_dia_2 = venda_dia_2.replace("R$", "")
venda_dia_2 = float(venda_dia_2)

lucro_dias = venda_dia_1 + venda_dia_2
print(lucro_dias)