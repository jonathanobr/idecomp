from pathlib import Path
from unittest.mock import MagicMock, patch

import numpy as np

from idecomp.decomp.oper_re_formulas import OperReFormulas
from tests.mocks.arquivos.oper_re_formulas import MockOperReFormulas
from tests.mocks.mock_open import mock_open


def test_atributos_encontrados_oper_re_formulas(tmp_path: Path):
    arq = tmp_path / "oper_re_formulas.csv"
    arq.write_bytes("".join(MockOperReFormulas).encode("utf-8"))
    rel = OperReFormulas.read(str(arq))
    assert rel.versao == "33"
    assert rel.tabela is not None
    assert len(rel.tabela) == 2
    assert rel.tabela.at[0, "estagio"] == 1
    assert rel.tabela.at[0, "codigo_restricao"] == 401
    assert (
        rel.tabela.at[0, "formula"]
        == "(ger_usih(285) + ger_usih(287) - B2B - LT230Mad)"
    )
    assert rel.tabela.at[0, "valor_formula"] == 1850.00
    assert np.isnan(rel.tabela.at[0, "valor_limite_inferior"])
    assert rel.tabela.at[0, "valor_limite_superior"] == 6300.00
    assert rel.tabela.at[0, "habilitada"] == "sim"
    assert rel.tabela.at[1, "valor_limite_inferior"] == 320.00
    assert rel.tabela.at[1, "multiplicador_limite_superior"] == -3.80
    assert rel.tabela.at[1, "regra"] == "REGRA_EX"


def test_formula_longa_sem_truncamento_oper_re_formulas(tmp_path: Path):
    formula_longa = "(" + " + ".join(f"ger_usih({i})" for i in range(60)) + ")"
    assert len(formula_longa) > 750
    conteudo = "".join(MockOperReFormulas[:7]) + (
        f"       1;      1;     1;     30.00;    999;{formula_longa};"
        "     1000.00;-1E+31;           -;        0.00;2000;     2000.00;"
        "        0.00;       sim;\n"
    )
    arq = tmp_path / "oper_re_formulas_longa.csv"
    arq.write_bytes(conteudo.encode("utf-8"))
    rel = OperReFormulas.read(str(arq))
    assert rel.tabela is not None
    assert rel.tabela.at[0, "formula"] == formula_longa


def test_atributos_nao_encontrados_oper_re_formulas():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        rel = OperReFormulas.read("./tests/mocks/arquivos/oper_re_formulas.py")
        assert rel.tabela is None
        assert rel.versao is None


def test_eq_oper_re_formulas(tmp_path: Path):
    arq = tmp_path / "oper_re_formulas.csv"
    arq.write_bytes("".join(MockOperReFormulas).encode("utf-8"))
    assert OperReFormulas.read(str(arq)) == OperReFormulas.read(str(arq))


def test_neq_oper_re_formulas(tmp_path: Path):
    arq = tmp_path / "oper_re_formulas.csv"
    arq.write_bytes("".join(MockOperReFormulas).encode("utf-8"))
    rel1 = OperReFormulas.read(str(arq))
    rel2 = OperReFormulas.read(str(arq))
    rel1.tabela.iloc[0, 0] = -1
    assert rel1 != rel2
