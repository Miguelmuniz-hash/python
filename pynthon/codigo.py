faturamento = 1000
custo = 600

print("Faturamento: R$", faturamento)
novos_faturamento = 500 

faturamento = novos_faturamento + faturamento

impostos = 0.20 * faturamento #float = casas DECIMAIS
print(impostos)
ganho = faturamento - custo - impostos

print("Faturamento: R$", faturamento)
print("Custo: R$", custo)
print("Ganho: R$", ganho)
print("Imposto", impostos)


