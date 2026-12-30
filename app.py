import sqlite3

import flet as ft

from auth import autenticar, cadastrar


def main(page: ft.Page):
    page.title = "Cadastro Login"
    page.theme_mode = "dark"
    page.vertical_alignment = "center"
    page.horizontal_alignment = "center"
    page.window.center()
    page.window.width = 600
    page.window.height = 800

    def mensagem(texto, sucesso=False):
        page.open(ft.SnackBar(ft.Text(texto, color="white"),
                              bgcolor="green" if sucesso else "red", duration=2000))

    def clique(e):
        try:
            criado = cadastrar(texto_login.value, texto_senha.value)
        except ValueError as erro:
            mensagem(str(erro))
        except (OSError, RuntimeError, sqlite3.Error):
            mensagem("Não foi possível cadastrar. Tente novamente.")
        else:
            mensagem("Conta cadastrada!" if criado else "Não foi possível cadastrar esse login.", criado)
        finally:
            texto_senha.value = ""
            page.update()

    def entrar(e):
        try:
            valido = autenticar(texto_login.value, texto_senha.value)
            mensagem("Login validado!" if valido else "Login ou senha inválidos.", valido)
        except (OSError, RuntimeError, sqlite3.Error):
            mensagem("Não foi possível autenticar. Tente novamente.")
        finally:
            texto_senha.value = ""
            page.update()

    titulo = ft.Text("Login", color="white", size=40)
    texto_login = ft.TextField(label="Login", focused_border_color="GREEN",
                               width=300, autofocus=True, max_length=64)
    texto_senha = ft.TextField(label="Senha", focused_border_color="GREEN",
                               password=True, can_reveal_password=True, width=300,
                               max_length=128)
    botao_cadastro = ft.ElevatedButton("Cadastro", on_click=clique, width=100,
                                     bgcolor="BLUE", color="white")
    botao_entrar = ft.ElevatedButton("Entrar", on_click=entrar, width=100,
                                   bgcolor="GREEN", color="white")
    page.add(titulo, texto_login, texto_senha,
             ft.Row([botao_cadastro, botao_entrar], alignment="center"))


if __name__ == "__main__":
    ft.app(target=main)
