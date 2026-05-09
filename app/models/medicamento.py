from app.extensions import db 


class Medicamento(db.Model):

    __tablename__ ="medicamentos"

    id=db.Column(db.Integer,primary_key=True,autoincrement=True)
    nombre=db.Column(db.String(100),nullable=False)
    precio=db.Column(db.Float,nullable =False)
    stock=db.Column(db.Integer, nullable=False)
    