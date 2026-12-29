# Imports de módulos externos
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField

from idecomp.decomp.modelos.blocos.tabelacsv import TabelaCSVLibs


class TabelaOperReFormulas(TabelaCSVLibs):
    """
    Bloco com a operação das fórmulas de restrições elétricas especiais.
    """

    __slots__ = []

    BEGIN_PATTERN = "&IIIIIII;IIIIIII;IIIIII;FFFFFFFFFF;IIIIIII;SSSSS"
    LINE_MODEL = Line(
        [
            IntegerField(size=8),
            IntegerField(size=7),
            IntegerField(size=6),
            FloatField(size=10, decimal_digits=2),
            IntegerField(size=7),
            LiteralField(size=2048),
            FloatField(size=12, decimal_digits=2),
            LiteralField(size=512),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            LiteralField(size=512),
            FloatField(size=12, decimal_digits=2),
            FloatField(size=12, decimal_digits=2),
            LiteralField(size=10),
            LiteralField(size=512),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "estagio",
        "cenario",
        "patamar",
        "duracao",
        "codigo_restricao",
        "formula",
        "valor_formula",
        "limite_inferior",
        "valor_limite_inferior",
        "multiplicador_limite_inferior",
        "limite_superior",
        "valor_limite_superior",
        "multiplicador_limite_superior",
        "habilitada",
        "regra",
    ]
    END_PATTERN = ""
