### Descrição do Desafio

# Você deve criar um programa para uma escola que permita ao professor cadastrar vários alunos. O programa deverá solicitar o nome do aluno e 3 notas (de 0 a 10). Ao final, ele deve calcular a média de cada aluno, determinar sua situação ("Aprovado", "Recuperação" ou "Reprovado") e exibir um boletim completo para a turma.

listaAlunos = []
print("Seja bem bindo ao sistema de gerenciamento de notas!")
while True:
    print("""
          Escolha uma das opções:
             [1] Adicionar informações do aluno
             [2] Conferir tabela
             [3] Sair
          """)
    
    try:
        opcao = int(input("Informe a opção que deseja: "))
    except ValueError:
        print("Erro! Digite apenas números (1, 2 ou 3).")
        continue

    if opcao == 1:
        while True:    
            try:
                qtdAlunos = int(input("Informe quantos alunos tem a sua turma?"))
                break
            except ValueError:
                print("Informação errada")

        for i in range(qtdAlunos):
            print(f"\n--- Aluno {i+1} ---")
            nomeAluno = input("Informe o nome do aluno: ")

            while True:
                try:
                    nota1 = float(input("Informa a primeira nota do aluno: "))
                    nota2 = float(input("Informa a segunda nota do aluno: "))
                    nota3 = float(input("Informa a terceira nota do aluno: "))
                    if not (0 <= nota1 <= 10 and 0 <= nota2 <= 10 and 0 <= nota3 <= 10):
                        print("As notas devem estar entre 0 e 10. Tente novamente.")  
                        continue
                    else:
                        break
                except ValueError:
                    print("Valor não esperado!")
                
                
                
            media = (nota1 + nota2 + nota3)/3
            if 10 >= media >= 7:
                situacao = "Aprovado"
            elif 7 > media >=5:
                situacao = "Recuperação"
            elif 5 > media >= 0: 
                situacao = "Reprovado"
            infAlunos = [nomeAluno, nota1, nota2, nota3, media, situacao]
            listaAlunos.append(infAlunos)
            
    elif opcao == 2:
        if not listaAlunos:
            print("Nenhum aluno cadastrado ainda.")
        else:
            print("\n--- Tabela de Alunos ---")
            for aluno in listaAlunos:
                print(f"Nome: {aluno[0]} | Notas: {aluno[1]}, {aluno[2]}, {aluno[3]} | "
                    f"Média: {aluno[4]:.2f} | Situação: {aluno[5]}")
                
    elif opcao == 3:
        print("Saindo do sistema... Até logo!")
        break

    else:
        print("Opção inválida. Digite 1, 2 ou 3.")              
            