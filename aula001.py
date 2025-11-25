while True:
    print('Veja as opções abaixo:\n')
    print('1 - Soma')
    print('2 - Subtração')
    print('3 - Multiplicação')
    print('4 - Divisão')


    opcao_escolhida = input('Digite a opcção escolhida:\n')
    
    if opcao_escolhida not in ['1', '2', '3', '4']:
        print('Opção invalída.\n')
        continue

    num1 = float(input('Digite um numero:'))
    num2 = float(input('Digite outro numero:'))

    if opcao_escolhida == "1":
        print('RESULTADO:', num1 + num2)
    elif opcao_escolhida == "2":
        print('RESULTADO:', num1 - num2)
    elif opcao_escolhida == "3":
        print('RESULTADO:', num1 * num2)
    elif opcao_escolhida == "4":  
        if num2 == 0:
            print('Numero invalido')
        else:
            print('RESULTADO:', num1/num2)

    print('Deseja realizar outra operação?')
    print(' 1 - SIM')
    print(' 2 - NÃO')
    opc1 = input('Escolha uma opcção:')
    if opc1 != "1":
            print("Programa encerrado!")
            break