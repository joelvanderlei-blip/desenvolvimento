startup = ['Carlos', 'Jozé', 'Antonio', 'Andre']

entrada = input('coloque o nome do funcionario:')

if entrada in startup:
    print('Acesso Liberado! Bem-vindo ao painel da Startup.')

else:
    print('Acesso Negado. Desenvolvedor não cadastrado na equipe.')