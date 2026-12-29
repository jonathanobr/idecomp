import pandas as pd  # type: ignore

from idecomp.decomp.modelos.arquivoscsv.arquivocsv import ArquivoCSV
from idecomp.decomp.modelos.blocos.versaomodelo import VersaoModelo
from idecomp.decomp.modelos.dec_oper_contr import TabelaOperContr


class DecOperContr(ArquivoCSV):
    """
    Arquivo com a operação dos contratos de importação e exportação
    de energia do DECOMP.
    """

    BLOCKS = [VersaoModelo, TabelaOperContr]

    @property
    def tabela(self) -> pd.DataFrame | None:
        """
        A tabela de dados que está contida no arquivo.

        - estagio (`int`)
        - no (`int`)
        - cenario (`int`)
        - patamar (`int`)
        - duracao (`float`)
        - codigo_contrato (`int`)
        - nome_contrato (`str`)
        - tipo_contrato (`str`)
        - codigo_submercado (`int`)
        - nome_submercado (`str`)
        - custo_incremental (`float`)
        - energia_contratada_minima_MW (`float`)
        - energia_contratada_MW (`float`)
        - energia_contratada_maxima_MW (`float`)
        - custo_geracao (`float`)

        :return: A tabela como um dataframe
        :rtype: pd.DataFrame | None
        """
        return self._tabela()
