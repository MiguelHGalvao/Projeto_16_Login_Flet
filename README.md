# Projeto: cadastro e login com Flet + SQLite

Exercício educacional da Fábrica de Programadores, proposta original do professor [Mateus de Sousa](https://github.com/msousa07). Implementação e evolução no fork de Miguel Galvão. A versão inicial registrava login e senha em CSV; esta revisão mantém a interface de cadastro e acrescenta a verificação local de senha, reaproveitando a proposta de SQLite.

## Executar localmente

Em um ambiente virtual, instale a versão de Flet usada no exercício:

```bash
python -m pip install -r requirements.txt
python app.py
```

Cadastre um login fictício (3–64 caracteres) e senha de teste (12–128 caracteres), depois use Entrar para verificar a autenticação.

## Segurança e limites

- SQLite armazena apenas login, salt aleatório e hash de senha derivado por scrypt.
- Consultas parametrizadas; logins únicos, sem distinção de maiúsculas/minúsculas ASCII.
- Banco gerado localmente em `Relatorios/usuarios.db`, excluído do Git juntamente com o CSV antigo.
- Nenhum registro anterior é importado. Os valores da aula eram fictícios; a versão original permanece no histórico.
- A senha é limpa do campo após a operação. Não há sessão, controle de tentativas, recuperação de senha, autenticação multifator ou autorização para páginas protegidas.
- Protótipo local de aprendizagem: não usar em produção, em rede pública ou para dados reais.

Referência: [OWASP Password Storage Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html).

## Testes

```bash
python -m unittest discover -s tests -v
```

Os testes usam um banco temporário e verificam cadastro, autenticação, senha inválida, duplicidade, salting e entrada semelhante a SQL. A interface Flet requer validação manual local.

## Histórico

Esta revisão preserva o projeto original e o histórico do fork; não altera o repositório do professor.
