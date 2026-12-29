# Imports de módulos externos
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField

from idecomp.decomp.modelos.blocos.tabelacsv import TabelaCSVLibs


class TabelaEcoRestricaoEletricaCustoViolacao(TabelaCSVLibs):
    """
    Bloco com o eco do custo de violação das restrições elétricas.
    """

    __slots__ = []

    BEGIN_PATTERN = "&IIIIIII;IIIIIII;IIIIIIIIIIII;FFFFFFFFFFFFFFF"
    LINE_MODEL = Line(
        [
            IntegerField(size=8),
            IntegerField(size=7),
            LiteralField(size=12),
            FloatField(size=15, decimal_digits=2),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "codigo_restricao",
        "estagio",
        "tipo_violacao",
        "custo_violacao",
    ]
    END_PATTERN = ""
