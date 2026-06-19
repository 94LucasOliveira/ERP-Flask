from flask import Blueprint, flash, redirect, render_template, request, url_for

from app.controllers import (produtos_controller, categoria_controller)

web_bp = Blueprint("web", __name__)

@web_bp.route("/")
def index():
    return redirect(url_for("web.listar_produtos_view"))

@web_bp.route("/produtos")
def listar_produtos_view():
    produtos = produtos_controller.listar_todos_produtos()
    return render_template("produtos/listar.html", produtos=produtos)

@web_bp.route("/produto/novo", method=["GET", "POST"])
def novo_produto_view():
    categorias = categoria_controller.listar_todas_categorias()

    if request.method == "POST":
        nome = request.form.get("nome")
        preco = float(request.form.get("preco", 0))
        categoria_id = int(request.form.get("categoria_id", 0))

        produtos_controller.salvar_produto(nome, preco, categoria_controller)
        