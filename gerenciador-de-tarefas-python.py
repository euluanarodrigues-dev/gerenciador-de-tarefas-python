lista_de_tarefas = []

while True:
    print("\n--- GERENCIADOR DE TAREFAS ---")
    print("1. Adicionar Tarefa")
    print("2. Listar Tarefas")
    print("3. Marcar como Concluída")
    print("4. Excluir Tarefa")
    print("5. Sair")
    
    opcao = input("Escolha uma opção (1-5): ")

    if opcao == "1":
        print("\n--- ADICIONAR TAREFA ---")
        titulo = input("Digite a nova tarefa: ")
        # Criamos um dicionário com o título e o status da tarefa
        nova_tarefa = {"titulo": titulo, "concluida": False}
        lista_de_tarefas.append(nova_tarefa)
        print(f"Tarefa '{titulo}' adicionada com sucesso!")
        
    elif opcao == "2":
        print("\n--- SUAS TAREFAS ---")
        if lista_de_tarefas:
            for i, tarefa in enumerate(lista_de_tarefas, start=1):
                # Se estiver concluída mostra [X], senão mostra [ ]
                status = "[X]" if tarefa["concluida"] else "[ ]"
                print(f"{i}. {status} {tarefa['titulo']}")
        else:
            print("Nenhuma tarefa cadastrada.")
        
    elif opcao == "3":
        print("\n--- MARCAR COMO CONCLUÍDA ---")
        if not lista_de_tarefas:
            print("Não há tarefas para concluir.")
        else:
            # Mostramos as tarefas primeiro para a pessoa escolher pelo número
            for i, tarefa in enumerate(lista_de_tarefas, start=1):
                status = "[X]" if tarefa["concluida"] else "[ ]"
                print(f"{i}. {status} {tarefa['titulo']}")
                
            try:
                indice = int(input("\nDigite o número da tarefa que deseja concluir: ")) - 1
                if 0 <= indice < len(lista_de_tarefas):
                    lista_de_tarefas[indice]["concluida"] = True
                    print(f"Tarefa '{lista_de_tarefas[indice]['titulo']}' concluída!")
                else:
                    print("[Erro] Número inválido.")
            except ValueError:
                print("[Erro] Por favor, digite um número válido.")
        
    elif opcao == "4":
        print("\n--- EXCLUIR TAREFA ---")
        if not lista_de_tarefas:
            print("Não há tarefas para excluir.")
        else:
            for i, tarefa in enumerate(lista_de_tarefas, start=1):
                print(f"{i}. {tarefa['titulo']}")
                
            try:
                indice = int(input("\nDigite o número da tarefa que deseja excluir: ")) - 1
                if 0 <= indice < len(lista_de_tarefas):
                    removida = lista_de_tarefas.pop(indice) # .pop() remove da lista
                    print(f"Tarefa '{removida['titulo']}' excluída com sucesso!")
                else:
                    print("[Erro] Número inválido.")
            except ValueError:
                print("[Erro] Por favor, digite um número válido.")
        
    elif opcao == "5":
        print("\nSaindo do programa... Até Logo!")
        break
        
    else:
        print("\n[Erro] Opção inválida! Por favor, escolha uma opção válida (1-5).")
        