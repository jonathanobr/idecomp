import pandas as pd  # type: ignore

from idecomp.decomp.modelos.arquivoscsv.arquivocsv import ArquivoCSV
from idecomp.decomp.modelos.blocos.versaomodelo import VersaoModeloLibs
from idecomp.decomp.modelos.oper_parque_eolico import TabelaOperParqueEolico


class OperParqueEolico(ArquivoCSV):
    """
    Arquivo com a operação dos parques eólicos equivalentes do DECOMP.
    """

    BLOCKS = [VersaoModeloLibs, TabelaOperParqueEolico]

    @property
    def tabela(self) -> pd.DataFrame | None:
        """
        A tabela de dados que está contida no arquivo.

        - codigo_pee (`int`)
        - nome_pee (`str`)
        - estagio (`int`)
        - cenario (`int`)
        - patamar (`int`)
        - geracao_eolica_MW (`float`)
        - geracao_eolica_prevista_MW (`float`)

        :return: A tabela como um dataframe
        :rtype: pd.DataFrame | None
        """
        return self._tabela()
