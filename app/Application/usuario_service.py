import bcrypt

from app.Infrastructure.usuario_repository import UsuarioRepository

class UsuarioService:
    @staticmethod
    def listar_usuarios():
        return UsuarioRepository.listar_usuarios()

    @staticmethod
    def criar_usuario(
        nome: str,
        email: str,
        telefone: str,
        senha: str,
        tipo_usuario: str
    ):
        senha_criptografada = bcrypt.hashpw(
            senha.encode(),
            bcrypt.gensalt()
        ).decode()
        return UsuarioRepository.criar_usuario(
            nome,
            email,
            telefone,
            senha_criptografada,
            tipo_usuario
        )

    @staticmethod
    def buscar_por_id(id_usuario: int):
        return UsuarioRepository.buscar_por_id(id_usuario)