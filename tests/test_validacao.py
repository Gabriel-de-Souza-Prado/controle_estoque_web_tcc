"""A API mantém o contrato 422 e explica os erros em português."""
import pytest

from test_endpoints import EQUIPAMENTO, criar, entrar


@pytest.mark.parametrize("campo,valor,mensagem", [
    ("dti", "X" * 51, "DTI pode ter no máximo 50 caracteres."),
    ("modelo", 123, "Modelo precisa ser um texto."),
    ("dti", "A", "este campo precisa ter pelo menos 3 caracteres"),
])
def test_criar_e_editar_explicam_o_campo_invalido(cliente, campo, valor, mensagem):
    headers = entrar(cliente)
    item = criar(cliente, headers)
    for metodo, caminho, dados in [
        ("post", "/equipamentos/", {**EQUIPAMENTO, campo: valor}),
        ("patch", f"/equipamentos/{item['id']}", {campo: valor}),
    ]:
        resposta = getattr(cliente, metodo)(caminho, headers=headers, json=dados)
        assert resposta.status_code == 422
        erro = resposta.json()["detail"][0]
        assert erro["loc"] == ["body", campo]
        assert erro["msg"] == mensagem
        assert "input" not in erro
    assert cliente.get(f"/equipamentos/{item['id']}", headers=headers).json() == item


def test_campo_ausente_id_invalido_e_json_malformado_tem_mensagens_claras(cliente):
    headers = entrar(cliente)
    dados = {chave: valor for chave, valor in EQUIPAMENTO.items() if chave != "departamento"}
    ausente = cliente.post("/equipamentos/", headers=headers, json=dados)
    assert ausente.status_code == 422
    assert ausente.json()["detail"][0]["msg"] == "Departamento é obrigatório."
    id_invalido = cliente.get("/equipamentos/abc", headers=headers)
    assert id_invalido.status_code == 422
    assert id_invalido.json()["detail"][0]["msg"] == "Identificação do equipamento precisa ser um número inteiro."
    json_invalido = cliente.post("/equipamentos/", headers={**headers, "Content-Type": "application/json"}, content="{")
    assert json_invalido.status_code == 422
    assert json_invalido.json()["detail"][0]["msg"] == "O corpo da requisição precisa conter um JSON válido."


@pytest.mark.parametrize("campo,valor,mensagem", [
    ("nome", "A", "Nome precisa ter pelo menos 2 caracteres."),
    ("email", "abc", "Informe um endereço de e-mail válido."),
    ("senha", "123", "Senha precisa ter pelo menos 6 caracteres."),
])
def test_validacao_do_cadastro_nao_repete_senha_na_resposta(cliente, campo, valor, mensagem):
    dados = {"nome": "Ana", "email": "ana@example.com", "senha": "senha-sigilosa"}
    resposta = cliente.post("/usuarios/", json={**dados, campo: valor})
    assert resposta.status_code == 422
    assert resposta.json()["detail"][0]["msg"] == mensagem
    assert all(set(erro) == {"type", "loc", "msg"} for erro in resposta.json()["detail"])
    assert "senha-sigilosa" not in resposta.text
