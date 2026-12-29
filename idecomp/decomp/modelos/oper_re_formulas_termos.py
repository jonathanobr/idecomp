# Imports de módulos externos
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField

from idecomp.decomp.modelos.blocos.tabelacsv import TabelaCSVLibs


class TabelaOperReFormulasTermos(TabelaCSVLibs):
    """
    Bloco com os termos individuais das fórmulas de restrições elétricas.
    """

    __slots__ = []

    BEGIN_PATTERN = "&IIIIIII;IIIIIII;IIIIII;FFFFFFFFFF;IIIIIII;FFFFF"
    LINE_MODEL = Line(
        [
            IntegerField(size=8),
            IntegerField(size=7),
            IntegerField(size=6),
            FloatField(size=10, decimal_digits=2),
            IntegerField(size=7),
            FloatField(size=20, decimal_digits=8),
            LiteralField(size=60),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "estagio",
        "cenario",
        "patamar",
        "duracao",
        "codigo_restricao",
        "coeficiente",
        "variavel",
        "valor_variavel",
        "contribuicao",
    ]
    END_PATTERN = ""
