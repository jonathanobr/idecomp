from unittest.mock import MagicMock, patch

from idecomp.decomp.dec_oper_contr import DecOperContr
from tests.mocks.arquivos.dec_oper_contr import MockDecOperContr
from tests.mocks.mock_open import mock_open


def test_atributos_encontrados_dec_oper_contr():
    m: MagicMock = mock_open(read_data="".join(MockDecOperContr))
    with patch("builtins.open", m):
        rel = DecOperContr.read("./tests/mocks/arquivos/dec_oper_contr.py")
        assert rel.versao == "31.27"
        assert rel.tabela is not None
        assert len(rel.tabela) == 2
        assert rel.tabela.at[0, "estagio"] == 1
        assert rel.tabela.at[0, "no"] == 1
        assert rel.tabela.at[0, "cenario"] == 1
        assert rel.tabela.at[0, "patamar"] == 1
        assert rel.tabela.at[0, "duracao"] == 30.00
        assert rel.tabela.at[0, "codigo_contrato"] == 0
        assert rel.tabela.at[0, "tipo_contrato"] == "IMP"
        assert rel.tabela.at[0, "codigo_submercado"] == 2
        assert rel.tabela.at[0, "nome_submercado"] == "S"
        assert rel.tabela.at[1, "codigo_contrato"] == 1
        assert rel.tabela.at[1, "nome_contrato"] == "CONTRATO A"
        assert rel.tabela.at[1, "tipo_contrato"] == "EXP"
        assert rel.tabela.at[1, "custo_incremental"] == 120.50
        assert rel.tabela.at[1, "energia_contratada_minima_MW"] == 10.00
        assert rel.tabela.at[1, "energia_contratada_MW"] == 50.00
        assert rel.tabela.at[1, "energia_contratada_maxima_MW"] == 100.00
        assert rel.tabela.at[1, "custo_geracao"] == 349.45


def test_atributos_nao_encontrados_dec_oper_contr():
    m: MagicMock = mock_open(read_data="")
    with patch("builtins.open", m):
        rel = DecOperContr.read("./tests/mocks/arquivos/dec_oper_contr.py")
        assert rel.tabela is None
        assert rel.versao is None


def test_eq_dec_oper_contr():
    m: MagicMock = mock_open(read_data="".join(MockDecOperContr))
    with patch("builtins.open", m):
        rel1 = DecOperContr.read("./tests/mocks/arquivos/dec_oper_contr.py")
        rel2 = DecOperContr.read("./tests/mocks/arquivos/dec_oper_contr.py")
        assert rel1 == rel2


def test_neq_dec_oper_contr():
    m: MagicMock = mock_open(read_data="".join(MockDecOperContr))
    with patch("builtins.open", m):
        rel1 = DecOperContr.read("./tests/mocks/arquivos/dec_oper_contr.py")
        rel2 = DecOperContr.read("./tests/mocks/arquivos/dec_oper_contr.py")
        rel1.tabela.iloc[0, 0] = -1
        assert rel1 != rel2
