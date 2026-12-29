from pathlib import Path
from unittest.mock import MagicMock, patch

from idecomp.decomp.oper_parque_eolico import OperParqueEolico
from tests.mocks.arquivos.oper_parque_eolico import MockOperParqueEolico
from tests.mocks.mock_open import mock_open


def test_atributos_encontrados_oper_parque_eolico(tmp_path: Path):
    arq = tmp_path / "oper_parque_eolico.csv"
    arq.write_bytes("".join(MockOperParqueEolico).encode("utf-8"))
    rel = OperParqueEolico.read(str(arq))
    assert rel.versao == "33"
    assert rel.tabela is not None
    assert len(rel.tabela) == 3
    assert rel.tabela.at[0, "codigo_pee"] == 11
    assert rel.tabela.at[0, "nome_pee"] == "PQ_NE_Red_EOL"
    assert rel.tabela.at[0, "estagio"] == 1
    assert rel.tabela.at[0, "cenario"] == 1
    assert rel.tabela.at[0, "patamar"] == 1
    assert rel.tabela.at[0, "geracao_eolica_MW"] == 9932.78
    assert rel.tabela.at[0, "geracao_eolica_prevista_MW"] == 9932.78
    assert rel.tabela.at[2, "codigo_pee"] == 7
    assert rel.tabela.at[2, "nome_pee"] == "PQ_S_EOL"


def test_atributos_nao_encontrados_oper_parque_eolico():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        rel = OperParqueEolico.read(
            "./tests/mocks/arquivos/oper_parque_eolico.py"
        )
        assert rel.tabela is None
        assert rel.versao is None


def test_eq_oper_parque_eolico(tmp_path: Path):
    arq = tmp_path / "oper_parque_eolico.csv"
    arq.write_bytes("".join(MockOperParqueEolico).encode("utf-8"))
    rel1 = OperParqueEolico.read(str(arq))
    rel2 = OperParqueEolico.read(str(arq))
    assert rel1 == rel2


def test_neq_oper_parque_eolico(tmp_path: Path):
    arq = tmp_path / "oper_parque_eolico.csv"
    arq.write_bytes("".join(MockOperParqueEolico).encode("utf-8"))
    rel1 = OperParqueEolico.read(str(arq))
    rel2 = OperParqueEolico.read(str(arq))
    rel1.tabela.iloc[0, 0] = -1
    assert rel1 != rel2
