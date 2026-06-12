import os
import tkinter as tk
from tkinter import messagebox

ARQUIVO_TAREFAS = "tarefas.txt"

def carregar_tarefas():
    if not os.path.exists(ARQUIVO_TAREFAS):
        return []
    tarefas = []
    with open(ARQUIVO_TAREFAS, "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            partes = linha.strip().split(" | ")
            if len(partes) == 2:
                status, descricao = partes
                tarefas.append({"descricao": descricao, "concluida": status == "[X]"})
    return tarefas

def salvar_tarefas():
    with open(ARQUIVO_TAREFAS, "w", encoding="utf-8") as arquivo:
        for i in range(lista_tarefas_box.size()):
            item = lista_tarefas_box.get(i)
            status = "[X]" if item.startswith("[X]") else "[ ]"
            descricao = item.replace("[X] ", "").replace("[ ] ", "")
            arquivo.write(f"{status} | {descricao}\n")

def atualizar_lista_visual():
    lista_tarefas_box.delete(0, tk.END)
    tarefas = carregar_tarefas()
    for tarefa in tarefas:
        status = "[X]" if tarefa["concluida"] else "[ ]"
        lista_tarefas_box.insert(tk.END, f"{status} {tarefa['descricao']}")

def adicionar_tarefa():
    descricao = entrada_tarefa.get().strip()
    if descricao:
        with open(ARQUIVO_TAREFAS, "a", encoding="utf-8") as arquivo:
            arquivo.write(f"[ ] | {descricao}\n")
        entrada_tarefa.delete(0, tk.END)  # Limpa o campo de digitação
        atualizar_lista_visual()
    else:
        messagebox.showwarning("Aviso", "Por favor, digite uma descrição para a tarefa.")

def concluir_tarefa():
    try:
        indice_selecionado = lista_tarefas_box.curselection()[0]
        item = lista_tarefas_box.get(indice_selecionado)
        
        if item.startswith("[ ]"):
            novo_item = item.replace("[ ]", "[X]", 1)
            lista_tarefas_box.delete(indice_selecionado)
            lista_tarefas_box.insert(indice_selecionado, novo_item)
            salvar_tarefas()
        else:
            messagebox.showinfo("Informação", "Esta tarefa já está concluída!")
    except IndexError:
        messagebox.showwarning("Aviso", "Selecione uma tarefa da lista para concluir.")

def excluir_tarefa():
    try:
        indice_selecionado = lista_tarefas_box.curselection()[0]
        lista_tarefas_box.delete(indice_selecionado)
        salvar_tarefas()
        messagebox.showinfo("Sucesso", "Tarefa excluída com sucesso!")
    except IndexError:
        messagebox.showwarning("Aviso", "Selecione uma tarefa da lista para excluir.")


janela = tk.Tk()
janela.title("Gerenciador de Tarefas Acadêmico")
janela.geometry("450x450")
janela.configure(bg="#f0f2f5")  

titulo = tk.Label(janela, text="Minhas Tarefas", font=("Arial", 16, "bold"), bg="#f0f2f5", fg="#333333")
titulo.pack(pady=10)

frame_entrada = tk.Frame(janela, bg="#f0f2f5")
frame_entrada.pack(pady=5)

entrada_tarefa = tk.Entry(frame_entrada, font=("Arial", 12), width=25)
entrada_tarefa.pack(side=tk.LEFT, padx=5)

botao_adicionar = tk.Button(frame_entrada, text="Adicionar", font=("Arial", 10, "bold"), bg="#4CAF50", fg="white", command=adicionar_tarefa)
botao_adicionar.pack(side=tk.LEFT)

lista_tarefas_box = tk.Listbox(janela, font=("Arial", 12), width=40, height=12, selectbackground="#a6a6a6")
lista_tarefas_box.pack(pady=15)

frame_botoes = tk.Frame(janela, bg="#f0f2f5")
frame_botoes.pack(pady=5)

botao_concluir = tk.Button(frame_botoes, text="Concluir Tarefa", font=("Arial", 10, "bold"), bg="#2196F3", fg="white", width=15, command=concluir_tarefa)
botao_concluir.pack(side=tk.LEFT, padx=10)

botao_excluir = tk.Button(frame_botoes, text="Excluir Tarefa", font=("Arial", 10, "bold"), bg="#f44336", fg="white", width=15, command=excluir_tarefa)
botao_excluir.pack(side=tk.LEFT, padx=10)

atualizar_lista_visual()

janela.mainloop()
