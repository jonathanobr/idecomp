from pathlib import Path
from unittest.mock import MagicMock, patch

from idecomp.decomp.oper_re_formulas_termos import OperReFormulasTermos
from tests.mocks.arquivos.oper_re_formulas_termos import (
    MockOperReFormulasTermos,
)
from tests.mocks.mock_open import mock_open


def test_atributos_encontrados_oper_re_formulas_termos(tmp_path: Path):
    arq = tmp_path / "oper_re_formulas_termos.csv"
    arq.write_bytes("".join(MockOperReFormulasTermos).encode("utf-8"))
    rel = OperReFormulasTermos.read(str(arq))
    assert rel.versao == "33"
    assert rel.tabela is not None
    assert len(rel.tabela) == 2
    assert rel.tabela.at[0, "estagio"] == 1
    assert rel.tabela.at[0, "codigo_restricao"] == 401
    assert rel.tabela.at[0, "coeficiente"] == 1.0
    assert rel.tabela.at[0, "variavel"] == "ger_usih(285)"
    assert rel.tabela.at[0, "valor_variavel"] == 983.88
    assert rel.tabela.at[0, "contribuicao"] == 983.88
    assert rel.tabela.at[1, "coeficiente"] == -1.0
    assert rel.tabela.at[1, "variavel"] == "B2B"
    assert rel.tabela.at[1, "contribuicao"] == -250.00


def test_atributos_nao_encontrados_oper_re_formulas_termos():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        rel = OperReFormulasTermos.read(
            "./tests/mocks/arquivos/oper_re_formulas_termos.py"
        )
        assert rel.tabela is None
        assert rel.versao is None


def test_eq_oper_re_formulas_termos(tmp_path: Path):
    arq = tmp_path / "oper_re_formulas_termos.csv"
    arq.write_bytes("".join(MockOperReFormulasTermos).encode("utf-8"))
    assert OperReFormulasTermos.read(str(arq)) == OperReFormulasTermos.read(
        str(arq)
    )


def test_neq_oper_re_formulas_termos(tmp_path: Path):
    arq = tmp_path / "oper_re_formulas_termos.csv"
    arq.write_bytes("".join(MockOperReFormulasTermos).encode("utf-8"))
    rel1 = OperReFormulasTermos.read(str(arq))
    rel2 = OperReFormulasTermos.read(str(arq))
    rel1.tabela.iloc[0, 0] = -1
    assert rel1 != rel2
