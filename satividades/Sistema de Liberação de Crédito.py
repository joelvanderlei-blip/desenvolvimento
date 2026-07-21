faturamento = float(input('Digite o faturamento mental R$:'))
dividas_input = int(input("Possui dividas? (1 para sim, 0 para não): "))
tem_dividas = bool(dividas_input)
meses_existencia = int(input("Digite a quantidade de meses de empresa: "))

print("=======Analisando Solicitação=======")

regra_alto_faturamento = faturamento > 50000.0
regra_padrao = (faturamento >= 5000.0) and (not tem_dividas) and (meses_existencia > 6)


if regra_alto_faturamento or regra_padrao:
    print("Status: Aprovado")


    if regra_alto_faturamento:
        print("Motivo: fatura superior a R$ 50.000.0")
    else:
        print("Motivo: Fatura sem dividas anteriores")

else:
    print("Status: Reprovado")
    print("Motivo: a empresa não atende aos criterios  ")