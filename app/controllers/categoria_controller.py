from app.extensions import db
from app.models import Categoria

def listar_todas_categorias():
    return Categoria.query.order_by(Categoria.id.desc()).all()