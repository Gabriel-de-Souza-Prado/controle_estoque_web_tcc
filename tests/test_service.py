"""A decisão sobre o dono funciona no service, sem HTTP ou banco."""
from types import SimpleNamespace
from unittest.mock import Mock

import pytest

from app.produtos.erros import EquipamentoNaoEncontrado
from app.produtos.schemas import EquipamentoAtualizar
from app.produtos.service import EquipamentoService


@pytest.mark.parametrize("dono_id", [2, None])
@pytest.mark.parametrize("operacao", ["buscar", "atualizar", "excluir"])
def test_service_recusa_registro_alheio_ou_sem_dono_antes_de_gravar(dono_id, operacao):
    repositorio = Mock()
    repositorio.buscar.return_value = SimpleNamespace(id=7, dono_id=dono_id)
    servico = EquipamentoService(repositorio)

    with pytest.raises(EquipamentoNaoEncontrado, match="Equipamento não encontrado"):
        if operacao == "atualizar":
            servico.atualizar(1, 7, EquipamentoAtualizar(modelo="Novo modelo"))
        else:
            getattr(servico, operacao)(1, 7)

    repositorio.atualizar.assert_not_called()
    repositorio.excluir.assert_not_called()
