nome = input('nome da startup: ')
socios = int(input('QUnatidade de sócios: '))
faturamento = float(input('Faturamento mensal: '))
prototipo = input('possui protótipos funcional? (1 para Sim, 0 para Não): ')

possui_prototipo = prototipo == '1'

startup_dados = {
    'nome': nome,
    'socios': socios,
    'faturamento': faturamento,
    'prototipo': possui_prototipo
}

print('=========FICHA DA STARTUP=========')
print(f'Startup: {startup_dados['nome']}')
print(f'Sócios: {startup_dados['socios']}')
print(f'faturamento: {startup_dados['faturamento']: .2f}')
print(f'prototipo: {startup_dados['prototipo']}')
