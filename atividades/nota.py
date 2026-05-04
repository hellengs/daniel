nota = float(input("digite a nota do aluno"))

if nota >= 0 and nota <= 5.5:
   print("nao atendido")

elif nota > 5.5 and nota <= 6.5:
   print("regular")

elif nota > 6.5 and nota <= 10:
    print("atendda")

else:
    print("número não condiz com a nota de 0 a 10") 