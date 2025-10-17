import os

os.system('cls' if os.name == 'nt' else 'clear')
quantidade_alunos = int(input("Quantos alunos serão cadastrados? "))
aluno_dados = {}
resumo_turma = []
for aluno in range(quantidade_alunos):
    situacao = ""
    nome_aluno = input("Qual o nome do aluno? ")
    while not nome_aluno.isalpha():
        print("Nome inválido")
        nome_aluno = input("Qual o nome do aluno? ")
    nota1 = float(input("Qual foi a primeira nota? "))
    while nota1 > 10 or nota1 < 0:
        print("Nota inválida")
        nota1 = float(input("Qual foi a primeira nota? "))        
    nota2 = float(input("Qual foi a segunda nota? "))
    while nota2 > 10 or nota2 < 0:
        print("Nota inválida")
        nota2 = float(input("Qual foi a segunda nota? "))
    nota3 = float(input("Qual foi a terceira nota? "))
    while nota3 > 10 or nota3 < 0:
        print("Nota inválida")
        nota3 = float(input("Qual foi a terceira nota? "))
    print("")
    media_aluno = (nota1 + nota2 + nota3) / 3
    if media_aluno >= 7.0:
            situacao = "Aprovado"
    elif media_aluno >= 5.0 and media_aluno < 7.0:
            situacao = "Recuperação"
    elif media_aluno < 5.0:
            situacao = "Reprovado"
    aluno_dados["Nome"] = nome_aluno
    aluno_dados["nota1"] = nota1
    aluno_dados["nota2"] = nota2
    aluno_dados["nota3"] = nota3
    aluno_dados["media_aluno"] = f'{media_aluno:.2f}'
    aluno_dados["situacao"] = situacao
    resumo_turma.append(aluno_dados.copy())

comprimentos = []
for sub in resumo_turma:
    nome = sub.get("Nome")         
    comprimentos.append(len(nome))

if comprimentos:
    res = max(comprimentos)
else:
    res = 0

if res < 9:
    res = 10
else:
    res += 1

print("..:: Resumo da turma ::..")
print(f"{'Nome':<{res}}{'Nota 1':<8}{'Nota 2':<8}{'Nota 3':<8}{'Media':<8}{'Situacao':<15}")

for data in resumo_turma:
    print(f"{data['Nome']:<{res}}{data['nota1']:<8}{data['nota2']:<8}{data['nota3']:<8}{data['media_aluno']:<8}{data['situacao']:<15}")


