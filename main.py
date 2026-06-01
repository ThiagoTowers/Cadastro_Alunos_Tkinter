from tkinter import *
import subprocess
import sys


def abrir_alunos():
    subprocess.Popen([sys.executable, "telaAlunos.py"])


def abrir_disciplinas():
    subprocess.Popen([sys.executable, "telaDisciplinas.py"])


def abrir_notas():
    subprocess.Popen([sys.executable, "telaNotas.py"])


janela = Tk()
janela.title("Sistema Escolar")
janela.geometry("400x300")


Label(
    janela,
    text="Sistema de Gestão Escolar",
    font=("Arial", 16, "bold")
).pack(pady=20)


Button(
    janela,
    text="Cadastro de Alunos",
    width=25,
    command=abrir_alunos
).pack(pady=10)


Button(
    janela,
    text="Cadastro de Disciplinas",
    width=25,
    command=abrir_disciplinas
).pack(pady=10)


Button(
    janela,
    text="Cadastro de Notas",
    width=25,
    command=abrir_notas
).pack(pady=10)


Button(
    janela,
    text="Sair",
    width=25,
    command=janela.quit
).pack(pady=20)


janela.mainloop()