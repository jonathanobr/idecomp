# Imports de módulos externos
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField

from idecomp.decomp.modelos.blocos.tabelacsv import TabelaCSV


class TabelaEcoDesvioAgua(TabelaCSV):
    """
    Bloco com o eco dos dados de retirada de água das usinas
    hidrelétricas (registro DA).
    """

    __slots__ = []

    BEGIN_PATTERN = "-----;-----;--------------;----------;--------;"
    LINE_MODEL = Line(
        [
            IntegerField(size=5),
            IntegerField(size=5),
            LiteralField(size=14),
            FloatField(size=10, decimal_digits=2),
            FloatField(size=8, decimal_digits=2),
            IntegerField(size=5),
            LiteralField(size=14),
            FloatField(size=16, decimal_digits=2),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "estagio",
        "codigo_usina",
        "nome_usina",
        "vazao_desviada_m3s",
        "taxa_retorno_percentual",
        "codigo_usina_retorno",
        "nome_usina_retorno",
        "custo_violacao",
    ]
    END_PATTERN = ""
