from repositories import user_DAO
from models.usuarios_model import Usuarios


def autenticar(email, senha):

    usuario= user_DAO.buscar_por_email(email)

    if usuario is None:
        return None, "Usuário não encontrado"
    else:
        if usuario.senha == senha:
            return usuario, None
        else:
            return None, "Senha incorreta"


def cadastrarUsuario(nome, email, senha):
    usuario = Usuarios(nome=nome, email=email, senha=senha)
    usuario_cadastrado = user_DAO.cadastrar(usuario)

    if usuario_cadastrado is None:
        return None, "E-mail já cadastrado"
    else:
        return usuario_cadastrado, None