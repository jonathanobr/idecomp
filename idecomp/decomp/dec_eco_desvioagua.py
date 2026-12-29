import pandas as pd  # type: ignore

from idecomp.decomp.modelos.arquivoscsv.arquivocsv import ArquivoCSV
from idecomp.decomp.modelos.blocos.versaomodelo import VersaoModelo
from idecomp.decomp.modelos.dec_eco_desvioagua import TabelaEcoDesvioAgua


class DecEcoDesvioAgua(ArquivoCSV):
    """
    Arquivo com o eco dos dados de retirada de água das usinas
    hidrelétricas (registro DA) do DECOMP.
    """

    BLOCKS = [VersaoModelo, TabelaEcoDesvioAgua]

    @property
    def tabela(self) -> pd.DataFrame | None:
        """
        A tabela de dados que está contida no arquivo.

        - estagio (`int`)
        - codigo_usina (`int`)
        - nome_usina (`str`)
        - vazao_desviada_m3s (`float`)
        - taxa_retorno_percentual (`float`)
        - codigo_usina_retorno (`int`)
        - nome_usina_retorno (`str`)
        - custo_violacao (`float`)

        :return: A tabela como um dataframe
        :rtype: pd.DataFrame | None
        """
        return self._tabela()
