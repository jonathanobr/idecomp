from pathlib import Path
from unittest.mock import MagicMock, patch

import numpy as np

from idecomp.decomp.eco_restricao_eletrica_custo_violacao import (
    EcoRestricaoEletricaCustoViolacao,
)
from tests.mocks.arquivos.eco_restricao_eletrica_custo_violacao import (
    MockEcoRestricaoEletricaCustoViolacao,
)
from tests.mocks.mock_open import mock_open


def test_atributos_encontrados_eco_re_custo_violacao(tmp_path: Path):
    arq = tmp_path / "eco_re_custo_violacao.csv"
    arq.write_bytes(
        "".join(MockEcoRestricaoEletricaCustoViolacao).encode("utf-8")
    )
    rel = EcoRestricaoEletricaCustoViolacao.read(str(arq))
    assert rel.versao == "33"
    assert rel.tabela is not None
    assert len(rel.tabela) == 2
    assert rel.tabela.at[0, "codigo_restricao"] == 401
    assert rel.tabela.at[0, "estagio"] == 1
    assert rel.tabela.at[0, "tipo_violacao"] == "hard"
    assert np.isinf(rel.tabela.at[0, "custo_violacao"])
    assert rel.tabela.at[1, "tipo_violacao"] == "soft"
    assert rel.tabela.at[1, "custo_violacao"] == 125.50


def test_atributos_nao_encontrados_eco_re_custo_violacao():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        rel = EcoRestricaoEletricaCustoViolacao.read(
            "./tests/mocks/arquivos/eco_restricao_eletrica_custo_violacao.py"
        )
        assert rel.tabela is None
        assert rel.versao is None


def test_eq_eco_re_custo_violacao(tmp_path: Path):
    arq = tmp_path / "eco_re_custo_violacao.csv"
    arq.write_bytes(
        "".join(MockEcoRestricaoEletricaCustoViolacao).encode("utf-8")
    )
    assert EcoRestricaoEletricaCustoViolacao.read(
        str(arq)
    ) == EcoRestricaoEletricaCustoViolacao.read(str(arq))


def test_neq_eco_re_custo_violacao(tmp_path: Path):
    arq = tmp_path / "eco_re_custo_violacao.csv"
    arq.write_bytes(
        "".join(MockEcoRestricaoEletricaCustoViolacao).encode("utf-8")
    )
    rel1 = EcoRestricaoEletricaCustoViolacao.read(str(arq))
    rel2 = EcoRestricaoEletricaCustoViolacao.read(str(arq))
    rel1.tabela.iloc[0, 0] = -1
    assert rel1 != rel2
