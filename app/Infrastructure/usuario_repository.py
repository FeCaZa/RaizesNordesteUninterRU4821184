from app.Domain.usuarios import Usuario
from app.Infrastructure.database import SessionLocal

class UsuarioRepository:

    @staticmethod
    def criar_usuario(
            nome,
            email,
            telefone,
            senha,
            tipo_usuario
    ):

        db = SessionLocal()

        usuario = Usuario(
            nome=nome,
            email=email,
            telefone=telefone,
            senha=senha,
            tipo_usuario=tipo_usuario
        )

        db.add(usuario)
        db.commit()
        db.refresh(usuario)
        db.close()

        return usuario

    @staticmethod
    def listar_usuarios():
        db = SessionLocal()

        usuarios = db.query(Usuario).all()

        db.close()

        return usuarios

    @staticmethod
    def buscar_por_email(email):
        db = SessionLocal()

        usuario = db.query(Usuario).filter(
            Usuario.email == email
        ).first()

        db.close()

        return usuario

    @staticmethod
    def buscar_por_id(id_usuario):
        db = SessionLocal()

        usuario = db.query(Usuario).filter(
            Usuario.id_usuario == id_usuario
        ).first()

        db.close()

        return usuario