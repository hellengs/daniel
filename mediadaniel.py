
import math

nota1 = float(input("digite a nota 1:"))
nota2 = float(input("digite a nota 2:"))
nota3 = float(input("digite a nota 3"))

media = round(nota1 + nota2 + nota3) / 3
media = math.ceil(media)
#media = round(media, 0)

# aqui outra forma de arrendondar:
# a media é maior que 7 entao é aprovado

print("A média foi de:", media)

if media <= 7: 
    print("aprovado")

elif media <7 and média >=5:
        print("em recuperação")

else:
            print("reprovado")