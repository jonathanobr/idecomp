# Imports de módulos externos
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField

from idecomp.decomp.modelos.blocos.tabelacsv import TabelaCSVLibs


class TabelaOperParqueEolico(TabelaCSVLibs):
    """
    Bloco com a operação dos parques eólicos equivalentes.
    """

    __slots__ = []

    BEGIN_PATTERN = (
        "&IIIIIIIII;SSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSSS"
    )
    LINE_MODEL = Line(
        [
            IntegerField(size=10),
            LiteralField(size=60),
            IntegerField(size=7),
            IntegerField(size=7),
            IntegerField(size=6),
            FloatField(size=15, decimal_digits=2),
            FloatField(size=15, decimal_digits=2),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "codigo_pee",
        "nome_pee",
        "estagio",
        "cenario",
        "patamar",
        "geracao_eolica_MW",
        "geracao_eolica_prevista_MW",
    ]
    END_PATTERN = ""
