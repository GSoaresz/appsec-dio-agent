import sqlite3
from pathlib import Path


DATABASE = Path(__file__).with_name("lab.db")


def initialize_database():
    """Cria o banco local e popula usuários fictícios para o laboratório."""
    with sqlite3.connect(DATABASE) as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                username TEXT NOT NULL UNIQUE,
                password TEXT NOT NULL
            )
            """
        )
        connection.executemany(
            "INSERT OR IGNORE INTO users (username, password) VALUES (?, ?)",
            [
                ("aluno", "senha-lab-123"),
                ("convidado", "acesso-ficticio"),
            ],
        )


def login(username, password):
    with sqlite3.connect(DATABASE) as connection:
        # Os placeholders mantêm as entradas como valores, não como parte do SQL.
        query = (
            "SELECT username FROM users "
            "WHERE username = ? AND password = ?"
        )
        return connection.execute(query, (username, password)).fetchone() is not None


def main():
    initialize_database()
    print("Laboratório local de login (somente para uso autorizado).")
    username = input("Usuário: ")
    password = input("Senha: ")

    if login(username, password):
        print("Login realizado com sucesso.")
    else:
        print("Falha no login: usuário ou senha inválidos.")


if __name__ == "__main__":
    main()
