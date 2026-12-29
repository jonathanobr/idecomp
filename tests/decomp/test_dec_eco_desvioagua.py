from unittest.mock import MagicMock, patch

from idecomp.decomp.dec_eco_desvioagua import DecEcoDesvioAgua
from tests.mocks.arquivos.dec_eco_desvioagua import (
    MockDecEcoDesvioAgua,
    MockDecEcoDesvioAguaVazio,
)
from tests.mocks.mock_open import mock_open


def test_atributos_encontrados_dec_eco_desvioagua():
    m: MagicMock = mock_open(read_data="".join(MockDecEcoDesvioAgua))
    with patch("builtins.open", m):
        rel = DecEcoDesvioAgua.read(
            "./tests/mocks/arquivos/dec_eco_desvioagua.py"
        )
        assert rel.versao == "32.0.1"
        assert rel.tabela is not None
        assert len(rel.tabela) == 1
        assert rel.tabela.at[0, "estagio"] == 1
        assert rel.tabela.at[0, "codigo_usina"] == 6
        assert rel.tabela.at[0, "nome_usina"] == "FURNAS"
        assert rel.tabela.at[0, "vazao_desviada_m3s"] == 12.50
        assert rel.tabela.at[0, "taxa_retorno_percentual"] == 80.00
        assert rel.tabela.at[0, "codigo_usina_retorno"] == 7
        assert rel.tabela.at[0, "nome_usina_retorno"] == "M. DE MORAES"
        assert rel.tabela.at[0, "custo_violacao"] == 100.00


def test_tabela_vazia_dec_eco_desvioagua():
    m: MagicMock = mock_open(read_data="".join(MockDecEcoDesvioAguaVazio))
    with patch("builtins.open", m):
        rel = DecEcoDesvioAgua.read(
            "./tests/mocks/arquivos/dec_eco_desvioagua.py"
        )
        assert rel.versao == "32.0.1"
        assert rel.tabela is not None
        assert rel.tabela.empty


def test_atributos_nao_encontrados_dec_eco_desvioagua():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        rel = DecEcoDesvioAgua.read(
            "./tests/mocks/arquivos/dec_eco_desvioagua.py"
        )
        assert rel.tabela is None
        assert rel.versao is None


def test_eq_dec_eco_desvioagua():
    m: MagicMock = mock_open(read_data="".join(MockDecEcoDesvioAgua))
    with patch("builtins.open", m):
        rel1 = DecEcoDesvioAgua.read(
            "./tests/mocks/arquivos/dec_eco_desvioagua.py"
        )
        rel2 = DecEcoDesvioAgua.read(
            "./tests/mocks/arquivos/dec_eco_desvioagua.py"
        )
        assert rel1 == rel2


def test_neq_dec_eco_desvioagua():
    m: MagicMock = mock_open(read_data="".join(MockDecEcoDesvioAgua))
    with patch("builtins.open", m):
        rel1 = DecEcoDesvioAgua.read(
            "./tests/mocks/arquivos/dec_eco_desvioagua.py"
        )
        rel2 = DecEcoDesvioAgua.read(
            "./tests/mocks/arquivos/dec_eco_desvioagua.py"
        )
        rel1.tabela.iloc[0, 0] = -1
        assert rel1 != rel2
