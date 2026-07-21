valor_conta = float(input("Digite o valor total da conta: "))
quant_pessoas = int(input("Digite a quantidade total de membros: "))

if quant_pessoas == 0:
    print("ERRO: qunatidade nula!!")
else:

    valor_por_pessoa = valor_conta / quant_pessoas

    print("==========================")
    print("   Resultado da divisão   ")
    print("==========================")
    print(f"conta total: {valor_conta}")
    print(f"Quantidade de pessoas: {quant_pessoas}")
    print(f"Cadad pessoa deve pagar: R$ {valor_por_pessoa: .2f}")
    print("==========================")