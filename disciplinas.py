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
            turno,
            sala,
            professor
        FROM disciplinas
        """
    )

    dados = cursor.fetchall()

    conn.close()

    with open(
        "disciplinas.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as arquivo:

        escritor = csv.writer(arquivo)

        # cabeçalho
        escritor.writerow([
            "id",
            "nome",
            "turno",
            "sala",
            "professor"
        ])

        # dados
        escritor.writerows(dados)


def inserir(nome, turno, sala, professor):
    if (
        nome == ""
        or turno == ""
        or sala == ""
        or professor == ""
    ):
        return False

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        INSERT INTO disciplinas
        (nome, turno, sala, professor)
        VALUES (?, ?, ?, ?)
        """,
        (nome, turno, sala, professor)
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
            id,
            nome,
            turno,
            sala,
            professor
        FROM disciplinas
        """
    )

    dados = cursor.fetchall()

    conn.close()

    return dados


def excluir(id_disciplina):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM disciplinas WHERE id = ?",
        (id_disciplina,)
    )

    conn.commit()
    conn.close()

    salvar_csv()


def alterar(id_disciplina, nome, turno, sala, professor):
    if (
        nome == ""
        or turno == ""
        or sala == ""
        or professor == ""
    ):
        return False

    conn = conectar()
    cursor = conn.cursor()

    cursor.execute(
        """
        UPDATE disciplinas
        SET nome = ?,
            turno = ?,
            sala = ?,
            professor = ?
        WHERE id = ?
        """,
        (nome, turno, sala, professor, id_disciplina)
    )

    conn.commit()
    conn.close()

    salvar_csv()
    return True