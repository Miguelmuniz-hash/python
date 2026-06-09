matemática = input("Qual foi sua nota em matemática? ")
matemática = float(matemática)
portugues = input("Qual foi sua nota em português? ")
portugues = float(portugues)
física = input("Qual foi sua nota em física? ")
física = float(física)

media_final = (matemática + portugues + física ) / 3 

if media_final == 10:
    print("EXELENTE! Você ficou com ", media_final) 
elif media_final >= 9:
    print("Muito Bem! Você ficou com ", media_final)
elif media_final >= 7:
    print("Você passou de ano! Você ficou com ", media_final)
else:
   print("REPROVADO! Você ficou com ", media_final)



   