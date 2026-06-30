import bcrypt
from app.Infrastructure.usuario_repository import UsuarioRepository

class LoginService:

    @staticmethod
    def autenticar(email, senha):

        usuario = UsuarioRepository.buscar_por_email(email)

        if usuario is None:
            return False

        return bcrypt.checkpw(
        senha.encode(),
        usuario.senha.encode()
    )