from banco import conectar
import csv


def salvar_csv():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            notas.id,
            alunos.nome,
            disciplinas.nome,
            notas.nota
        FROM notas
        INNER JOIN alunos
            ON notas.aluno_id = alunos.id
        INNER JOIN disciplinas
            ON notas.disciplina_id = disciplinas.id
        """
    )

    dados = cursor.fetchall()

    conn.close()

    with open(
        "notas.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as arquivo:

        escritor = csv.writer(arquivo)

        # cabeçalho
        escritor.writerow([
            "id",
            "aluno",
            "disciplina",
            "nota"
        ])

        # dados
        escritor.writerows(dados)


def inserir(aluno_id, disciplina_id, nota):
    if (
        aluno_id == ""
        or disciplina_id == ""
        or nota == ""
    ):
        return False

    conn = conectar()
    cursor = conn.cursor()

    # verifica aluno
    cursor.execute(
        "SELECT id FROM alunos WHERE id = ?",
        (aluno_id,)
    )

    aluno = cursor.fetchone()

    if not aluno:
        conn.close()
        return "aluno"

    # verifica disciplina
    cursor.execute(
        "SELECT id FROM disciplinas WHERE id = ?",
        (disciplina_id,)
    )

    disciplina = cursor.fetchone()

    if not disciplina:
        conn.close()
        return "disciplina"

    cursor.execute(
        """
        INSERT INTO notas(aluno_id, disciplina_id, nota)
        VALUES (?, ?, ?)
        """,
        (aluno_id, disciplina_id, nota)
    )

    conn.commit()
    conn.close()

    salvar_csv()
    return True


def listar():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            notas.id,
            alunos.nome,
            disciplinas.nome,
            notas.nota
        FROM notas
        INNER JOIN alunos
            ON notas.aluno_id = alunos.id
        INNER JOIN disciplinas
            ON notas.disciplina_id = disciplinas.id
        """
    )

    dados = cursor.fetchall()

    conn.close()

    return dados


def excluir(id_nota):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM notas WHERE id = ?",
        (id_nota,)
    )

    conn.commit()
    conn.close()

    salvar_csv()


def alterar(id_nota, aluno_id, disciplina_id, nota):
    if (
        aluno_id == ""
        or disciplina_id == ""
        or nota == ""
    ):
        return False

    conn = conectar()
    cursor = conn.cursor()

    # verifica aluno
    cursor.execute(
        "SELECT id FROM alunos WHERE id = ?",
        (aluno_id,)
    )

    if not cursor.fetchone():
        conn.close()
        return "aluno"

    # verifica disciplina
    cursor.execute(
        "SELECT id FROM disciplinas WHERE id = ?",
        (disciplina_id,)
    )

    if not cursor.fetchone():
        conn.close()
        return "disciplina"

    cursor.execute(
        """
        UPDATE notas
        SET aluno_id = ?,
            disciplina_id = ?,
            nota = ?
        WHERE id = ?
        """,
        (
            aluno_id,
            disciplina_id,
            nota,
            id_nota
        )
    )

    conn.commit()
    conn.close()

    salvar_csv()
    return True