#Blueprint → sirve para organizar rutas en módulos (clave en MVC)
#request → te permite leer datos que envía el cliente (JSON, form, etc.)
#jsonify → convierte datos Python a JSON (respuesta de API)


from flask import Blueprint, render_template, jsonify

main_bp = Blueprint("main_bp", __name__)

@main_bp.route("/")
def inicio():
    return render_template("index.html")

@main_bp.route("/api")
def api():
    return jsonify({"mensaje": "API funcionando"})
