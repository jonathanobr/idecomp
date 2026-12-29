import pandas as pd  # type: ignore

from idecomp.decomp.modelos.arquivoscsv.arquivocsv import ArquivoCSV
from idecomp.decomp.modelos.blocos.versaomodelo import VersaoModeloLibs
from idecomp.decomp.modelos.oper_re_formulas_termos import (
    TabelaOperReFormulasTermos,
)


class OperReFormulasTermos(ArquivoCSV):
    """
    Arquivo com os termos das fórmulas de restrições elétricas especiais
    do DECOMP.
    """

    BLOCKS = [VersaoModeloLibs, TabelaOperReFormulasTermos]

    @property
    def tabela(self) -> pd.DataFrame | None:
        """
        A tabela de dados que está contida no arquivo.

        - estagio (`int`)
        - cenario (`int`)
        - patamar (`int`)
        - duracao (`float`)
        - codigo_restricao (`int`)
        - coeficiente (`float`)
        - variavel (`str`)
        - valor_variavel (`float`)
        - contribuicao (`float`)

        :return: A tabela como um dataframe
        :rtype: pd.DataFrame | None
        """
        return self._tabela()
