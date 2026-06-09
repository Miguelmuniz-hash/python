


exemplo = "   BRASIL VAI GANHAR A COPA!      "

exemplo = exemplo.lower() #Deixar as letras minúsculas
exemplo = exemplo.strip() #Remover espaços tanto no início e no fim da frase
print(exemplo)

#tamanho "len"
print(len(exemplo))

#posição exata "find"
posição = exemplo.find("c")
print(posição)

posição = exemplo[20:]
print(posição)


copa = " Brasil vai ganhar "
copa = copa.strip()

país = copa[:6]
print(país)

vaiganhar = copa.replace("Brasil", "França")
print(vaiganhar)

versus = "vs"
europa = f"noruega {versus} escocia"
europa = europa.capitalize()
print(europa)
europa = europa.title()
print(europa)
europa = europa.title() + versus.upper()
print(europa)

#formatação numérica

Faturamento = 1_000
Custo = 700
margem = Custo / Faturamento

texto = f"O faturamento do produto foi de R${Faturamento:,.2f} e o custo R${Custo:.2f} com a margem de {margem:,.0%}"
print(texto)


#exercícios

#1
nome = " miguel muniz de camargo"
email = "camargommc@hotmail.com"

email = email[10:18]
print(f"O servidor é {email}")

#2
nome = nome.strip()
nome = nome.title()
nome = nome[:7]
print(f"O seu nome é {nome}")

#3
print(f"O {nome}foi cadastrado com sucesso no servidor {email}.")