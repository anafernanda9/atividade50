# Leia o nome do aluno e três notas (0–10).
#  Calcule a média aritmética e mostre:
# “Aprovado” (média ≥ 7.0), “Recuperação” 
# (5.0–6.9) ou “Reprovado” (< 5.0).
# Exiba: Nome: <nome> | Média: X.Y | Situação: <...>.
 
nome= input("digite seu nome ")

nota1= float(input("digite a primeira  nota "))
nota2= float(input("digite a segunda  nota "))
nota3= float(input("digite a teceira  nota "))

media= (nota1 + nota2 + nota3) / 3 

if media >= 7.0:
    situação="Aprovado"
elif media >= 5.0-6.9:
   situação="racuperação"

else: 
    situação="reprovado"
print(f"Nome: {nome} | Média: {media:.1f} | Situação: {situação}")