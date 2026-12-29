import pandas as pd  # type: ignore

from idecomp.decomp.modelos.arquivoscsv.arquivocsv import ArquivoCSV
from idecomp.decomp.modelos.blocos.versaomodelo import VersaoModeloLibs
from idecomp.decomp.modelos.oper_re_formulas import TabelaOperReFormulas


class OperReFormulas(ArquivoCSV):
    """
    Arquivo com a operação das fórmulas de restrições elétricas
    especiais do DECOMP.
    """

    BLOCKS = [VersaoModeloLibs, TabelaOperReFormulas]

    @property
    def tabela(self) -> pd.DataFrame | None:
        """
        A tabela de dados que está contida no arquivo.

        - estagio (`int`)
        - cenario (`int`)
        - patamar (`int`)
        - duracao (`float`)
        - codigo_restricao (`int`)
        - formula (`str`)
        - valor_formula (`float`)
        - limite_inferior (`str`)
        - valor_limite_inferior (`float`)
        - multiplicador_limite_inferior (`float`)
        - limite_superior (`str`)
        - valor_limite_superior (`float`)
        - multiplicador_limite_superior (`float`)
        - habilitada (`str`)
        - regra (`str`)

        :return: A tabela como um dataframe
        :rtype: pd.DataFrame | None
        """
        return self._tabela()
