from tkinter import *
from tkinter import ttk, messagebox
from banco import criar_tabelas
import disciplinas

criar_tabelas()

janela = Tk()
janela.title("Tela Disciplinas")
janela.geometry("900x500")

# CAMPOS

frame_campos = Frame(janela)
frame_campos.pack(pady=10)

Label(frame_campos, text="Nome").grid(row=0, column=0)
entrada_nome = Entry(frame_campos, width=20)
entrada_nome.grid(row=0, column=1, padx=5)

Label(frame_campos, text="Turno").grid(row=0, column=2)
entrada_turno = Entry(frame_campos, width=15)
entrada_turno.grid(row=0, column=3, padx=5)

Label(frame_campos, text="Sala").grid(row=1, column=0)
entrada_sala = Entry(frame_campos, width=15)
entrada_sala.grid(row=1, column=1, padx=5)

Label(frame_campos, text="Professor").grid(row=1, column=2)
entrada_professor = Entry(frame_campos, width=20)
entrada_professor.grid(row=1, column=3, padx=5)

# TABELA

tabela = ttk.Treeview(
    janela,
    columns=("id", "nome", "turno", "sala", "professor"),
    show="headings"
)

tabela.heading("id", text="ID")
tabela.heading("nome", text="Nome")
tabela.heading("turno", text="Turno")
tabela.heading("sala", text="Sala")
tabela.heading("professor", text="Professor")

tabela.pack(fill="both", expand=True)

id_selecionado = None


def limpar_campos():
    entrada_nome.delete(0, END)
    entrada_turno.delete(0, END)
    entrada_sala.delete(0, END)
    entrada_professor.delete(0, END)


def atualizar_lista():
    for item in tabela.get_children():
        tabela.delete(item)

    for disciplina in disciplinas.listar():
        tabela.insert("", END, values=disciplina)


def incluir():
    if disciplinas.inserir(
        entrada_nome.get(),
        entrada_turno.get(),
        entrada_sala.get(),
        entrada_professor.get()
    ):
        atualizar_lista()
        limpar_campos()
        messagebox.showinfo(
            "Sucesso",
            "Disciplina incluída!"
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
            "Selecione uma disciplina."
        )
        return

    if disciplinas.alterar(
        id_selecionado,
        entrada_nome.get(),
        entrada_turno.get(),
        entrada_sala.get(),
        entrada_professor.get()
    ):
        atualizar_lista()
        limpar_campos()
        id_selecionado = None

        messagebox.showinfo(
            "Sucesso",
            "Disciplina alterada!"
        )


def excluir():
    global id_selecionado

    if not id_selecionado:
        messagebox.showwarning(
            "Aviso",
            "Selecione uma disciplina."
        )
        return

    disciplinas.excluir(id_selecionado)

    atualizar_lista()
    limpar_campos()

    id_selecionado = None

    messagebox.showinfo(
        "Sucesso",
        "Disciplina excluída!"
    )


def selecionar(event):
    global id_selecionado

    item = tabela.focus()

    if item:
        valores = tabela.item(item, "values")

        id_selecionado = valores[0]

        limpar_campos()

        entrada_nome.insert(0, valores[1])
        entrada_turno.insert(0, valores[2])
        entrada_sala.insert(0, valores[3])
        entrada_professor.insert(0, valores[4])


tabela.bind("<<TreeviewSelect>>", selecionar)

# BOTÕES

frame_botoes = Frame(janela)
frame_botoes.pack(pady=10)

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
    command=atualizar_lista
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

atualizar_lista()

janela.mainloop()