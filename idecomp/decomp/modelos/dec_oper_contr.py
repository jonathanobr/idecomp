# Imports de módulos externos
from cfinterface.components.floatfield import FloatField
from cfinterface.components.integerfield import IntegerField
from cfinterface.components.line import Line
from cfinterface.components.literalfield import LiteralField

from idecomp.decomp.modelos.blocos.tabelacsv import TabelaCSV


class TabelaOperContr(TabelaCSV):
    """
    Bloco com a operação dos contratos de importação e exportação
    de energia.
    """

    __slots__ = []

    BEGIN_PATTERN = "-----;------;------;-----;--------;-----;------------;"
    LINE_MODEL = Line(
        [
            IntegerField(size=5),
            IntegerField(size=6),
            IntegerField(size=6),
            IntegerField(size=5),
            FloatField(size=8, decimal_digits=2),
            IntegerField(size=5),
            LiteralField(size=12),
            LiteralField(size=5),
            IntegerField(size=4),
            LiteralField(size=15),
            FloatField(size=11, decimal_digits=2),
            FloatField(size=10, decimal_digits=2),
            FloatField(size=10, decimal_digits=2),
            FloatField(size=10, decimal_digits=2),
            FloatField(size=14, decimal_digits=2),
        ],
        delimiter=";",
    )
    COLUMN_NAMES = [
        "estagio",
        "no",
        "cenario",
        "patamar",
        "duracao",
        "codigo_contrato",
        "nome_contrato",
        "tipo_contrato",
        "codigo_submercado",
        "nome_submercado",
        "custo_incremental",
        "energia_contratada_minima_MW",
        "energia_contratada_MW",
        "energia_contratada_maxima_MW",
        "custo_geracao",
    ]
    END_PATTERN = ""
