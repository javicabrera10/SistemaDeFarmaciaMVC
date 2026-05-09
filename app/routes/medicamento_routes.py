from flask import Blueprint, render_template, jsonify, request,redirect
from app.models.medicamento import Medicamento
from app.extensions import db

medicamento_bp = Blueprint("medicamento_bp", __name__)

# =========================
# API GET medicamentos
# =========================
@medicamento_bp.route("/api/medicamentos", methods=["GET"])
def obtener_medicamentos():

    medicamentos = Medicamento.query.all()

    resultado = []

    for m in medicamentos:
        resultado.append({
            "id": m.id,
            "nombre": m.nombre,
            "precio": m.precio,
            "stock": m.stock,
        })

    return jsonify(resultado)


# =========================
# API POST medicamento
# =========================
@medicamento_bp.route("/api/medicamentos", methods=["POST"])
def crear_medicamento():

    data = request.json

    nuevo_medicamento = Medicamento(
        nombre=data["nombre"],
        precio=data["precio"],
        stock=data["stock"]
    )

    db.session.add(nuevo_medicamento)
    db.session.commit()

    return jsonify({
        "mensaje": "Medicamento creado correctamente"
    }), 201


# =========================
# Vista HTML lista
# =========================
@medicamento_bp.route("/medicamentos")
def vista_medicamentos():

    medicamentos = Medicamento.query.all()

    return render_template(
        "medicamentos.html",
        medicamentos=medicamentos
    )


# =========================
# Vista HTML formulario
# =========================
@medicamento_bp.route("/medicamentos/crear")
def formulario_crear_medicamento():
    return render_template("crear_medicamento.html")


@medicamento_bp.route("/guardar_medicamento", methods=["POST"])
def guardar_medicamento():

    nombre = request.form["nombre"]
    precio = request.form["precio"]
    stock = request.form["stock"]

    nuevo_medicamento = Medicamento(
        nombre=nombre,
        precio=precio,
        stock=stock
    )

    db.session.add(nuevo_medicamento)
    db.session.commit()

    return redirect("/medicamentos")

@medicamento_bp.route("/medicamentos/eliminar/<int:id>", methods=["POST"])
def eliminar_medicamento(id):

    medicamento = Medicamento.query.get(id)

    db.session.delete(medicamento)

    db.session.commit()

    return redirect("/medicamentos")


