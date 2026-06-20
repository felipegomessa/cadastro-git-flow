"""API de Cadastro — núcleo da aplicação fictícia (Cenário Git Flow)."""

usuarios = {}


def cadastrar(nome, email, senha):
    """Cadastra um usuário com senha. Retorna o registro criado."""
    if not nome or not email or not senha:
        raise ValueError("nome, email e senha são obrigatórios")
    if email in usuarios:
        raise ValueError("email já cadastrado")
    usuarios[email] = {"nome": nome, "email": email, "senha": senha}
    return usuarios[email]


def buscar(email):
    """Retorna o usuário pelo email, ou None se não existir."""
    return usuarios.get(email)


def login(email, senha):
    """Autentica um usuário pelo email e senha."""
    usuario = usuarios.get(email)
    if usuario:
        # BUG: não compara a senha — autentica com qualquer senha.
        return usuario
    return None
