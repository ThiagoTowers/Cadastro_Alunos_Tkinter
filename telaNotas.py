from tkinter import *
from tkinter import ttk, messagebox

import notas

id_selecionado = None


def incluir():
    resultado = notas.inserir(
        entry_aluno.get(),
        entry_disciplina.get(),
        entry_nota.get()
    )

    if resultado is True:
        listar()
        limpar()

        messagebox.showinfo(
            "Sucesso",
            "Nota incluída!"
        )

    elif resultado == "aluno":
        messagebox.showwarning(
            "Aviso",
            "Aluno não encontrado."
        )

    elif resultado == "disciplina":
        messagebox.showwarning(
            "Aviso",
            "Disciplina não encontrada."
        )

    else:
        messagebox.showwarning(
            "Aviso",
            "Preencha todos os campos."
        )


def listar():
    for item in tabela.get_children():
        tabela.delete(item)

    for linha in notas.listar():
        tabela.insert("", END, values=linha)


def selecionar(event):
    global id_selecionado

    item = tabela.selection()

    if item:
        valores = tabela.item(item[0], "values")

        id_selecionado = valores[0]

        entry_aluno.delete(0, END)
        entry_aluno.insert(0, valores[1])

        entry_disciplina.delete(0, END)
        entry_disciplina.insert(0, valores[2])

        entry_nota.delete(0, END)
        entry_nota.insert(0, valores[3])


def alterar():
    global id_selecionado

    if not id_selecionado:
        messagebox.showwarning(
            "Aviso",
            "Selecione uma nota."
        )
        return

    resultado = notas.alterar(
        id_selecionado,
        entry_aluno.get(),
        entry_disciplina.get(),
        entry_nota.get()
    )

    if resultado is True:
        listar()
        limpar()

        messagebox.showinfo(
            "Sucesso",
            "Nota alterada!"
        )

    elif resultado == "aluno":
        messagebox.showwarning(
            "Aviso",
            "Aluno não encontrado."
        )

    elif resultado == "disciplina":
        messagebox.showwarning(
            "Aviso",
            "Disciplina não encontrada."
        )

    else:
        messagebox.showwarning(
            "Aviso",
            "Preencha todos os campos."
        )


def excluir():
    global id_selecionado

    if not id_selecionado:
        messagebox.showwarning(
            "Aviso",
            "Selecione uma nota."
        )
        return

    notas.excluir(id_selecionado)

    listar()
    limpar()

    messagebox.showinfo(
        "Sucesso",
        "Nota excluída!"
    )


def limpar():
    global id_selecionado

    id_selecionado = None

    entry_aluno.delete(0, END)
    entry_disciplina.delete(0, END)
    entry_nota.delete(0, END)


janela = Tk()
janela.title("Cadastro de Notas")
janela.geometry("750x450")

# CAMPOS

Label(janela, text="Aluno").grid(
    row=0,
    column=0,
    pady=5
)

entry_aluno = Entry(janela)
entry_aluno.grid(row=0, column=1)


Label(janela, text="Disciplina").grid(
    row=1,
    column=0,
    pady=5
)

entry_disciplina = Entry(janela)
entry_disciplina.grid(row=1, column=1)


Label(janela, text="Nota").grid(
    row=2,
    column=0,
    pady=5
)

entry_nota = Entry(janela)
entry_nota.grid(row=2, column=1)

# BOTÕES

frame_botoes = Frame(janela)
frame_botoes.grid(
    row=3,
    column=0,
    columnspan=5,
    pady=10
)

Button(
    frame_botoes,
    text="Incluir",
    width=12,
    command=incluir
).grid(row=0, column=0, padx=5)

Button(
    frame_botoes,
    text="Listar",
    width=12,
    command=listar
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
    text="Sair",
    width=12,
    command=janela.destroy
).grid(row=0, column=4, padx=5)

# TABELA

tabela = ttk.Treeview(
    janela,
    columns=("id", "aluno", "disciplina", "nota"),
    show="headings"
)

tabela.heading("id", text="ID")
tabela.heading("aluno", text="Aluno")
tabela.heading("disciplina", text="Disciplina")
tabela.heading("nota", text="Nota")

tabela.grid(
    row=4,
    column=0,
    columnspan=5,
    pady=20
)

tabela.bind(
    "<<TreeviewSelect>>",
    selecionar
)

listar()

janela.mainloop()