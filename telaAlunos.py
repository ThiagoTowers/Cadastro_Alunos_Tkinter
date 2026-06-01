from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from banco import criar_tabelas
import alunos

criar_tabelas()

janela = Tk()
janela.title("Tela Alunos")
janela.geometry("800x500")

# CAMPOS

frame_campos = Frame(janela)
frame_campos.pack(pady=10)

Label(frame_campos, text="Nome").grid(row=0, column=0)

entrada_nome = Entry(frame_campos, width=30)
entrada_nome.grid(row=0, column=1, padx=10)

Label(frame_campos, text="Matrícula").grid(row=1, column=0)

entrada_matricula = Entry(frame_campos, width=30)
entrada_matricula.grid(row=1, column=1, padx=10)

Label(
    frame_campos,
    text="Data de Nascimento"
).grid(row=2, column=0)

entrada_data = Entry(
    frame_campos,
    width=30
)
entrada_data.grid(
    row=2,
    column=1,
    padx=10
)

# LISTA

tabela = ttk.Treeview(
    janela,
    columns=(
        "id",
        "nome",
        "matricula",
        "data"
    ),
    show="headings"
)

tabela.heading("id", text="ID")
tabela.heading("nome", text="Nome")
tabela.heading("matricula", text="Matrícula")
tabela.heading("data", text="Data Nascimento")

tabela.pack(fill="both", expand=True)

id_selecionado = None


def atualizar_lista():
    for item in tabela.get_children():
        tabela.delete(item)

    for aluno in alunos.listar():
        tabela.insert("", END, values=aluno)


def incluir():
    if alunos.insert(
        entrada_nome.get(),
        entrada_matricula.get(),
        entrada_data.get()
    ):
        atualizar_lista()

        limpar()

        messagebox.showinfo(
            "Sucesso",
            "Aluno incluído!"
        )
    else:
        messagebox.showwarning(
            "Aviso",
            "Preencha todos os campos."
        )


def alterar():
    global id_selecionado

    if not id_selecionado:
        messagebox.showwarning(
            "Aviso",
            "Selecione um aluno."
        )
        return

    if alunos.alterar(
        id_selecionado,
        entrada_nome.get(),
        entrada_matricula.get(),
        entrada_data.get()
    ):
        atualizar_lista()
        limpar()

        id_selecionado = None


def excluir():
    global id_selecionado

    if not id_selecionado:
        return

    alunos.excluir(id_selecionado)

    atualizar_lista()
    limpar()

    id_selecionado = None


def limpar():
    entrada_nome.delete(0, END)
    entrada_matricula.delete(0, END)
    entrada_data.delete(0, END)


def selecionar(event):
    global id_selecionado

    item = tabela.focus()

    if item:
        valores = tabela.item(
            item,
            "values"
        )

        id_selecionado = int(valores[0])

        limpar()

        entrada_nome.insert(
            0,
            valores[1]
        )

        entrada_matricula.insert(
            0,
            valores[2]
        )

        entrada_data.insert(
            0,
            valores[3]
        )


tabela.bind(
    "<<TreeviewSelect>>",
    selecionar
)

# BOTÕES

frame_botoes = Frame(janela)
frame_botoes.pack(pady=10)

Button(
    frame_botoes,
    text="Listar",
    width=12,
    command=atualizar_lista
).grid(row=0, column=0, padx=5)

Button(
    frame_botoes,
    text="Incluir",
    width=12,
    command=incluir
).grid(row=0, column=1, padx=5)

Button(
    frame_botoes,
    text="Alterar",
    width=12,
    command=alterar
).grid(row=0, column=2, padx=5)

Button(
    frame_botoes,
    text="Excluir",
    width=12,
    command=excluir
).grid(row=0, column=3, padx=5)

Button(
    frame_botoes,
    text="Fechar",
    width=12,
    command=janela.destroy
).grid(row=0, column=4, padx=5)

atualizar_lista()

janela.mainloop()