def converter_real_para_dolar(valor, cotacao):
    return valor / cotacao

valor_reais = float(input("Digite o valor em Reais: "))
cotacao = float(input("Digite a cotação do Dólar: "))

resultado = converter_real_para_dolar(valor_reais, cotacao)

print(f"Valor em Dólares: US$ {resultado:.2f}")