import sqlite3


def conectar():
    return sqlite3.connect("escola.db")


def criar_tabelas():
    conn = conectar()
    cursor = conn.cursor()

    # TABELA ALUNOS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS alunos(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            matricula TEXT NOT NULL,
            data_nascimento TEXT NOT NULL
        )
    """)

    # TABELA DISCIPLINAS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS disciplinas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            turno TEXT NOT NULL,
            sala TEXT NOT NULL,
            professor TEXT NOT NULL
        )
    """)

    # TABELA NOTAS
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS notas(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            aluno_id INTEGER,
            disciplina_id INTEGER,
            nota REAL,
            FOREIGN KEY (aluno_id) REFERENCES alunos(id),
            FOREIGN KEY (disciplina_id) REFERENCES disciplinas(id)
        )
    """)

    conn.commit()
    conn.close()