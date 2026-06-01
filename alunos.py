from banco import conectar
import csv


def salvar_csv():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        SELECT
            id,
            nome,
            matricula,
            data_nascimento
        FROM alunos
        """
    )

    dados = cursor.fetchall()

    conn.close()

    with open(
        "alunos.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as arquivo:

        escritor = csv.writer(arquivo)

        # cabeçalho
        escritor.writerow([
            "id",
            "nome",
            "matricula",
            "data_nascimento"
        ])

        # dados
        escritor.writerows(dados)


def insert(nome, matricula, data_nascimento):
    if (
        nome.strip() == ""
        or matricula.strip() == ""
        or data_nascimento.strip() == ""
    ):
        return False

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO alunos(
            nome,
            matricula,
            data_nascimento
        )
        VALUES (?, ?, ?)
        """,
        (nome, matricula, data_nascimento)
    )

    conn.commit()
    conn.close()

    salvar_csv()
    return True


def listar():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM alunos")
    dados = cursor.fetchall()

    conn.close()
    return dados


def excluir(id_aluno):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM alunos WHERE id = ?",
        (id_aluno,)
    )

    conn.commit()
    conn.close()

    salvar_csv()


def alterar(
    id_aluno,
    nome,
    matricula,
    data_nascimento
):
    if (
        nome.strip() == ""
        or matricula.strip() == ""
        or data_nascimento.strip() == ""
    ):
        return False

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE alunos
        SET nome = ?,
            matricula = ?,
            data_nascimento = ?
        WHERE id = ?
        """,
        (
            nome,
            matricula,
            data_nascimento,
            id_aluno
        )
    )

    conn.commit()
    conn.close()

    salvar_csv()
    return True