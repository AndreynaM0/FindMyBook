from concurrent.futures import ThreadPoolExecutor
from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from services.pricematch_service import get_livros
from repositories import favorito_DAO
from utils.paginacao import paginar_lista

livro_controller = Blueprint('livro', __name__)


@livro_controller.route('', methods=['GET'])
@login_required
def buscar():
    titulo = request.args.get("titulo", "").strip()

    if not titulo:
        return jsonify(erro="Informe o titulo"), 400

    livros = get_livros(titulo)

    preco_maximo = request.args.get("preco_max", type=float)
    if preco_maximo is not None:
        filtrados = []
        for livro in livros:
            if livro["preco_minimo"] is not None and livro["preco_minimo"] <= preco_maximo:
                filtrados.append(livro)
        livros = filtrados

    ordem = request.args.get("ordem", "")
    if ordem in ("menor_preco", "maior_preco"):
        com_preco = []
        sem_preco = []
        for livro in livros:
            if livro["preco_minimo"] is not None:
                com_preco.append(livro)
            else:
                sem_preco.append(livro)

        com_preco.sort(
            key=lambda livro: livro["preco_minimo"],
            reverse=(ordem == "maior_preco"),
        )
        livros = com_preco + sem_preco

    pagina = request.args.get("pagina", 1, type=int)
    por_pagina = request.args.get("por_pagina", 8, type=int)
    resultado = paginar_lista(livros, pagina, por_pagina)

    titulos_favoritados = favorito_DAO.titulos_do_usuario(current_user.id)
    for livro in resultado["itens"]:
        livro["favorito"] = livro["titulo"] in titulos_favoritados

    return jsonify(resultado)


@livro_controller.route('/favoritar', methods=['POST'])
@login_required
def favoritar():
    dados = request.get_json(silent=True) or {}
    titulo = (dados.get("titulo") or "").strip()

    if not titulo:
        return jsonify(erro="Título obrigatório"), 400

    favorito = favorito_DAO.alternar(
        current_user.id,
        titulo,
        dados.get("imagem") or None
    )
    return jsonify(favorito=favorito)


@livro_controller.route('/adicionados', methods=['GET'])
@login_required
def adicionados():
    favoritos = favorito_DAO.buscar_por_usuario(current_user.id)

    def carregar_com_precos(favorito):
        for resultado in get_livros(favorito.titulo):
            titulo_resultado= (resultado["titulo"] or "").strip().lower()
            titulo_favorito= favorito.titulo.strip().lower()

            if titulo_resultado == titulo_favorito:
                return resultado
        return {"titulo": favorito.titulo, "imagem": favorito.imagem,
                "lojas": [], "preco_minimo": None}

    with ThreadPoolExecutor(max_workers=5) as executor:
        livros = list(executor.map(carregar_com_precos, favoritos))

    for livro in livros:
        livro["favorito"] = True
    return jsonify(livros=livros)