nota = float(input("digite a primeira nota"))
nota2 = float(input("digite a segunda nota"))
nota3 = float(input ("digite a teerceira nota"))

media = (nota + nota2 + nota3 / 3)

print("A media foi:", media)

if media >=1 and media <=3:
    print("reprovado")

elif media >=4 and media <=6:
    print("em recuperação")

else:
    print("aprovado")