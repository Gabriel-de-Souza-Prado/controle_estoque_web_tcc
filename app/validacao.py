"""Mensagens da fronteira HTTP; não altera os schemas nem as regras de negócio."""

ROTULOS = {
    "dti": "DTI",
    "modelo": "Modelo",
    "numero_serie": "Número de série",
    "categoria": "Categoria",
    "status": "Status",
    "departamento": "Departamento",
    "observacao": "Observação",
    "nome": "Nome",
    "email": "E-mail",
    "senha": "Senha",
    "username": "E-mail",
    "password": "Senha",
    "equipamento_id": "Identificação do equipamento",
}


def mensagem_em_portugues(erro: dict) -> str:
    campo = erro["loc"][-1] if erro["loc"] else ""
    rotulo = ROTULOS.get(campo, "Campo")
    tipo = erro["type"]
    contexto = erro.get("ctx", {})

    if tipo == "missing":
        return f"{rotulo} é obrigatório."
    if tipo == "string_too_short":
        return f"{rotulo} precisa ter pelo menos {contexto['min_length']} caracteres."
    if tipo == "string_too_long":
        return f"{rotulo} pode ter no máximo {contexto['max_length']} caracteres."
    if tipo == "string_type":
        return f"{rotulo} precisa ser um texto."
    if tipo in {"int_type", "int_parsing", "int_from_float"}:
        return f"{rotulo} precisa ser um número inteiro."
    if tipo == "json_invalid":
        return "O corpo da requisição precisa conter um JSON válido."
    if tipo in {"model_attributes_type", "model_type", "dict_type"}:
        return "Envie os campos em um objeto JSON."
    if tipo == "value_error":
        if campo == "email":
            return "Informe um endereço de e-mail válido."
        # As frases dos nossos field_validator já estão em português.
        return erro["msg"].removeprefix("Value error, ")
    return f"{rotulo} contém um valor inválido."


def traduzir_erros(erros: list[dict]) -> list[dict]:
    # Mantém detail/loc/msg usados pelo Flutter, sem repetir a entrada (senha etc.).
    return [
        {"type": erro["type"], "loc": erro["loc"], "msg": mensagem_em_portugues(erro)}
        for erro in erros
    ]
