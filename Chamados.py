import sqlite3


def conexao_banco():
    conexao = sqlite3.connect("chamados.db")
    cursor = conexao.cursor()

    sql = """
        CREATE TABLE IF NOT EXISTS chamados (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descricao TEXT NOT NULL,
            status TEXT NOT NULL
        )
    """

    cursor.execute(sql)
    conexao.commit()

    return conexao, cursor


def adicionar_chamado():
    titulo = input("Digite o título do chamado: ")
    descricao = input("Digite a descrição do chamado: ")
    status = input("Digite o status do chamado: ")

    conexao, cursor = conexao_banco()
    cursor.execute(
        "INSERT INTO chamados (titulo, descricao, status) VALUES (?, ?, ?)",
        (titulo, descricao, status)
    )
    conexao.commit()
    conexao.close()

    print("Chamado adicionado com sucesso!")


def listar_chamados():
    conexao, cursor = conexao_banco()
    cursor.execute("SELECT * FROM chamados")
    chamados = cursor.fetchall()
    conexao.close()

    if len(chamados) == 0:
        print("Nenhum chamado encontrado.")
    else:
        print("### LISTA DE CHAMADOS ###")
        for chamado in chamados:
            print(
                f"ID: {chamado[0]}, Título: {chamado[1]}, "
                f"Descrição: {chamado[2]}, Status: {chamado[3]}"
            )


def buscar_chamado():
    titulo = input("Digite o título do chamado que deseja buscar: ")

    conexao, cursor = conexao_banco()
    cursor.execute(
        "SELECT * FROM chamados WHERE titulo LIKE ?",
        ("%" + titulo + "%",)
    )
    chamados = cursor.fetchall()
    conexao.close()

    if len(chamados) == 0:
        print("Nenhum chamado encontrado.")
    else:
        print("### RESULTADO DA BUSCA ###")
        for chamado in chamados:
            print(
                f"ID: {chamado[0]}, Título: {chamado[1]}, "
                f"Descrição: {chamado[2]}, Status: {chamado[3]}"
            )


def atualizar_chamado():
    id_chamado = input("Digite o ID do chamado que deseja atualizar: ")

    conexao, cursor = conexao_banco()
    cursor.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (id_chamado,)
    )
    chamado = cursor.fetchone()

    if chamado is None:
        print("Chamado não encontrado.")
        conexao.close()
        return

    print(
        f"Chamado encontrado: ID: {chamado[0]}, Título: {chamado[1]}, "
        f"Descrição: {chamado[2]}, Status: {chamado[3]}"
    )

    novo_titulo = input(
        "Digite o novo título (deixe em branco para manter o atual): "
    )
    nova_descricao = input(
        "Digite a nova descrição (deixe em branco para manter o atual): "
    )
    novo_status = input(
        "Digite o novo status (deixe em branco para manter o atual): "
    )

    if novo_titulo == "":
        novo_titulo = chamado[1]
    if nova_descricao == "":
        nova_descricao = chamado[2]
    if novo_status == "":
        novo_status = chamado[3]

    cursor.execute(
        "UPDATE chamados SET titulo = ?, descricao = ?, status = ? WHERE id = ?",
        (novo_titulo, nova_descricao, novo_status, id_chamado)
    )
    conexao.commit()
    conexao.close()

    print("Chamado atualizado com sucesso!")


def remover_chamado():
    id_chamado = input("Digite o ID do chamado que deseja remover: ")

    conexao, cursor = conexao_banco()
    cursor.execute(
        "SELECT * FROM chamados WHERE id = ?",
        (id_chamado,)
    )
    chamado = cursor.fetchone()

    if chamado is None:
        print("Chamado não encontrado.")
        conexao.close()
        return

    cursor.execute(
        "DELETE FROM chamados WHERE id = ?",
        (id_chamado,)
    )
    conexao.commit()
    conexao.close()

    print("Chamado removido com sucesso!")


def menu():
    while True:
        print("\n### CHAMADOS ###")
        print("1. Adicionar chamado")
        print("2. Listar chamados")
        print("3. Buscar chamado")
        print("4. Atualizar chamado")
        print("5. Remover chamado")
        print("0. Sair")

        opcao = input("Escolha uma opção: ")

        if opcao == "1":
            adicionar_chamado()
        elif opcao == "2":
            listar_chamados()
        elif opcao == "3":
            buscar_chamado()
        elif opcao == "4":
            atualizar_chamado()
        elif opcao == "5":
            remover_chamado()
        elif opcao == "0":
            print("Saindo do programa...")
            break
        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu()