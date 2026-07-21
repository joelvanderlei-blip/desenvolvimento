tarefas_sprint = []

tarefas_sprint.append('lavar')
tarefas_sprint.append('comer')
tarefas_sprint.append('dormir')
tarefas_sprint.append('levantar')


total = len(tarefas_sprint)
print(f'Total de tarefas registradas {total}')

for i in tarefas_sprint:
    print(f'Tarefas pendentes: {i}')


remover_tarefa = tarefas_sprint.remove(input('Remova uma tarefa: '))

total = len(tarefas_sprint)
print('')
print(f'Total de tarefas pendentes: {total}')

for i in tarefas_sprint: 
    print(f'tarefas pendentes: {i}')
    

Forma_complexa

tarefas_sprint = []

for i in range(4):
    adicionar_tarefa = tarefas_sprint.append(input('Adicione tarefa: '))
print('')

total = len(tarefas_sprint)
print(f'Total de tarefas registradas {total}')

for i in tarefas_sprint:
    print(f'Tarefas pendentes: {i}')
print('')
    
remover_tarefa = tarefas_sprint.remove(input('Remova uma tarefa: '))
print('')

total = len(tarefas_sprint)
print(f'Total de tarefas pendentes: {total}')

for i in tarefas_sprint: 
    print(f'tarefas pendentes: {i}')
print('')