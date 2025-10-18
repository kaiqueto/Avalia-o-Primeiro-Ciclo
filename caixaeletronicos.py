
saldo = 1000
histTransa = []
while True:
     
    print("""
    Seja bem-vindo ao caixa eletrônico!
    Aqui não temos dó do seu dinheiro.
      Seguintes opções:
      [1] Depositar
      [2] Sacar
      [3] Ver saldo
      [4] Ver histórico
      [5] Sair                      """)
    
    try:
        opcao = int(input("Qual a opção você deseja? "))
            
        if opcao == 1:
            valor= float(input("Você está na opção de depósito!\nQuanto você deseja depositar? "))
                
                
            while True:
                confirmacao = input("Você confirma a trasação? (sim/não) ")
                confirmacao = confirmacao.lower()

                if (confirmacao == "não" or confirmacao == "nao"):
                    print("Operação encerrada!")
                    break
                
                    
                elif confirmacao == "sim":
                    print("Operação realizada")
                    saldo = saldo + valor
                    print(f"A operação de saque foi realizado.\nVocê guardou o valor de R${valor}\nSeu saldo atual é R${saldo}")
                    histTransa.append(saldo)
                    break
                    
                else:
                        print("Valor não esperado!")
                
        elif opcao == 2: 
            saque = float(input("Digite um valor para sacar: R$"))
            while True:   
                confirmacao = input("Você confirma a trasação? (sim/não) ")
                confirmacao = confirmacao.lower()

                if confirmacao == "sim":
                    if saque > saldo:
                        print("Você não tem saldo suficiente!")
                        break
                    elif saque<= saque:
                        saldo -= saque
                        print(f"Operação realizada!\nVocê sacou R${saque}\nSeu saldo atual é R${saldo}")
                        histTransa.append(saldo)
                        break  
                else:
                    print("Operação cancelada!")
                    break 
        elif opcao == 3:
            while True:   
                confirmacao = input("Você confirma a trasação? (sim/não) ")
                confirmacao = confirmacao.lower()
                if confirmacao == "sim":
                    print(f"O seu saldo atual é R${saldo}!")
                    break
                else:
                    print("Operação cancelada!")
                    break
        elif opcao == 4:
            while True:   
                confirmacao = input("Você confirma a trasação? (sim/não) ")
                confirmacao = confirmacao.lower()

                if confirmacao == "sim":    
                    for transacoes in histTransa:
                        print(f"Segue abaixa o seu hostórico de transações:\n{transacoes}")
                        break
    except:
        print("Valor inesperado!")