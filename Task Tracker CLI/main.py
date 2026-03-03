"""
equisitos
O aplicativo deve ser executado a partir da linha de comando, aceitar ações e entradas do usuário como argumentos e armazenar as tarefas em um arquivo JSON. O usuário deve ser capaz de:

Adicionar, atualizar e excluir tarefas

Marque uma tarefa como em andamento ou concluída.

Liste todas as tarefas

Liste todas as tarefas que foram realizadas.

Liste todas as tarefas que não foram concluídas.

Liste todas as tarefas que estão em andamento.

Seguem algumas restrições para orientar a implementação:

Você pode usar qualquer linguagem de programação para construir este projeto.

Utilize argumentos posicionais na linha de comando para aceitar entradas do usuário.

Utilize um arquivo JSON para armazenar as tarefas no diretório atual.

O arquivo JSON deve ser criado caso ainda não exista.

Utilize o módulo de sistema de arquivos nativo da sua linguagem de programação para interagir com o arquivo JSON.

Não utilize nenhuma biblioteca ou framework externo para construir este projeto.

Assegure-se de lidar com erros e casos extremos de forma adequada.
"""

import json


def main():
    print("Bem-vindo ao Task Tracker CLI!")
    print("Digite 'help' para ver os comandos disponíveis.")
    while True:
        command = input(">> ").strip().lower()
        if command == "help":
            print("Comandos disponíveis:")
            print("add - Adicionar uma nova tarefa")
            print("update - Atualizar uma tarefa existente")
            print("delete - Excluir uma tarefa")
            print("mark - Marcar uma tarefa como em andamento ou concluída")
            print("list all - Listar todas as tarefas")
            print("list completed - Listar todas as tarefas concluídas")
            print("list pending - Listar todas as tarefas não concluídas")
            print("list in-progress - Listar todas as tarefas em andamento")
            print("exit - Sair do aplicativo")
        elif command == "add":
            id = int(input("Digite o ID da tarefa: "))
            title = input("Digite o título da tarefa: ")
            description = input("Digite a descrição da tarefa: ")
            create(
                {
                    "id": id,
                    "title": title,
                    "description": description,
                    "status": "pending",
                }
            )
            pass
        elif command == "update":
            # Lógica para atualizar uma tarefa existente
            pass
        elif command == "delete":
            # Lógica para excluir uma tarefa
            pass
        elif command == "mark":
            # Lógica para marcar uma tarefa como em andamento ou concluída
            pass
        elif command == "list all":
            # Lógica para listar todas as tarefas
            pass
        elif command == "list completed":
            # Lógica para listar todas as tarefas concluídas
            pass
        elif command == "list pending":
            # Lógica para listar todas as tarefas não concluídas
            pass
        elif command == "list in-progress":
            # Lógica para listar todas as tarefas em andamento
            pass
        elif command == "exit":
            print("Saindo do Task Tracker CLI. Até logo!")
            break
        else:
            print(
                "Comando desconhecido. Digite 'help' para ver os comandos disponíveis."
            )


def create(new_item):
    try:
        with open("db.json", "r+") as file:
            data = json.load(file)
    except FileNotFoundError:
        data = []
    data.append(new_item)
    with open("db.json", "w") as file:
        json.dump(data, file, indent=4)


if __name__ == "__main__":
    main()
