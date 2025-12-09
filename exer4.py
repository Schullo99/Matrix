
alunos = {}  

quantidade = int(input("Quantos alunos cadastrar? "))

for i in range(quantidade):
    print(f"Cadastro do aluno {i+1}:")
    nome = input("Nome: ")
    hobby = input("Hobby: ")
    alunos[nome] = hobby  

for nome, hobby in alunos.items():
    print(f"Nome: {nome}")
    print(f"Hobby: {hobby}")
