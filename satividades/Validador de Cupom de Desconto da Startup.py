valor_total = float(input("Qual valor total da compra? "))
cupom = input("Digite o seu cupom: ")

if cupom == "STARTUP10" :

    desconto = valor_total * 0.10

    valor_final = valor_total - desconto

    print(f"Desconto de 10% aplicado")
    print(f"Você recebera 10% de desconto")
    print(f"Valor original: R$ {valor_final: .2f}")

else:
    print(f"Valor final: {valor_total}")