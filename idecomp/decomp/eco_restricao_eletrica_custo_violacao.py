import pandas as pd  # type: ignore

from idecomp.decomp.modelos.arquivoscsv.arquivocsv import ArquivoCSV
from idecomp.decomp.modelos.blocos.versaomodelo import VersaoModeloLibs
from idecomp.decomp.modelos.eco_restricao_eletrica_custo_violacao import (
    TabelaEcoRestricaoEletricaCustoViolacao,
)


class EcoRestricaoEletricaCustoViolacao(ArquivoCSV):
    """
    Arquivo com o eco do custo de violação das restrições elétricas
    do DECOMP.
    """

    BLOCKS = [VersaoModeloLibs, TabelaEcoRestricaoEletricaCustoViolacao]

    @property
    def tabela(self) -> pd.DataFrame | None:
        """
        A tabela de dados que está contida no arquivo.

        - codigo_restricao (`int`)
        - estagio (`int`)
        - tipo_violacao (`str`)
        - custo_violacao (`float`)

        :return: A tabela como um dataframe
        :rtype: pd.DataFrame | None
        """
        return self._tabela()
