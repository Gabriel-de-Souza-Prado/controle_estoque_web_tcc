"""Exercita o histórico real do Alembic em arquivos SQLite temporários."""
from pathlib import Path

import pytest
from alembic import command
from alembic.config import Config
from sqlalchemy import create_engine, inspect, text

INICIAL = "98fd8e4a56b9"
COM_DONO = "071deb88fd35"
COM_DEPARTAMENTO = "f7b92e2feb71"


def preparar_banco(tmp_path, monkeypatch):
    url = "sqlite:///" + (tmp_path / "migracoes.db").as_posix()
    monkeypatch.setenv("DATABASE_URL", url)
    configuracao = Config(str(Path(__file__).resolve().parents[1] / "alembic.ini"))
    return configuracao, create_engine(url)


def test_upgrade_head_cria_banco_completo_e_nao_reexecuta_migracao(tmp_path, monkeypatch):
    configuracao, engine = preparar_banco(tmp_path, monkeypatch)
    try:
        command.upgrade(configuracao, "head")
        inspetor = inspect(engine)
        assert {"usuarios", "equipamentos", "alembic_version"} <= set(inspetor.get_table_names())
        assert any(fk["name"] == "fk_equipamentos_dono" for fk in inspetor.get_foreign_keys("equipamentos"))
        departamento = next(c for c in inspetor.get_columns("equipamentos") if c["name"] == "departamento")
        assert departamento["nullable"] is False
        assert departamento["default"] is None
        with engine.begin() as conexao:
            assert conexao.execute(text("SELECT version_num FROM alembic_version")).scalar_one() == COM_DEPARTAMENTO
            conexao.execute(text("""
                INSERT INTO equipamentos (id, dti, modelo, numero_serie, categoria, status, departamento)
                VALUES (1, 'DTI001', 'Notebook', 'SERIE001', 'Notebook', 'No Estoque', 'Suporte')
            """))

        # Uma instalação que já aplicou a revisão mantém os dados atuais.
        command.upgrade(configuracao, "head")
        with engine.connect() as conexao:
            assert conexao.execute(text("SELECT departamento FROM equipamentos")).scalar_one() == "Suporte"
    finally:
        engine.dispose()


@pytest.mark.parametrize("revisao", [INICIAL, COM_DONO])
def test_upgrade_preserva_equipamento_antigo_e_preenche_departamento(tmp_path, monkeypatch, revisao):
    configuracao, engine = preparar_banco(tmp_path, monkeypatch)
    try:
        command.upgrade(configuracao, revisao)
        with engine.begin() as conexao:
            conexao.execute(text("""
                INSERT INTO usuarios (id, nome, email, senha_hash)
                VALUES (1, 'Ana', 'ana@example.com', 'hash-nao-usado-no-teste')
            """))
            conexao.execute(text("""
                INSERT INTO equipamentos (id, dti, modelo, numero_serie, categoria, status, observacao)
                VALUES (1, 'LEGADO001', 'Notebook antigo', 'SERIE001', 'Notebook', 'No Estoque', 'Nota antiga')
            """))
            if revisao == COM_DONO:
                conexao.execute(text("UPDATE equipamentos SET dono_id = 1 WHERE id = 1"))

        command.upgrade(configuracao, "head")
        with engine.connect() as conexao:
            item = conexao.execute(text("SELECT * FROM equipamentos WHERE id = 1")).mappings().one()
            assert item["dti"] == "LEGADO001"
            assert item["modelo"] == "Notebook antigo"
            assert item["observacao"] == "Nota antiga"
            assert item["dono_id"] == (1 if revisao == COM_DONO else None)
            assert item["departamento"] == "Não informado"
            assert conexao.execute(text("SELECT COUNT(*) FROM usuarios")).scalar_one() == 1

        # Desfazer e reaplicar a coluna também preserva o equipamento e seu dono.
        command.downgrade(configuracao, COM_DONO)
        assert "departamento" not in {c["name"] for c in inspect(engine).get_columns("equipamentos")}
        command.upgrade(configuracao, "head")
        with engine.connect() as conexao:
            assert conexao.execute(text("SELECT dti, departamento FROM equipamentos")).one() == ("LEGADO001", "Não informado")
    finally:
        engine.dispose()
